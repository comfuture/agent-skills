# Maintaining Agent Skills

Run these commands from the repository root.

## Package Layout

- `plugins/<plugin>/skills/` is the single source for each skill. Each
  plugin ships its own manifests, logo, README, licenses, and submission files.
- `.agents/plugins/marketplace.json` and `.claude-plugin/marketplace.json`
  register the plugins under the `comfuture` marketplace ID. The OpenAI
  directory uses its own marketplace and plugin IDs.
- `scripts/validate_plugin_submission.py` validates all submission packages.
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
python3 scripts/build_openai_bundle.py --plugin 3d-printing --output /tmp/3d-printing-openai.zip
npx skills add . --list
gh skill publish --dry-run
claude plugin validate plugins/develoop --strict
claude plugin validate plugins/writing --strict
claude plugin validate plugins/3d-printing --strict
claude plugin validate . --strict
agy plugin validate plugins/develoop --strict
agy plugin validate plugins/writing --strict
agy plugin validate plugins/3d-printing --strict
```

The FDM mesh tests run when OpenSCAD with bundled MCAD is on PATH.
For the BOSL2 tests, set `OPENSCADPATH` to the parent directory of the
[tested BOSL2 checkout](plugins/3d-printing/skills/design-for-fdm/references/examples.md).
The tests do not fetch external libraries.

To test the GitHub installation in a temporary Codex home, use the following
commands after the catalog changes reach the default branch. To check an
unpublished change locally, substitute `.` for `comfuture/agent-skills`
in the registration command while in the repository root.

```bash
(
  set -e
  CODEX_HOME="$(mktemp -d)"
  export CODEX_HOME
  trap 'rm -rf "$CODEX_HOME"' EXIT
  codex plugin marketplace add comfuture/agent-skills
  codex plugin add develoop@comfuture
  codex plugin add writing@comfuture
  codex plugin add 3d-printing@comfuture
  codex plugin list --marketplace comfuture --json
)
```
