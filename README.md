# Develoop

Develoop closes the loop on GitHub work with portable Agent Skills for
evidence-backed issue creation, issue-to-PR implementation, behavior-preserving
state cleanup, bounded automated-review resolution, and task-owned workspace cleanup.

The same workflows are packaged for Codex, Claude Code, Antigravity, and the
open Agent Skills layout. Each host uses its own GitHub integration, shell,
browser, delegation, and approval capabilities without changing the workflow
contract.

Public information, support, and policies are available at
[develoop.comfuture.chatgpt.site](https://develoop.comfuture.chatgpt.site).

## Core Skills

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

The repository also includes `writing-strategy`, a separately licensed writing
structure skill. It remains installable and bundled, but is intentionally not
part of Develoop's product description, search keywords, or starter prompts.

## Install Develoop

### OpenAI / Codex

Sign in to Codex with ChatGPT, then install Develoop from the command line.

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
agy plugins install https://github.com/comfuture/agent-skills
agy plugin list
```

Antigravity invokes installed skills by their frontmatter names, such as
`/gh-implement-issue`.

## Install Standalone Skills

Standalone installers discover the six skills in `plugins/develoop/skills/`.
If you pinned a repository path such as `skills/gh-create-issue`, change it
to `plugins/develoop/skills/gh-create-issue`. Skill names are unchanged.

List the available skills:

```bash
npx skills add comfuture/agent-skills --list
```

Install every skill for every detected agent:

```bash
npx skills add comfuture/agent-skills --skill '*' --agent '*' -y
```

Install one skill for a specific host:

```bash
npx skills add comfuture/agent-skills --skill gh-create-issue -g -a claude-code -y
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
The CLI may print a `develoop/` prefix in the summary even though it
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

- `plugins/develoop/skills/` contains the single source for standalone
  installs and all three plugin hosts.
- `plugins/develoop/` packages the skills with the Codex, Claude Code, and
  Antigravity manifests, assets, and licenses.
- `.agents/plugins/marketplace.json` registers the plugin with Codex.
- `.claude-plugin/marketplace.json` registers it with Claude Code.
- `scripts/validate_plugin_submission.py` checks the submission metadata,
  licensing, and generated ZIP.
- `scripts/build_develoop_openai_bundle.py` builds a deterministic OpenAI
  submission ZIP that excludes the Claude Code and Antigravity manifests.
- `website/` contains the product, support, privacy, terms, and release pages.

Edit skills directly in `plugins/develoop/skills/`. If you edited a local
mirror under `~/.codex/skills`, check the export target first. Exporting
replaces the selected skill directory, including removal of files absent
from the local mirror.

```bash
scripts/export-from-codex.sh --no-agents --dry-run gh-create-issue
scripts/export-from-codex.sh --no-agents gh-create-issue
```

## Validation

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests
PYTHONDONTWRITEBYTECODE=1 python3 plugins/develoop/skills/gh-autoreview-resolve/scripts/inspect_review_state.py --self-test
python3 scripts/validate_plugin_submission.py
python3 scripts/build_develoop_openai_bundle.py \
  --output /tmp/develoop-openai.zip
npx skills add . --list
gh skill publish --dry-run
claude plugin validate plugins/develoop --strict
claude plugin validate . --strict
agy plugin validate plugins/develoop --strict
```

To test the checkout in Codex, run these commands from the repository root
with a temporary Codex home. Check that Develoop is installed and enabled.

```bash
(
  set -e
  CODEX_HOME="$(mktemp -d)"
  export CODEX_HOME
  trap 'rm -rf "$CODEX_HOME"' EXIT
  codex plugin marketplace add "$PWD"
  codex plugin add develoop@develoop
  codex plugin list --marketplace develoop --json
)
```

## License

Repository code, scripts, supporting metadata, and the development workflow
skills are licensed under MIT unless otherwise stated. See `LICENSE`.

The `writing-strategy` skill content is licensed separately under
CC-BY-NC-SA-4.0. See [its license](plugins/develoop/skills/writing-strategy/LICENSE.md).
