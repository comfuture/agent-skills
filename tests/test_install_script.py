from __future__ import annotations

import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
INSTALL = ROOT / "scripts" / "install.sh"


class PluginMirrorTests(unittest.TestCase):
    def setUp(self) -> None:
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.repo = Path(temporary.name) / "repo"
        self.home = Path(temporary.name) / "codex"
        scripts = self.repo / "scripts"
        scripts.mkdir(parents=True)
        for name in ("install.sh", "export-from-codex.sh", "plugin-skills.sh"):
            shutil.copy2(ROOT / "scripts" / name, scripts)
        self.develoop = self.repo / "plugins/develoop/skills"
        self.writing = self.repo / "plugins/writing/skills"
        self.sources = {
            "example": self.develoop / "example/SKILL.md",
            "writing-strategy": self.writing / "writing-strategy/SKILL.md",
        }
        for name, source in self.sources.items():
            source.parent.mkdir(parents=True)
            source.write_text(name, encoding="utf-8")

    def run_script(
        self, script: str, *args: str, check: bool = True
    ) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [str(self.repo / "scripts" / script), "--no-agents", *args],
            cwd=self.repo,
            env={**os.environ, "CODEX_HOME": str(self.home), "HOME": str(self.home.parent)},
            capture_output=True,
            text=True,
            check=check,
        )

    def test_fallback_discovery_round_trips_both_plugins(self) -> None:
        self.run_script("install.sh")
        for name in self.sources:
            installed = self.home / "skills" / name / "SKILL.md"
            self.assertEqual(installed.read_text(encoding="utf-8"), name)
            installed.write_text(f"updated {name}", encoding="utf-8")
        self.run_script("export-from-codex.sh")
        for name, source in self.sources.items():
            self.assertEqual(source.read_text(encoding="utf-8"), f"updated {name}")
        self.assertFalse((self.repo / "skills").exists())
        self.assertFalse((self.develoop / "writing-strategy").exists())

    def test_managed_and_explicit_names_resolve_the_owning_plugin(self) -> None:
        (self.repo / "managed-skills.txt").write_text("writing-strategy\n", encoding="utf-8")
        self.run_script("install.sh")
        self.assertFalse((self.home / "skills/example").exists())
        self.run_script("install.sh", "example")
        for name in self.sources:
            installed = self.home / "skills" / name / "SKILL.md"
            installed.write_text("updated", encoding="utf-8")
            # The edit to "example" preserves both file size and modification time.
            shutil.copystat(self.sources[name], installed)
        self.run_script("export-from-codex.sh")
        self.assertEqual(self.sources["writing-strategy"].read_text(encoding="utf-8"), "updated")
        self.assertEqual(self.sources["example"].read_text(encoding="utf-8"), "example")
        self.run_script("export-from-codex.sh", "example")
        self.assertEqual(self.sources["example"].read_text(encoding="utf-8"), "updated")

    def test_unresolved_names_fail_before_sync(self) -> None:
        self.run_script("install.sh")
        local = self.home / "skills/example/SKILL.md"
        local.write_text("pending", encoding="utf-8")
        duplicate = self.develoop / "writing-strategy"
        duplicate.mkdir()
        (duplicate / "SKILL.md").write_text("duplicate", encoding="utf-8")
        (self.writing / "link").symlink_to(self.develoop / "example")
        for name, error in (
            ("writing-strategy", "Ambiguous"), ("unknown", "Unknown"),
            ("../example", "suspicious"), ("", "suspicious"), ("link", "symlink"),
        ):
            for script in ("install.sh", "export-from-codex.sh"):
                with self.subTest(name=name, script=script):
                    result = self.run_script(script, "example", name, check=False)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn(error, result.stderr)
                    self.assertEqual(local.read_text(encoding="utf-8"), "pending")
                    self.assertEqual(self.sources["example"].read_text(encoding="utf-8"), "example")

    def test_unsafe_mirrors_cannot_replace_an_existing_skill(self) -> None:
        local = self.home / "skills/example"
        local.parent.mkdir(parents=True)
        local.symlink_to(self.writing / "writing-strategy")
        result = self.run_script("install.sh", "example", check=False)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("symlink", result.stderr)
        local.unlink()
        local.mkdir()
        result = self.run_script("export-from-codex.sh", "example", check=False)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("manifest", result.stderr)
        self.assertEqual(self.sources["example"].read_text(encoding="utf-8"), "example")


class InstallScriptTests(unittest.TestCase):
    def run_install(self, codex_home: Path, *arguments: str) -> subprocess.CompletedProcess[str]:
        environment = os.environ.copy()
        environment["CODEX_HOME"] = str(codex_home)
        return subprocess.run(
            [str(INSTALL), "--no-agents", *arguments],
            cwd=ROOT,
            env=environment,
            check=False,
            capture_output=True,
            text=True,
        )

    def make_legacy_issue_creator(self, codex_home: Path) -> Path:
        retired = codex_home / "skills" / "issue-creator"
        references = retired / "references"
        references.mkdir(parents=True)
        (retired / "SKILL.md").write_text(
            """---
name: issue-creator
description: Create high-quality GitHub issues or issue drafts from repository evidence.
---

# Issue Creator
""",
            encoding="utf-8",
        )
        for name in ("checklist.md", "issue-structure.md", "research-and-evidence.md"):
            (references / name).write_text(f"# {name}\n", encoding="utf-8")
        return retired

    def test_managed_install_archives_recognizable_issue_creator(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            codex_home = Path(temporary)
            retired = self.make_legacy_issue_creator(codex_home)
            unrelated = codex_home / "skills" / "user-skill"
            unrelated.mkdir(parents=True)
            (unrelated / "SKILL.md").write_text("keep\n", encoding="utf-8")

            result = self.run_install(codex_home)

            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertFalse(retired.exists())
            self.assertTrue(
                (codex_home / "retired-skills" / "issue-creator" / "SKILL.md").is_file()
            )
            self.assertTrue((codex_home / "skills" / "gh-create-issue" / "SKILL.md").is_file())
            self.assertTrue((codex_home / "skills" / "workspace-cleanup" / "SKILL.md").is_file())
            self.assertTrue((codex_home / "skills" / "writing-strategy" / "SKILL.md").is_file())
            self.assertTrue((codex_home / "skills/writing-editor/SKILL.md").is_file())
            self.assertTrue((codex_home / "skills/writing-review/SKILL.md").is_file())
            self.assertTrue((codex_home / "skills/design-for-fdm/references/bosl2-slide.scad").is_file())
            self.assertTrue((unrelated / "SKILL.md").is_file())

    def test_dry_run_reports_archive_without_moving_it(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            codex_home = Path(temporary)
            retired = self.make_legacy_issue_creator(codex_home)
            destination = codex_home / "retired-skills" / "issue-creator"

            result = self.run_install(codex_home, "--dry-run")

            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn(
                f"Would archive retired managed skill {retired}/ -> {destination}/",
                result.stdout,
            )
            self.assertTrue(retired.is_dir())
            self.assertFalse(destination.exists())

    def test_managed_install_preserves_unrecognized_issue_creator(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            codex_home = Path(temporary)
            existing = codex_home / "skills" / "issue-creator"
            existing.mkdir(parents=True)
            (existing / "SKILL.md").write_text(
                "---\nname: issue-creator\n---\n\n# A different skill\n",
                encoding="utf-8",
            )

            result = self.run_install(codex_home)

            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertTrue((existing / "SKILL.md").is_file())
            self.assertIn("Preserving unrecognized skill directory", result.stderr)


if __name__ == "__main__":
    unittest.main()
