from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "develoop"


class DeveloopPluginPackageTests(unittest.TestCase):
    def test_all_skills_are_discoverable_in_reproducible_bundle(self) -> None:
        skills = PLUGIN / "skills"
        with tempfile.TemporaryDirectory() as temporary:
            archive = Path(temporary) / "bundle.zip"
            build = [
                sys.executable, "scripts/build_develoop_openai_bundle.py",
                "--output", str(archive),
            ]
            subprocess.run(build, cwd=ROOT, check=True, capture_output=True)
            first = archive.read_bytes()
            with zipfile.ZipFile(archive) as bundle:
                manifest = json.loads(bundle.read(".codex-plugin/plugin.json"))
                self.assertEqual(PLUGIN / manifest["skills"], skills)
                expected = {
                    path.relative_to(PLUGIN).as_posix()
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
                    path = PLUGIN / name
                    with self.subTest(name=name):
                        self.assertEqual(bundle.read(name), path.read_bytes())
                        archived_mode = bundle.getinfo(name).external_attr >> 16
                        expected_exec = 0o111 if path.stat().st_mode & 0o111 else 0
                        self.assertEqual(archived_mode & 0o111, expected_exec)
            subprocess.run(build, cwd=ROOT, check=True, capture_output=True)
            self.assertTrue(archive.read_bytes() == first, "bundle bytes changed on rebuild")

    def test_plugin_is_the_only_skill_source(self) -> None:
        self.assertFalse((ROOT / "skills").exists())
        managed = (ROOT / "managed-skills.txt").read_text(encoding="utf-8").splitlines()
        self.assertCountEqual(
            [name for name in managed if name and not name.startswith("#")],
            [path.parent.name for path in (PLUGIN / "skills").glob("*/SKILL.md")],
        )

    def test_bundle_rejects_incomplete_or_linked_skills(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            repo = Path(temporary)
            plugin = repo / "plugins/develoop"
            shutil.copytree(PLUGIN, plugin)
            builder = repo / "scripts/build_develoop_openai_bundle.py"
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
                        [sys.executable, str(builder), "--output", str(archive)],
                        cwd=repo, capture_output=True, text=True,
                    )
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn(error, result.stderr)
                    self.assertFalse(archive.exists())

    def test_host_adapters_share_identity_and_version(self) -> None:
        codex = json.loads(
            (PLUGIN / ".codex-plugin" / "plugin.json").read_text(encoding="utf-8")
        )
        claude = json.loads(
            (PLUGIN / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8")
        )
        marketplace = json.loads(
            (ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8")
        )
        antigravity = json.loads(
            (PLUGIN / "plugin.json").read_text(encoding="utf-8")
        )

        self.assertEqual(codex["name"], "develoop")
        self.assertEqual(claude["name"], "develoop")
        self.assertEqual(marketplace["plugins"][0]["name"], "develoop")
        self.assertEqual(antigravity["name"], "develoop")
        self.assertEqual(codex["version"], "0.1.4")
        self.assertEqual(claude["version"], "0.1.4")
        self.assertEqual(marketplace["version"], "0.1.4")
        self.assertEqual(marketplace["plugins"][0]["version"], "0.1.4")
        self.assertEqual(antigravity["version"], codex["version"])
        self.assertEqual(Path(antigravity["logo"]), Path(codex["interface"]["logo"]))
        self.assertTrue((PLUGIN / antigravity["logo"]).is_file())
        self.assertEqual(claude["skills"], codex["skills"])
        self.assertEqual(ROOT / marketplace["plugins"][0]["source"], PLUGIN)
        codex_marketplace = json.loads(
            (ROOT / ".agents/plugins/marketplace.json").read_text(encoding="utf-8")
        )
        self.assertEqual(ROOT / codex_marketplace["plugins"][0]["source"]["path"], PLUGIN)

    def test_writing_strategy_is_included_but_not_marketed(self) -> None:
        self.assertTrue((PLUGIN / "skills" / "writing-strategy" / "SKILL.md").is_file())
        codex = json.loads(
            (PLUGIN / ".codex-plugin" / "plugin.json").read_text(encoding="utf-8")
        )
        claude = json.loads(
            (PLUGIN / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8")
        )
        marketing = " ".join(
            [
                codex["description"],
                codex["interface"]["shortDescription"],
                codex["interface"]["longDescription"],
                *codex["keywords"],
                *codex["interface"]["defaultPrompt"],
                claude["description"],
                *claude["keywords"],
            ]
        ).lower()
        self.assertNotIn("writing", marketing)
        self.assertNotIn("strategy", marketing)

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
