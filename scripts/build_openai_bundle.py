#!/usr/bin/env python3
"""Build a deterministic, OpenAI-only plugin submission ZIP."""

from __future__ import annotations

import argparse
import json
import stat
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PLUGINS = ROOT / "plugins"
MANIFEST = Path(".codex-plugin/plugin.json")
EXPECTED_SKILLS = {
    "develoop": {
        "cleanup-slops",
        "gh-autoreview-resolve",
        "gh-create-issue",
        "gh-implement-issue",
        "workspace-cleanup",
    },
    "writing": {"writing-editor", "writing-review", "writing-strategy"},
    "3d-printing": {"design-for-fdm"},
}
INCLUDED_ROOT_FILES = {
    MANIFEST,
    Path("LICENSE"),
    Path("README.md"),
}
INCLUDED_DIRECTORIES = {
    "assets",
    "skills",
}
IGNORED_NAMES = {
    ".DS_Store",
    "__pycache__",
}
IGNORED_SUFFIXES = {
    ".pyc",
}
TEXT_FILENAMES = {
    "LICENSE",
}
TEXT_SUFFIXES = {
    ".json",
    ".md",
    ".py",
    ".scad",
    ".txt",
    ".yaml",
    ".yml",
}
OPENAI_INTERFACE_FIELDS = (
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
)
ZIP_TIMESTAMP = (1980, 1, 1, 0, 0, 0)


def parse_args(plugin_name: str | None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Build an OpenAI Marketplace submission ZIP."
    )
    if plugin_name is None:
        parser.add_argument("--plugin", choices=sorted(EXPECTED_SKILLS), required=True)
    else:
        parser.set_defaults(plugin=plugin_name)
    parser.add_argument(
        "--output",
        type=Path,
        required=True,
        help="Destination ZIP path.",
    )
    return parser.parse_args()


def validated_output_path(output: Path) -> Path:
    resolved = output.expanduser().resolve()
    try:
        resolved.relative_to(PLUGINS.resolve())
    except ValueError:
        return resolved
    raise SystemExit("--output must be outside plugins/")


def included_files(plugin: Path) -> list[Path]:
    paths = set()
    for relative in INCLUDED_ROOT_FILES:
        source = plugin / relative
        if source.is_symlink() or not source.is_file():
            raise SystemExit(f"Missing or linked plugin file: {relative}")
        paths.add(relative)
    for directory in INCLUDED_DIRECTORIES:
        root = plugin / directory
        if root.is_symlink():
            raise SystemExit(f"Plugin directory must not be a symlink: {directory}")
        for path in root.rglob("*"):
            if path.is_symlink():
                raise SystemExit(f"Plugin must not contain symlinks: {path.relative_to(plugin)}")
            if (
                path.is_file()
                and not IGNORED_NAMES.intersection(path.parts)
                and path.suffix not in IGNORED_SUFFIXES
            ):
                paths.add(path.relative_to(plugin))
    return sorted(paths, key=lambda path: path.as_posix())


def openai_submission_manifest(plugin: Path) -> dict[str, object]:
    manifest = json.loads((plugin / MANIFEST).read_text(encoding="utf-8"))
    if manifest.get("name") != plugin.name:
        raise SystemExit(f"Expected a manifest for {plugin.name}")
    interface = manifest.get("interface")
    if not isinstance(interface, dict):
        raise SystemExit(".codex-plugin/plugin.json interface must be an object")

    missing = [field for field in OPENAI_INTERFACE_FIELDS if field not in interface]
    if missing:
        raise SystemExit(
            "OpenAI bundle interface is missing required fields: "
            + ", ".join(missing)
        )

    return {
        **manifest,
        "interface": {
            field: interface[field]
            for field in OPENAI_INTERFACE_FIELDS
        },
        "extensions": {
            **manifest.get("extensions", {}),
            "com.openai": {
                **manifest.get("extensions", {}).get("com.openai", {}),
                "publication": {
                    **manifest.get("extensions", {})
                    .get("com.openai", {})
                    .get("publication", {}),
                    "release_notes": (plugin / "submission" / "release-notes.md")
                    .read_text(encoding="utf-8")
                    .strip(),
                },
            },
        },
    }


def validate_payload(plugin: Path, paths: list[Path]) -> None:
    expected = EXPECTED_SKILLS[plugin.name]
    skills = {path.parts[1] for path in paths if path.parts[0] == "skills"}
    if skills != expected:
        raise SystemExit(
            f"Unexpected skill inventory: missing {sorted(expected - skills)}, "
            f"extra {sorted(skills - expected)}"
        )
    for name in sorted(skills):
        skill = Path("skills") / name
        for required_file in (skill / "SKILL.md", skill / "agents/openai.yaml"):
            if required_file not in paths:
                raise SystemExit(f"Missing plugin file: {required_file}")
    if plugin.name == "3d-printing":
        refs = Path("skills/design-for-fdm/references")
        for filename in (
            "tools.md", "modeling.md", "fits.md", "examples.md", "slicing.md",
            "hardware.md", "bosl2.md", "clearance.scad", "mcad-fasteners.scad",
            "insert-boss.scad", "bosl2-box.scad", "bosl2-slide.scad", "bosl2-snap.scad",
        ):
            if refs / filename not in paths:
                raise SystemExit(f"Missing 3D Printing file: {refs / filename}")
    if plugin.name == "writing":
        for relative in (
            "writing-strategy/LICENSE.md",
            "writing-strategy/references/index.md",
            "writing-editor/LICENSE.md",
            "writing-editor/references/drafting.md",
            "writing-review/LICENSE.md",
            "writing-review/scripts/check_consistency.py",
            "writing-review/references/humanize-ai-writing.md",
            "writing-review/references/korean-prose.md",
            "writing-review/references/review-examples.md",
        ):
            if Path("skills") / relative not in paths:
                raise SystemExit(f"Missing Writing file: {relative}")

        # Standalone installers copy just one skill directory.
        guide = Path("references/prose-guidelines.md")
        editor = plugin / "skills/writing-editor" / guide
        review = plugin / "skills/writing-review" / guide
        if not editor.is_file() or not review.is_file() or editor.read_bytes() != review.read_bytes():
            raise SystemExit("Copy writing-editor/references/prose-guidelines.md to writing-review/references/")

    forbidden = {
        Path("plugin.json"),
        Path(".claude-plugin/plugin.json"),
    }
    unexpected = forbidden.intersection(paths)
    if unexpected:
        names = ", ".join(path.as_posix() for path in sorted(unexpected))
        raise SystemExit(f"OpenAI bundle includes compatibility manifests: {names}")


def archive_directories(paths: list[Path]) -> list[Path]:
    directories = {
        parent
        for path in paths
        for parent in path.parents
        if parent != Path(".")
    }
    return sorted(directories, key=lambda path: path.as_posix())


def is_text_payload(path: Path) -> bool:
    return path.name in TEXT_FILENAMES or path.suffix in TEXT_SUFFIXES


def write_zip(plugin: Path, output: Path, paths: list[Path]) -> None:
    manifest = openai_submission_manifest(plugin)
    output = output.expanduser().resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(
        output,
        mode="w",
        compression=zipfile.ZIP_DEFLATED,
        compresslevel=9,
    ) as archive:
        for relative in archive_directories(paths):
            info = zipfile.ZipInfo(f"{relative.as_posix()}/", date_time=ZIP_TIMESTAMP)
            info.compress_type = zipfile.ZIP_STORED
            info.create_system = 3
            info.external_attr = ((stat.S_IFDIR | 0o755) << 16) | 0x10
            archive.writestr(info, b"")

        for relative in paths:
            source = plugin / relative
            info = zipfile.ZipInfo(relative.as_posix(), date_time=ZIP_TIMESTAMP)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.create_system = 3
            info.internal_attr = 1 if is_text_payload(relative) else 0
            permissions = 0o755 if source.stat().st_mode & 0o111 else 0o644
            info.external_attr = (stat.S_IFREG | permissions) << 16
            if relative == MANIFEST:
                payload = (
                    json.dumps(
                        manifest,
                        ensure_ascii=False,
                        indent=2,
                    )
                    + "\n"
                ).encode("utf-8")
            else:
                payload = source.read_bytes()
            archive.writestr(info, payload)


def main(plugin_name: str | None = None) -> None:
    args = parse_args(plugin_name)
    plugin = PLUGINS / args.plugin
    output = validated_output_path(args.output)
    paths = included_files(plugin)
    validate_payload(plugin, paths)
    write_zip(plugin, output, paths)
    print(f"Wrote {output} ({len(paths)} files)")


if __name__ == "__main__":
    main()
