#!/usr/bin/env python3
"""Find review candidates in one UTF-8 document, optionally split across files."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict, deque
from pathlib import Path

FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
INLINE_CODE = re.compile(r"(`+)[^`]*?\1")
DEFINITION = re.compile(r"^ {0,3}\[([^\]]+)\]:\s*(.*)")
REFERENCE = re.compile(r"\[(\^[^\]]+|\d+)\](?!\()|\[([^\]]*)\]\[([^\]]*)\]")
WORD = re.compile(r"[A-Za-z]+(?:[-_][A-Za-z]+)*|[가-힣]+")
PARTICLE = re.compile(r"(?:입니다|에서|으로|에게|까지|은|는|을|를|이|가|와|과|도|에|로)$")
SENTENCE = re.compile(r"[.!?。！？]+[”’\"')]*(?=\s|$)")
QUANTITY = re.compile(
    r"(?<![a-zA-Z0-9])(?:"
    r"\d{4}[-./]\d{1,2}[-./]\d{1,2}|"
    r"(?:\d{4}년\s*)?\d{1,2}월\s*\d{1,2}일|"
    r"(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|Jul(?:y)?|"
    r"Aug(?:ust)?|Sep(?:tember)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)"
    r"\s+\d{1,2}(?:,?\s+\d{4})?|"
    r"\d{1,2}:\d{2}(?:\s*[ap]m)?|"
    r"[-+₩$€]?\d+(?:,\d{3})*(?:\.\d+)?"
    r"(?:\s*(?:%|℃|°C|시간|개월|만원|억원|원|명|건|개|회|배|일|년|월|시|분|초|주|쪽|단계|"
    r"(?:kg|mg|g|km|cm|mm|m|ml|l|ms|s|min|kb|mb|gb|minutes?|hours?|days?|weeks?)(?![a-z])))?"
    r")", re.IGNORECASE,
)


def coverage(file, lines, reviewed):
    """Bind acknowledgments to a particular source range and its contents."""
    start = 1
    size = 0
    for end, line in enumerate(lines, 1):
        size += len(line)
        if end == len(lines) or size >= 4000 or end - start >= 79:
            source = "\n".join(lines[start - 1:end])
            key = hashlib.sha256(f"{file}\0{start}\0{source}".encode()).hexdigest()[:16]
            yield dict(id=key, file=file, start=start, end=end, reviewed=key in reviewed)
            start = end + 1
            size = 0


def visible_lines(lines):
    """Mask Markdown code without moving the following source anchors."""
    fence = None
    for line in lines:
        if fence:
            if fence.fullmatch(line):
                fence = None
            yield ""
        elif match := FENCE.match(line):
            marker = match[1]
            fence = re.compile(r" {0,3}" + marker[0] + "{%d,}" % len(marker) + r"\s*")
            yield ""
        else:
            yield INLINE_CODE.sub(lambda m: " " * len(m[0]), line)


def register(text):
    if text.endswith(("세요", "십시오")):
        return "request"
    if re.search(r"(?:니다|니까)$", text):
        return "formal"
    if re.search(r"(?:어요|아요|해요|예요|에요|네요|죠|군요|돼요|가요|워요)$", text):
        return "polite"
    if re.search(r"[가-힣]다$", text):
        return "plain"
    return None


def label(text, match, start):
    """Compare nearby labels rather than every number with the same unit."""
    before = WORD.findall(text, start, match.start())
    while before and before[-1].lower() in {"is", "are", "was", "were", "at", "on", "of", "to", "the", "by"}:
        before.pop()
    if before:
        key = PARTICLE.sub("", before[-1].lower())
        if len(before) > 1 and key in {"수", "기간", "시간", "금액", "date", "time", "count"}:
            return f"{before[-2].lower()} {key}"
        return key
    after = WORD.search(text, match.end(), match.end() + 32)
    return after[0].lower() if after and not start else ""


class Repetitions:
    """Compare exact matches globally and near matches via a bounded trigram index."""

    def __init__(self):
        self.exact = {}
        self.index = defaultdict(lambda: deque(maxlen=8))
        self.entries = []

    def match(self, text, location):
        key = re.sub(r"[\W_]", "", text.casefold())
        if len(key) < 10:
            return None
        if key in self.exact:
            return self.exact[key], 1.0
        self.exact[key] = location
        grams = {key[i:i + 3] for i in range(len(key) - 2)}
        overlap = Counter(i for gram in grams for i in self.index[gram])
        best = None
        for i, common in sorted(overlap.items()):
            size, other = self.entries[i]
            score = 2 * common / (len(grams) + size)
            if score >= 0.8 and (best is None or score > best[1]):
                best = other, score
        for gram in grams:
            self.index[gram].append(len(self.entries))
        self.entries.append((len(grams), location))
        return best


class Review:
    def __init__(self, terms, limit):
        self.aliases = [
            re.compile(r"(?<!\w)(?:" + "|".join(map(re.escape, sorted(group, key=len, reverse=True))) + r")(?![A-Za-z0-9_])")
            for group in terms
        ]
        self.terms = defaultdict(dict)
        self.quantities = defaultdict(dict)
        self.definitions = set()
        self.references = {}
        self.sentences = Repetitions()
        self.paragraphs = Repetitions()
        self.previous = None
        self.limit = limit
        self.counts = Counter()
        self.candidates = []

    def collect_terms(self, line, anchor):
        for i, pattern in enumerate(self.aliases):
            for m in pattern.finditer(line):
                self.terms[i].setdefault(m[0], anchor(m.start(), value=m[0]))

        # Retain adjacent pairs to compare against closed forms anywhere
        # in the document. Ignore differences in Korean topic/case particles.
        previous = None
        for m in WORD.finditer(line):
            word = m[0]
            if not word.isascii() and len(word) >= 3:
                word = PARTICLE.sub("", word)
            if len(word) >= 3:
                key = re.sub("[-_]", "", word.casefold())
                self.terms[key].setdefault(word, anchor(m.start(), value=word))
            if (previous and previous[0].isascii() == word.isascii()
                    and line[previous.end():m.start()] == " " and len(previous[0]) >= 2
                    and len(word) >= 2):
                phrase = previous[0] + " " + word
                key = (previous[0] + word).casefold()
                self.terms[key].setdefault(phrase, anchor(previous.start(), value=phrase))
            previous = m

    def flag(self, kind, *locations, **details):
        self.counts[kind] += 1
        if self.counts[kind] <= self.limit:
            self.candidates.append(dict(kind=kind, locations=locations, **details))

    def scan(self, file, lines):
        paragraph = []
        for number, line in enumerate(visible_lines(lines), 1):
            def anchor(column, **extra):
                return dict(file=file, line=number, column=column + 1, **extra)

            definition = DEFINITION.match(line)
            if definition:
                if definition[2].strip() or (
                    number < len(lines) and re.match(r"(?: {4}|\t)\S", lines[number])
                ):
                    self.definitions.add(definition[1].strip().casefold())
                # Footnotes contain reader-visible prose. Mask only the marker
                # so every check still reports the original character column.
                if definition[1].startswith("^"):
                    line = " " * definition.start(2) + definition[2]
                else:
                    line = ""
            if definition or not line.strip() or re.match(r"^ {0,3}#{1,6}\s", line):
                self.paragraph(paragraph)
                paragraph = []
                if not line.strip():
                    continue

            def reference(m):
                name = (m[1] or m[3] or m[2]).strip().casefold()
                self.references.setdefault(name, anchor(m.start(), value=name))
                return " " * len(m[0])

            line = REFERENCE.sub(reference, line)
            line = re.sub(r"\]\([^)]*\)|https?://\S+", lambda m: " " * len(m[0]), line)
            self.collect_terms(line, anchor)

            start = 0
            for end in [m.end() for m in SENTENCE.finditer(line)] + [len(line)]:
                part = line[start:end].rstrip()
                offset = start + len(part) - len(part.lstrip())
                start = end
                text = part.lstrip()
                if not text:
                    continue
                here = anchor(offset)
                paragraph.append((text, here))
                self.sentence(text, here)
        self.paragraph(paragraph)

    def sentence(self, text, here):
        if match := self.sentences.match(text, here):
            self.flag("duplicate", match[0], here, unit="sentence", similarity=round(match[1], 3))

        style = register(text.rstrip(".!?。！？”’\"')"))
        if style:
            previous = self.previous and self.previous["value"]
            # A polite request naturally follows a formal explanation.
            if previous and previous != style and (
                "request" not in (previous, style) or "plain" in (previous, style)
            ):
                self.flag("register", self.previous, dict(here, value=style))
            self.previous = dict(here, value=style)

        start = 0
        for m in QUANTITY.finditer(text):
            key = label(text, m, start)
            start = m.end()
            if not key or (m.start() == 0 and re.match(r"\d+[.)]\s", text)):
                continue
            value = re.sub(r"[\s,]", "", m[0])
            location = dict(here, column=here["column"] + m.start(), value=m[0])
            self.quantities[key].setdefault(value, location)

    def paragraph(self, parts):
        if len(parts) > 1:
            text = " ".join(part[0] for part in parts)
            here = parts[0][1]
            if match := self.paragraphs.match(text, here):
                self.flag("duplicate", match[0], here, unit="paragraph", similarity=round(match[1], 3))

    def results(self):
        for key, variants in self.terms.items():
            # Ignore ordinary sentence-initial capitalization.
            if len(variants) < 2:
                continue
            forms = {v.casefold() for v in variants}
            mixed_case = any(v[1:] != v[1:].lower() for v in variants if " " not in v)
            if isinstance(key, int) or len(forms) > 1 or mixed_case:
                self.flag("terminology", *variants.values())
        for key, variants in self.quantities.items():
            if len(variants) > 1:
                self.flag("quantity", *variants.values(), label=key)
        for name, location in self.references.items():
            if name not in self.definitions:
                self.flag("reference", location)
        omitted = {k: n - self.limit for k, n in self.counts.items() if n > self.limit}
        return dict(candidates=self.candidates, omitted=omitted)


def term_group(value):
    terms = [part.strip() for part in value.split("=")]
    if len(set(terms)) < 2 or "" in terms:
        raise argparse.ArgumentTypeError("provide at least two distinct terms separated by =")
    return terms


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", help="files in reading order, or - for standard input")
    parser.add_argument("--term", action="append", type=term_group, default=[], help="variants, e.g. 고객=사용자")
    parser.add_argument("--reviewed", action="append", default=[], metavar="ID", help="acknowledge a read range")
    parser.add_argument("--limit", type=int, default=50, help="maximum candidates per kind (default 50)")
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("--limit must be positive")
    review = Review(args.term, args.limit)
    reviewed = set(args.reviewed)
    ranges = []
    seen = set()
    for file in args.files:
        path = Path(file)
        try:
            if file != "-" and not path.is_file():
                parser.error(f"expected a regular file: {file}")
            identity = None if file == "-" else path.resolve()
            if identity in seen:
                parser.error(f"duplicate input: {file}")
            seen.add(identity)
            raw = sys.stdin.buffer.read() if file == "-" else path.read_bytes()
            text = raw.decode("utf-8-sig")
        except (OSError, UnicodeError) as exc:
            parser.error(f"{file}: {exc}")
        if not text.strip() or "\x00" in text:
            parser.error(f"expected nonempty UTF-8 text: {file}")
        lines = text.splitlines()
        ranges.extend(coverage(file, lines, reviewed))
        review.scan(file, lines)
    if reviewed.difference(unit["id"] for unit in ranges):
        parser.error("unknown or stale reviewed ID. Inspect current coverage.")
    print(json.dumps({"coverage": ranges, **review.results()}, ensure_ascii=False))


if __name__ == "__main__":
    main()
