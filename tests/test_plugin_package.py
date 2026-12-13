from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PLUGINS = ROOT / "plugins"
PLUGIN = PLUGINS / "develoop"
SKILLS = {
    "develoop": {"gh-create-issue", "gh-implement-issue", "cleanup-slops",
                 "gh-autoreview-resolve", "workspace-cleanup"},
    "writing": {"writing-editor", "writing-review", "writing-strategy"},
    "3d-printing": {"design-for-fdm"},
}


class DeveloopPluginPackageTests(unittest.TestCase):
    def test_all_skills_are_discoverable_in_reproducible_bundle(self) -> None:
        for name in SKILLS:
            with self.subTest(plugin=name):
                self.check_bundle(PLUGINS / name)

    def check_bundle(self, plugin: Path) -> None:
        skills = plugin / "skills"
        with tempfile.TemporaryDirectory() as temporary:
            archive = Path(temporary) / "bundle.zip"
            build = [
                sys.executable, "scripts/build_openai_bundle.py", "--plugin", plugin.name,
                "--output", str(archive),
            ]
            subprocess.run(build, cwd=ROOT, check=True, capture_output=True)
            first = archive.read_bytes()
            with zipfile.ZipFile(archive) as bundle:
                manifest = json.loads(bundle.read(".codex-plugin/plugin.json"))
                self.assertEqual(manifest["name"], plugin.name)
                self.assertEqual(plugin / manifest["skills"], skills)
                self.assertEqual(
                    {Path(name).parts[1] for name in bundle.namelist()
                     if name.startswith("skills/") and name.endswith("/SKILL.md")},
                    SKILLS[plugin.name],
                )
                self.assertEqual(bundle.read("LICENSE"), (plugin / "LICENSE").read_bytes())
                expected = {
                    path.relative_to(plugin).as_posix()
                    for path in skills.rglob("*")
                    if path.is_file() and path.name != ".DS_Store"
                    and path.suffix != ".pyc" and "__pycache__" not in path.parts
                }
                self.assertEqual(
                    {name for name in bundle.namelist()
                     if name.startswith("skills/") and not name.endswith("/")},
                    expected,
                )
                for name in sorted(expected):
                    path = plugin / name
                    with self.subTest(name=name):
                        self.assertEqual(bundle.read(name), path.read_bytes())
                        archived_mode = bundle.getinfo(name).external_attr >> 16
                        expected_exec = 0o111 if path.stat().st_mode & 0o111 else 0
                        self.assertEqual(archived_mode & 0o111, expected_exec)
            subprocess.run(build, cwd=ROOT, check=True, capture_output=True)
            self.assertTrue(archive.read_bytes() == first, "bundle bytes changed on rebuild")
            if plugin.name == "develoop":
                subprocess.run(
                    [sys.executable, "scripts/build_develoop_openai_bundle.py",
                     "--output", str(archive)], cwd=ROOT, check=True, capture_output=True,
                )
                self.assertTrue(archive.read_bytes() == first, "legacy builder changed the ZIP")

    def test_plugin_is_the_only_skill_source(self) -> None:
        self.assertFalse((ROOT / "skills").exists())
        managed = (ROOT / "managed-skills.txt").read_text(encoding="utf-8").splitlines()
        self.assertCountEqual(
            [name for name in managed if name and not name.startswith("#")],
            [path.parent.name for path in PLUGINS.glob("*/skills/*/SKILL.md")],
        )

    def test_bundle_rejects_incomplete_or_linked_skills(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            repo = Path(temporary)
            plugin = repo / "plugins/develoop"
            shutil.copytree(PLUGIN, plugin)
            builder = repo / "scripts/build_openai_bundle.py"
            builder.parent.mkdir()
            shutil.copy2(ROOT / "scripts" / builder.name, builder)
            archive = repo / "bundle.zip"
            skill = plugin / "skills/cleanup-slops/SKILL.md"
            skill.unlink()
            for error in ("Missing plugin file", "symlink"):
                with self.subTest(error=error):
                    if error == "symlink":
                        skill.symlink_to(PLUGIN / "skills/cleanup-slops/SKILL.md")
                    result = subprocess.run(
                        [sys.executable, str(builder), "--plugin", "develoop", "--output", str(archive)],
                        cwd=repo, capture_output=True, text=True,
                    )
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn(error, result.stderr)
                    self.assertFalse(archive.exists())

    def test_host_adapters_share_identity_and_version(self) -> None:
        def load(path):
            return json.loads(path.read_text(encoding="utf-8"))

        claude = load(ROOT / ".claude-plugin/marketplace.json")
        codex = load(ROOT / ".agents/plugins/marketplace.json")
        for catalog in (claude, codex):
            self.assertEqual(catalog["name"], "comfuture")
            self.assertCountEqual([entry["name"] for entry in catalog["plugins"]], SKILLS)
        for name in SKILLS:
            with self.subTest(plugin=name):
                plugin = PLUGINS / name
                openai = load(plugin / ".codex-plugin/plugin.json")
                anthropic = load(plugin / ".claude-plugin/plugin.json")
                agy = load(plugin / "plugin.json")
                listing = next(p for p in claude["plugins"] if p["name"] == name)
                source = next(p["source"] for p in codex["plugins"] if p["name"] == name)
                self.assertEqual(ROOT / source["path"], plugin)
                self.assertEqual(ROOT / listing["source"], plugin)
                for manifest in (openai, anthropic, agy, listing):
                    self.assertEqual(manifest["name"], name)
                    self.assertEqual(manifest["version"], openai["version"])
                for manifest in (openai, anthropic, listing):
                    license_id = "MIT AND CC-BY-NC-SA-4.0" if name == "writing" else "MIT"
                    self.assertEqual(manifest["license"], license_id)
                for manifest in (openai, anthropic):
                    self.assertEqual(plugin / manifest["skills"], plugin / "skills")
                self.assertEqual(Path(agy["logo"]), Path(openai["interface"]["logo"]))
                self.assertTrue((plugin / agy["logo"]).is_file())
        self.assertEqual(claude["version"], load(PLUGIN / "plugin.json")["version"])

    def test_github_installation_guides_match_the_marketplace(self) -> None:
        for name in SKILLS:
            for guide in (ROOT / "README.md", PLUGINS / name / "README.md"):
                with self.subTest(plugin=name, guide=guide):
                    text = guide.read_text(encoding="utf-8")
                    for host in ("codex", "claude"):
                        self.assertIn(f"{host} plugin marketplace add comfuture/agent-skills", text)
                    self.assertIn(f"codex plugin add {name}@comfuture", text)
                    self.assertIn(f"claude plugin install {name}@comfuture --scope user", text)
        develoop = (PLUGIN / "README.md").read_text(encoding="utf-8")
        self.assertIn("codex plugin add develoop@openai-curated-remote", develoop)

    def test_writing_skills_are_independently_installable(self) -> None:
        for name in SKILLS["writing"]:
            with self.subTest(skill=name):
                self.assertFalse((PLUGIN / "skills" / name).exists())
                for path in ("README.md", "LICENSE", ".codex-plugin/plugin.json",
                             ".claude-plugin/plugin.json", "plugin.json"):
                    self.assertNotIn(name, (PLUGIN / path).read_text(encoding="utf-8"))
                skill = PLUGINS / "writing/skills" / name
                license_text = (skill / "LICENSE.md").read_text(encoding="utf-8")
                self.assertIn("CC-BY-NC-SA-4.0", license_text)
                guide = (skill / "SKILL.md").read_text(encoding="utf-8")
                links = re.findall(r"\]\(([^)]+\.md)\)", guide)
                self.assertTrue(links)
                for link in links:
                    target = (skill / link).resolve()
                    self.assertIn(skill, target.parents)
                    self.assertTrue(target.is_file(), link)
                self.assertEqual(
                    set(links),
                    {p.relative_to(skill).as_posix() for p in (skill / "references").glob("*.md")},
                )

    def test_writing_bundle_rejects_drift_in_shared_prose_guidelines(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            repo = Path(temporary)
            plugin = repo / "plugins/writing"
            shutil.copytree(PLUGINS / "writing", plugin)
            builder = repo / "scripts/build_openai_bundle.py"
            builder.parent.mkdir()
            shutil.copy2(ROOT / "scripts" / builder.name, builder)
            guide = plugin / "skills/writing-review/references/prose-guidelines.md"
            guide.write_text("Outdated guidance", encoding="utf-8")
            archive = repo / "writing.zip"
            result = subprocess.run(
                [sys.executable, str(builder), "--plugin", "writing", "--output", str(archive)],
                cwd=repo, capture_output=True, text=True,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("prose-guidelines.md", result.stderr)
            self.assertFalse(archive.exists())

    def test_strategy_index_covers_all_patterns(self) -> None:
        skill = PLUGINS / "writing/skills/writing-strategy"
        refs = skill / "references"
        index = (refs / "index.md").read_text(encoding="utf-8")
        linked = re.findall(r"\]\(([^)]+\.md)\)", index)
        self.assertTrue(linked)
        self.assertCountEqual(linked, [p.name for p in refs.glob("*.md") if p.name != "index.md"])

    def test_public_urls_are_consistent(self) -> None:
        manifest = json.loads(
            (PLUGIN / ".codex-plugin" / "plugin.json").read_text(encoding="utf-8")
        )
        interface = manifest["interface"]
        self.assertEqual(
            interface["websiteURL"],
            "https://develoop.comfuture.chatgpt.site",
        )
        self.assertEqual(
            interface["privacyPolicyURL"],
            f"{interface['websiteURL']}/privacy",
        )
        self.assertEqual(
            interface["termsOfServiceURL"],
            f"{interface['websiteURL']}/terms",
        )


if __name__ == "__main__":
    unittest.main()
