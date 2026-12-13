# Maintaining Agent Skills

Run these commands from the repository root.

## Package Layout

- `plugins/<plugin>/skills/` is the single source for each skill. Each
  plugin ships its own manifests, logo, README, licenses, and submission files.
- `.agents/plugins/marketplace.json` and `.claude-plugin/marketplace.json`
  register both plugins under separate names.
- `scripts/validate_plugin_submission.py` validates both submission packages.
- `scripts/build_openai_bundle.py` builds a separate deterministic ZIP for
  each plugin. The original `build_develoop_openai_bundle.py` command still
  builds Develoop.
- `website/` contains the product, support, privacy, terms, and release pages.

Edit skills in the owning plugin’s `skills/` directory. If you edited a local
mirror under `~/.codex/skills`, check the export target first. Exporting
replaces the selected skill directory, including removal of files absent
from the local mirror.

```bash
scripts/export-from-codex.sh --no-agents --dry-run gh-create-issue
scripts/export-from-codex.sh --no-agents gh-create-issue
```

Standalone installs include just one skill directory. Edit the shared
[prose guidelines](plugins/writing/skills/writing-editor/references/prose-guidelines.md)
in Writing Editor and copy them to Writing Review. The bundle build checks
that the two files match.

```bash
cp plugins/writing/skills/writing-editor/references/prose-guidelines.md plugins/writing/skills/writing-review/references/
```

## Validation

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests
PYTHONDONTWRITEBYTECODE=1 python3 plugins/develoop/skills/gh-autoreview-resolve/scripts/inspect_review_state.py --self-test
python3 scripts/validate_plugin_submission.py
python3 scripts/build_openai_bundle.py --plugin develoop --output /tmp/develoop-openai.zip
python3 scripts/build_openai_bundle.py --plugin writing --output /tmp/writing-openai.zip
npx skills add . --list
gh skill publish --dry-run
claude plugin validate plugins/develoop --strict
claude plugin validate plugins/writing --strict
claude plugin validate . --strict
agy plugin validate plugins/develoop --strict
agy plugin validate plugins/writing --strict
```

To test the checkout in Codex, run these commands from the repository root
with a temporary Codex home. Check that both plugins are enabled.

```bash
(
  set -e
  CODEX_HOME="$(mktemp -d)"
  export CODEX_HOME
  trap 'rm -rf "$CODEX_HOME"' EXIT
  codex plugin marketplace add "$PWD"
  codex plugin add develoop@develoop
  codex plugin add writing@develoop
  codex plugin list --marketplace develoop --json
)
```
