from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = (Path(__file__).resolve().parents[1]
          / "plugins/writing/skills/writing-review/scripts/check_consistency.py")


class WritingConsistencyTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()

    def invoke(self, *arguments, text="", check=True):
        result = subprocess.run(
            [sys.executable, str(SCRIPT), *arguments], cwd=self.root,
            input=text, text=True, capture_output=True, check=False,
        )
        if not check:
            self.assertNotEqual(result.returncode, 0, result.stdout)
            self.assertTrue(result.stderr.strip())
            return
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def locations(self, report, kind):
        matches = [item for item in report["candidates"] if item["kind"] == kind]
        self.assertTrue(matches, report["candidates"])
        return [loc for item in matches for loc in item["locations"]]

    def test_terms_use_one_based_character_positions(self):
        text = "제공사 OpenAI\n\n출처 openai\n"
        hits = self.locations(self.invoke("-", text=text), "terminology")
        self.assertEqual({(p["line"], p["column"]) for p in hits}, {(1, 5), (3, 4)})
        report = self.invoke("--term", "고객=사용자", "-", text="고객 안내\n사용자 등록\n")
        hits = self.locations(report, "terminology")
        self.assertEqual({p["line"] for p in hits}, {1, 2})

    def test_conflicting_quantities_dates_and_units(self):
        for label, before, after in (
            ("신청 정원", "20명", "30명"),
            ("신청 마감일", "2026-06-03", "2026-06-04"),
            ("배송 무게", "10 kg", "10 g"),
        ):
            with self.subTest(label=label):
                text = f"{label}: {before}\n\n{label}: {after}\n"
                hits = self.locations(self.invoke("-", text=text), "quantity")
                self.assertEqual({p["line"] for p in hits}, {1, 3})

    def test_repeated_prose_and_register_shift(self):
        sentence = "온라인 신청을 마친 조합원은 접수 확인 메일에 적힌 번호를 행사 당일까지 보관해 주세요."
        report = self.invoke("-", text=f"{sentence}\n\n다음 안내입니다.\n\n{sentence}")
        hits = self.locations(report, "duplicate")
        self.assertEqual({p["line"] for p in hits}, {1, 5})
        report = self.invoke("-", text=(
            "신청서를 받습니다. 담당자가 내용을 확인합니다. 접수 결과를 안내합니다.\n\n"
            "참가자는 이름표를 받는다. 행사는 강당에서 열린다. 강연이 끝나면 질문을 받는다."
        ))
        self.assertTrue(self.locations(report, "register"))

    def test_missing_references_and_defined_references(self):
        text = "자료를 확인했습니다.[^source]\n\n[신청 안내][guide]를 읽어 주세요.\n"
        hits = self.locations(self.invoke("-", text=text), "reference")
        self.assertEqual({p["line"] for p in hits}, {1, 3})
        text += "\n[^source]: 조합 회의록\n[guide]: https://example.org/guide\n"
        self.assertEqual(self.invoke("-", text=text)["candidates"], [])

    def test_footnote_prose_keeps_original_columns_and_excludes_link_definitions(self):
        note = "  [^a]:  See [support][missing]. OpenAI 정원은 30명입니다."
        text = (
            "openai 정원은 20명입니다.[^a]\n"
            f"{note}\n"
            '[guide]: https://example.org "OPENAI 정원은 40명 [other][ignored]"'
        )
        report = self.invoke("-", text=text)
        for kind, value, marker in (
            ("reference", "missing", "[support]"),
            ("terminology", "OpenAI", "OpenAI"),
            ("quantity", "30명", "30명"),
        ):
            with self.subTest(kind=kind):
                hits = [p for p in self.locations(report, kind) if p["line"] != 1]
                self.assertEqual(hits, [
                    {"file": "-", "line": 2, "column": note.index(marker) + 1, "value": value}
                ])
        resolved = text + "\n[missing]: https://example.org/source"
        self.assertNotIn("reference", {c["kind"] for c in self.invoke("-", text=resolved)["candidates"]})

    def test_clean_prose_ignores_fenced_examples(self):
        text = (
            "서부지점에서 신청서를 받습니다.\n\n"
            "```markdown\nOpenAI openai [^missing]\n정원: 20명\n정원: 40명\n```\n\n"
            "방문하실 때 신분증을 지참해 주세요.\n"
        )
        self.assertEqual(self.invoke("-", text=text)["candidates"], [])

    def test_multiple_files_and_partial_review_leave_sources_untouched(self):
        files = {
            self.root / "first.md": "OpenAI 안내\n\n신청 방법입니다.\n",
            self.root / "second.md": "openai 자료\n\n예약 절차입니다.\n",
        }
        for path, text in files.items():
            path.write_text(text, encoding="utf-8")
        report = self.invoke(*files)
        hits = self.locations(report, "terminology")
        self.assertEqual({Path(p["file"]) for p in hits}, set(files))
        units = report["coverage"]
        self.assertEqual(len({u["id"] for u in units}), len(units))
        for path, text in files.items():
            lines = text.splitlines()
            covered = set()
            for unit in units:
                if Path(unit["file"]) != path:
                    continue
                self.assertIs(unit["reviewed"], False)
                self.assertTrue(1 <= unit["start"] <= unit["end"] <= len(lines))
                covered.update(range(unit["start"], unit["end"] + 1))
            self.assertTrue({1, 3}.issubset(covered), units)
        selected = units[0]["id"]
        updated = self.invoke("--reviewed", selected, *files)["coverage"]
        self.assertCountEqual(updated, [
            {**u, "reviewed": u["id"] == selected} for u in units
        ])
        self.assertEqual(set(self.root.iterdir()), set(files))
        for path, text in files.items():
            self.assertEqual(path.read_bytes(), text.encode("utf-8"))

    def test_invalid_input_does_not_report_success(self):
        for args in ((), ("missing.md",), ("--term", "고객", "-"),
                     ("--reviewed", "missing-unit", "-")):
            with self.subTest(args=args):
                self.invoke(*args, text="검토할 문장입니다.\n", check=False)

    def test_long_document_coverage_rejects_stale_acknowledgments(self):
        text = "검토할 문장입니다.\n" * 170
        units = self.invoke("-", text=text)["coverage"]
        self.assertGreater(len(units), 1)
        self.assertEqual(
            [n for u in units for n in range(u["start"], u["end"] + 1)],
            list(range(1, 171)),
        )
        args = [arg for u in units for arg in ("--reviewed", u["id"])]
        self.assertTrue(all(u["reviewed"] for u in self.invoke(*args, "-", text=text)["coverage"]))
        self.invoke(*args, "-", text=text.replace("문장", "자료", 1), check=False)

    def test_similar_sentences_and_paragraphs(self):
        first = "신청을 마친 뒤에는 접수 번호가 적힌 확인 메일을 행사 당일까지 보관해 주세요."
        second = "담당자는 안내 데스크에서 이 번호를 먼저 확인합니다."
        text = f"{first} {second}\n\n{first.replace('행사', '방문')}\n{second}"
        hits = [c for c in self.invoke("-", text=text)["candidates"] if c["kind"] == "duplicate"]
        self.assertEqual({c["unit"] for c in hits if 0.8 <= c["similarity"] < 1},
                         {"sentence", "paragraph"})

    def test_citation_across_files_and_code_in_same_line(self):
        (self.root / "note.md").write_text("`[^code]` 인용[1] [자료][출처]", encoding="utf-8")
        (self.root / "sources.md").write_text("[1]: 책 4쪽\n[출처]: https://example.org", encoding="utf-8")
        report = self.invoke("note.md", "sources.md")
        self.assertEqual(report["candidates"], [])

    def test_variants_and_limits(self):
        text = "참여자 수는 10명입니다. 당첨자 수는 2명입니다. 가격은 1,000원입니다. 가격은 1000원입니다."
        self.assertEqual([c["kind"] for c in self.invoke("-", text=text)["candidates"]], ["duplicate"])
        report = self.invoke("--limit", "1", "-", text="[^a] [^b] [^c]")
        self.assertEqual(len(report["candidates"]), 1)
        self.assertEqual(report["omitted"], {"reference": 2})
        self.invoke("--limit", "0", "-", text=text, check=False)

    def test_input_validation(self):
        for text in ("", "\x00binary"):
            self.invoke("-", text=text, check=False)
        self.invoke("-", "-", text="duplicate input", check=False)
        self.invoke(".", check=False)
        (self.root / "bad.txt").write_bytes(b"\xff")
        self.invoke("bad.txt", check=False)

    def test_english_values_and_korean_time(self):
        for text in (
            "The deadline is May 10, 2026. The deadline is May 12, 2026.",
            "The limit is 10 MB. The limit is 10 GB.",
            "접수는 금요일 18시에 마감합니다. 접수는 금요일 17시에 마감합니다.",
            "접수는 6월 10일까지입니다. 접수는 6월 11일까지입니다.",
        ):
            with self.subTest(text=text):
                hits = self.locations(self.invoke("-", text=text), "quantity")
                self.assertEqual(len(hits), 2)
                for hit in hits:
                    self.assertTrue(text[hit["column"] - 1:].startswith(hit["value"]))

    def test_compound_spacing_and_adjacent_footnotes(self):
        text = "개인 정보는 별도로 보관합니다.[^one][^two]\n개인정보를 확인해 주세요.\n[^two]: 출처"
        report = self.invoke("-", text=text)
        self.assertEqual({loc["value"] for loc in self.locations(report, "terminology")},
                         {"개인 정보", "개인정보"})
        self.assertEqual([loc["value"] for loc in self.locations(report, "reference")], ["^one"])
