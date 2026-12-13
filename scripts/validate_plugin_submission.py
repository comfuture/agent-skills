#!/usr/bin/env python3
"""Validate plugins and their independent OpenAI submission ZIPs."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PACKAGES = {
    "develoop": ("0.1.5", "MIT", "Developer Tools"),
    "writing": ("0.1.0", "MIT AND CC-BY-NC-SA-4.0", "Writing"),
    "3d-printing": ("0.1.0", "MIT", "Developer Tools"),
}
OPENAI_INTERFACE_FIELDS = {
    "displayName",
    "shortDescription",
    "longDescription",
    "developerName",
    "category",
    "capabilities",
    "websiteURL",
    "supportURL",
    "privacyPolicyURL",
    "termsOfServiceURL",
    "defaultPrompt",
    "composerIcon",
    "logo",
}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise SystemExit(message)


def validate(name: str) -> None:
    version, license_id, category = PACKAGES[name]
    plugin = ROOT / "plugins" / name
    manifest_path = plugin / ".codex-plugin/plugin.json"
    test_cases = plugin / "submission/test-cases.json"
    release_notes = plugin / "submission/release-notes.md"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    cases = json.loads(test_cases.read_text(encoding="utf-8"))
    interface = manifest["interface"]

    require(isinstance(interface, dict), "plugin interface must be an object")
    require(manifest["name"] == name, "plugin name mismatch")
    require(manifest["version"] == version, "submission version mismatch")
    require(
        manifest["license"] == license_id,
        "license declaration mismatch",
    )
    require(manifest["author"]["name"] == "Changkyun Kim", "publisher mismatch")
    require(
        manifest["author"]["email"] == "comfuture@gmail.com",
        "publisher email mismatch",
    )
    require(interface["category"] == category, "category mismatch")
    require(
        1 <= len(interface["shortDescription"]) <= 30,
        "short description must be 1-30 characters",
    )
    require(bool(interface["longDescription"]), "long description is required")

    for key in ("websiteURL", "supportURL", "privacyPolicyURL", "termsOfServiceURL"):
        require(interface[key].startswith("https://"), f"{key} must use HTTPS")
    require(
        1 <= len(interface["defaultPrompt"]) <= 3
        and all(0 < len(prompt) <= 128 for prompt in interface["defaultPrompt"]),
        "provide up to three starter prompts, each at most 128 characters",
    )
    for key in ("composerIcon", "logo"):
        require((plugin / interface[key]).is_file(), f"missing asset: {interface[key]}")

    marketing = " ".join(
        [
            manifest["description"],
            interface["shortDescription"],
            interface["longDescription"],
            *manifest["keywords"],
            *interface["defaultPrompt"],
        ]
    ).lower()
    if name == "develoop":
        require("writing" not in marketing and "strategy" not in marketing,
                "writing-strategy is marketed in the Develoop manifest")

    require(cases["plugin"] == name, "test-case plugin mismatch")
    require(cases["submissionType"] == "skills_only", "submission type mismatch")
    require(len(cases["positive"]) == 5, "exactly five positive cases are required")
    require(len(cases["negative"]) == 3, "exactly three negative cases are required")
    all_cases = cases["positive"] + cases["negative"]
    require(len({case["id"] for case in all_cases}) == 8, "test IDs must be unique")
    for case in all_cases:
        for key in ("title", "prompt", "expectedBehavior", "validation"):
            require(bool(case.get(key)), f"{case['id']} is missing {key}")
        require(
            (ROOT / case["validation"]).is_file(),
            f"missing validation evidence for {case['id']}",
        )

    require(release_notes.is_file(), "release notes are required")
    require(release_notes.stat().st_size > 0, "release notes cannot be empty")

    license_text = (ROOT / "LICENSE").read_text(encoding="utf-8")
    if license_id == "MIT":
        license_text = license_text[license_text.index("MIT License\n"):]
    else:
        license_text = license_text.replace("plugins/writing/skills/", "skills/")
    require((plugin / "LICENSE").read_text(encoding="utf-8") == license_text,
            f"incorrect license text for {name}")

    with tempfile.TemporaryDirectory() as temporary:
        archive = Path(temporary) / f"{name}-openai.zip"
        builder = "scripts/build_openai_bundle.py"
        build = subprocess.run(
            [
                sys.executable,
                builder, "--plugin", name,
                "--output",
                str(archive),
            ],
            cwd=ROOT,
            check=False,
            capture_output=True,
            text=True,
        )
        require(build.returncode == 0, build.stdout + build.stderr)
        with zipfile.ZipFile(archive) as bundle:
            names = set(bundle.namelist())
            require(
                ".codex-plugin/" in names
                and bundle.getinfo(".codex-plugin/").is_dir(),
                "OpenAI bundle must include standard directory entries",
            )
            require(
                ".codex-plugin/plugin.json" in names,
                "OpenAI bundle is missing the Codex manifest",
            )
            require(
                "plugin.json" not in names,
                "OpenAI bundle must exclude the Antigravity manifest",
            )
            require(
                ".claude-plugin/plugin.json" not in names,
                "OpenAI bundle must exclude the Claude manifest",
            )
            archived_manifest = json.loads(
                bundle.read(".codex-plugin/plugin.json").decode("utf-8")
            )
            require(
                isinstance(archived_manifest.get("interface"), dict),
                "OpenAI bundle interface must be an object",
            )
            require(
                set(archived_manifest["interface"]) == OPENAI_INTERFACE_FIELDS,
                "OpenAI bundle interface must contain only portal-supported fields",
            )
            require(
                archived_manifest["interface"]
                == {key: interface[key] for key in OPENAI_INTERFACE_FIELDS},
                "OpenAI bundle must preserve the submitted listing metadata",
            )
            require(
                archived_manifest["extensions"]["com.openai"]["publication"]["release_notes"]
                == release_notes.read_text(encoding="utf-8").strip(),
                "OpenAI bundle must include the current release notes",
            )
            require(
                bundle.getinfo(".codex-plugin/plugin.json").internal_attr & 1 == 1,
                "OpenAI bundle manifest must be marked as text",
            )
            require(
                bundle.getinfo("assets/logo.png").internal_attr & 1 == 0,
                "OpenAI bundle logo must remain marked as binary",
            )
            if name == "develoop":
                executable = bundle.getinfo(
                    "skills/gh-autoreview-resolve/scripts/inspect_review_state.py"
                )
                require(
                    (executable.external_attr >> 16) & 0o111 == 0o111,
                    "OpenAI bundle must preserve executable script permissions",
                )
            elif name == "3d-printing":
                for example in (plugin / "skills/design-for-fdm/references").glob("*.scad"):
                    path = example.relative_to(plugin).as_posix()
                    require(bundle.getinfo(path).internal_attr & 1 == 1,
                            f"{path} must be marked as text")
            elif name == "writing":
                require(
                    "skills/writing-review/scripts/check_consistency.py" in names,
                    "Writing must include the consistency checker",
                )
                for skill in ("writing-strategy", "writing-editor", "writing-review"):
                    require(
                        f"skills/{skill}/LICENSE.md" in names,
                        f"Writing must include the {skill} content license",
                    )

        internal_output = plugin / "assets" / "must-not-be-created.zip"
        rejected = subprocess.run(
            [
                sys.executable,
                builder, "--plugin", name,
                "--output",
                str(internal_output),
            ],
            cwd=ROOT,
            check=False,
            capture_output=True,
            text=True,
        )
        require(
            rejected.returncode != 0,
            "OpenAI bundle builder must reject output inside the plugin",
        )
        require(
            not internal_output.exists(),
            "rejected internal output path must not be created",
        )

    print(f"{name} public-submission payload is valid (5 positive, 3 negative).")


if __name__ == "__main__":
    for plugin_name in PACKAGES:
        validate(plugin_name)
