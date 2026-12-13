# Develoop

Develoop packages a continuous GitHub delivery loop for Codex, Claude Code,
Antigravity, and Agent Skills-compatible hosts.

## Included skills

- `gh-create-issue`: research and create an implementation-ready issue.
- `gh-implement-issue`: carry one issue through a validated pull request.
- `cleanup-slops`: find implicit state machines across a repository or PR and
  simplify redundant state without changing behavior.
- `gh-autoreview-resolve`: run a bounded automated-review and resolution loop.
- `workspace-cleanup`: plan and verify removal of task-owned intermediates,
  worktrees and processes while preserving recoverable work and caches.

## Try it

> Create a GitHub issue for this bug with a minimal reproduction and acceptance criteria.

> Implement issue #42, run the relevant tests, and open a draft pull request.

> Review PR #17, verify the automated findings, and resolve the ones you address.

> Use $workspace-cleanup to audit this task's worktrees and build output. Show me what depends on each path.

## Install

Develoop 0.1.5 includes five development skills. If you used the writing
tools in an earlier version, see the
[Writing upgrade guide](https://github.com/comfuture/agent-skills/tree/main/plugins/writing#upgrading-from-develoop).

If you registered the old `develoop` marketplace, follow the
[migration guide](https://github.com/comfuture/agent-skills/blob/main/MIGRATION.md)
before installing from GitHub.

### Codex

Sign in to Codex with ChatGPT and select **Add** in the
[OpenAI Plugins Directory](https://chatgpt.com/plugins/plugins_6a69ee33e3048191ab7da89ec70dbbe2)
or install the published version from the command line.

```bash
codex plugin add develoop@openai-curated-remote
```

To use the GitHub version instead, register the `comfuture` marketplace
once and install Develoop. The two channels can have different versions.
Choose one to avoid duplicate skills.

```bash
codex plugin marketplace add comfuture/agent-skills
codex plugin add develoop@comfuture
```

Start a new task after installation. Invoke skills as `$gh-create-issue`,
`$gh-implement-issue`, `$cleanup-slops`, `$gh-autoreview-resolve`, and
`$workspace-cleanup`.

Start with `Use $cleanup-slops to find all of the implicit state machines in my
app.` Supply a PR number or URL to limit cleanup to that implementation and its
relevant dependencies.

### Claude Code

```bash
claude plugin marketplace add comfuture/agent-skills
claude plugin install develoop@comfuture --scope user
```

Reload plugins or start a new session. Invoke namespaced skills such as
`/develoop:gh-create-issue`.

For local development, run `claude --plugin-dir ./plugins/develoop`
from the repository root.

### Antigravity

```bash
agy plugin install https://github.com/comfuture/agent-skills/tree/main/plugins/develoop
agy plugin list
```

From a checkout, use `agy plugin install ./plugins/develoop` to select this
plugin. Invoke installed skills by their frontmatter names, such as
`/gh-implement-issue`.

### Standalone Agent Skills

Standalone installers discover all five skills in this plugin's `skills/`
directory at `plugins/develoop/skills/` in the repository.

```bash
npx skills add https://github.com/comfuture/agent-skills/tree/main/plugins/develoop/skills --skill '*' --agent '*' -y
```

For a single skill, choose its host and installation scope.

```bash
npx skills add comfuture/agent-skills --skill gh-create-issue -g -a claude-code -y
gh skill install comfuture/agent-skills gh-implement-issue --agent codex --scope user
gh skill install comfuture/agent-skills gh-autoreview-resolve --agent universal --scope user
```

If you pinned an older path such as `skills/gh-create-issue`, update it
to `plugins/develoop/skills/gh-create-issue`. From a checkout, run
`scripts/install.sh --no-agents gh-create-issue` for a local Codex copy
that preserves your existing `AGENTS.md`.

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

## Public information

- Website: https://develoop.comfuture.chatgpt.site
- Support: https://develoop.comfuture.chatgpt.site/support
- Privacy: https://develoop.comfuture.chatgpt.site/privacy
- Terms: https://develoop.comfuture.chatgpt.site/terms
- Releases: https://develoop.comfuture.chatgpt.site/releases
- Source: https://github.com/comfuture/agent-skills

Repository code and the development workflow skills are licensed under MIT.
