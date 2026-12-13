# Agent Skills

Choose a plugin for the work you want to do.

| Plugin | Skills | Install |
| --- | --- | --- |
| [Develoop](plugins/develoop/) | Five GitHub development workflows | [Setup](#install-develoop) |
| [Writing](plugins/writing/) | `writing-strategy` for outlines, `writing-editor` for drafts, and `writing-review` for feedback and revision | [Setup](#install-writing) |

Both plugins support Codex, Claude Code, Antigravity, and standalone Agent
Skills installers. The repository marketplace keeps its original ID,
`develoop`, so existing registrations continue to work. Installing one plugin
does not require the other.

## Develoop

Develoop closes the loop on GitHub work with portable Agent Skills for
evidence-backed issue creation, issue-to-PR implementation, behavior-preserving
state cleanup, bounded automated-review resolution, and task-owned workspace cleanup.

Public information, support, and policies are available at
[develoop.comfuture.chatgpt.site](https://develoop.comfuture.chatgpt.site).

### Development skills

- `gh-create-issue`: Research context and create an implementation-ready
  GitHub issue or reviewed issue draft.
- `gh-implement-issue`: Implement one GitHub issue through a narrow branch,
  atomic commits, validation, push, and an accurate pull request.
- `cleanup-slops`: Find implicit state machines across a repository or PR and
  simplify redundant state while preserving behavior and essential transitions.
- `gh-autoreview-resolve`: Run a bounded automated-review loop, validate
  findings, resolve in-scope feedback, and prevent review scope creep.
- `workspace-cleanup`: Inspect temporary worktrees, build output and task-owned
  processes, preserve recoverable work, and carry out authorized cleanup.

## Install Writing

Writing Strategy helps you choose a structure and plan an outline. Writing
Editor turns notes into a new draft. Writing Review checks an existing piece
for missing evidence, contradictions, repetition, and shifts in voice.
It revises the text when requested. Both drafting and revision use the same
guidance on AI filler and translationese.

Try `Use $writing-review to flag gaps in the evidence without changing my report.`

Register the marketplace once per host. From a checkout, choose the commands
for your host.

```bash
# Codex
codex plugin marketplace add "$PWD"
codex plugin add writing@develoop

# Claude Code
claude plugin marketplace add "$PWD"
claude plugin install writing@develoop --scope user

# Antigravity
agy plugin install ./plugins/writing
```

| Task | Codex | Claude Code | Antigravity |
| --- | --- | --- | --- |
| Plan a structure | `$writing-strategy` | `/writing:writing-strategy` | `/writing-strategy` |
| Draft from notes | `$writing-editor` | `/writing:writing-editor` | `/writing-editor` |
| Review or revise | `$writing-review` | `/writing:writing-review` | `/writing-review` |

See the [Writing guide](plugins/writing/README.md)
for remote installation, examples, and license details.

**Upgrading from Develoop 0.1.4 or earlier.** Starting with Develoop 0.1.5,
install Writing separately to keep using `writing-strategy`. If your current
Develoop package still bundles it, update Develoop first to avoid duplicate
skills. Refresh an existing Claude catalog with
`claude plugin marketplace update develoop`.

## Install Develoop

### OpenAI / Codex

For the code in this checkout, run `codex plugin marketplace add "$PWD"`
once, then `codex plugin add develoop@develoop`.

For the published version, sign in to Codex with ChatGPT. The directory
version may lag behind this checkout.

```bash
codex plugin add develoop@openai-curated-remote
```

Or install it from the OpenAI Curated Directory:

[Open Develoop in the OpenAI Plugins Directory](https://chatgpt.com/plugins/plugins_6a69ee33e3048191ab7da89ec70dbbe2)
and select **Add** after signing in.

Start a new task after installation. Codex invokes skills as
`$gh-create-issue`, `$gh-implement-issue`, `$cleanup-slops`,
`$gh-autoreview-resolve`, and `$workspace-cleanup`.

Start a cleanup pass with:

```text
Use $cleanup-slops to find all of the implicit state machines in my app.
```

For a PR, specify its number or URL to keep cleanup within the implementation
and its relevant dependencies.

To inspect what a finished task left on disk, try
`Use $workspace-cleanup to audit this task's worktrees and build output. Show me what depends on each path.`

### Claude Code

```bash
claude plugin marketplace add comfuture/agent-skills
claude plugin install develoop@develoop --scope user
```

Reload plugins or start a new session. Claude Code invokes namespaced skills
such as `/develoop:gh-create-issue`.

For local plugin development:

```bash
claude --plugin-dir plugins/develoop
```

### Antigravity

```bash
agy plugins install https://github.com/comfuture/agent-skills/tree/main/plugins/develoop
agy plugin list
```

Antigravity invokes installed skills by their frontmatter names, such as
`/gh-implement-issue`.

## Install Standalone Skills

Standalone installers discover all eight skills across both plugins.
Installing the repository root with Antigravity also installs both plugins.
Use `agy plugin install ./plugins/develoop` or `agy plugin install ./plugins/writing`
to select one locally.
If you pinned a repository path such as `skills/gh-create-issue`, change it
to `plugins/develoop/skills/gh-create-issue`. For writing, the new path is
`plugins/writing/skills/writing-strategy`. Skill names are unchanged.

List the available skills:

```bash
npx skills add comfuture/agent-skills --list
```

The wildcard installs both sets of skills for every detected agent.

```bash
npx skills add comfuture/agent-skills --skill '*' --agent '*' -y
```

Install one skill for a specific host:

```bash
npx skills add comfuture/agent-skills --skill gh-create-issue -g -a claude-code -y
npx skills add comfuture/agent-skills --skill writing-strategy -g -a codex -y
npx skills add comfuture/agent-skills --skill writing-editor -g -a codex -y
npx skills add comfuture/agent-skills --skill writing-review -g -a codex -y
```

Use GitHub CLI v2.92.0 or later to install each skill directly under the
host's skills directory.

```bash
gh skill install comfuture/agent-skills gh-create-issue --agent claude-code --scope user
gh skill install comfuture/agent-skills gh-implement-issue --agent codex --scope user
gh skill install comfuture/agent-skills gh-autoreview-resolve --agent universal --scope user
```

If GitHub CLI prints `(could not read directory)` in the installation
summary, check the installed names with `gh skill list --scope user`.
The CLI may print a plugin prefix in the summary even though it
installed each skill directly under the host's skills directory.

For a user-level Codex mirror, the helper installs the skills listed in
`managed-skills.txt` by default. Pass `--no-agents` to keep your existing
`$CODEX_HOME/AGENTS.md`.

```bash
scripts/install.sh
scripts/install.sh gh-create-issue
scripts/install.sh --dry-run
```

## Safety

Review the skills before installing them. They may read local repositories and
GitHub state or, when the user authorizes it, create issues, branches, commits,
pull requests, review replies, thread resolutions, and merges. Workspace cleanup
can also remove explicitly scoped local files and stop task-owned processes.

Develoop does not operate a backend or receive GitHub credentials. Your agent
host, GitHub integration, GitHub CLI, and model provider process data under
their own policies. Use least-privilege credentials, protect unrelated work,
review diffs and remote writes, and remove secrets or private data from public
issues and comments.

This repository is personally maintained and provided without support
guarantees or warranty. Pin a tag or commit when repeatability matters.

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

## License

Repository code, scripts, supporting metadata, and the development workflow
skills are licensed under MIT unless otherwise stated. See `LICENSE`.

[Writing Strategy](plugins/writing/skills/writing-strategy/LICENSE.md),
[Writing Editor](plugins/writing/skills/writing-editor/LICENSE.md), and
[Writing Review](plugins/writing/skills/writing-review/LICENSE.md) skill content
is licensed separately under CC-BY-NC-SA-4.0.
