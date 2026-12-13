# Agent Skills

This is [comfuture](https://github.com/comfuture)’s personal collection of
agent skills. Each plugin installs independently.

| Plugin | What it helps with |
| --- | --- |
| [Develoop](plugins/develoop/README.md) | Create GitHub issues, implement changes, review pull requests, and clean up workspaces. |
| [Writing](plugins/writing/README.md) | Plan an outline, draft prose, and review or revise a piece for clarity and consistency. |

## Install

Register the `comfuture` marketplace from GitHub once per host.
If you registered the old `develoop` marketplace, follow the
[migration guide](MIGRATION.md) first.

| Host | Register the marketplace |
| --- | --- |
| Codex | `codex plugin marketplace add comfuture/agent-skills` |
| Claude Code | `claude plugin marketplace add comfuture/agent-skills` |

Run the command for the plugin you want. Antigravity installs directly.

| Host | Develoop | Writing |
| --- | --- | --- |
| Codex | `codex plugin add develoop@comfuture` | `codex plugin add writing@comfuture` |
| Claude Code | `claude plugin install develoop@comfuture --scope user` | `claude plugin install writing@comfuture --scope user` |
| Antigravity | `agy plugin install https://github.com/comfuture/agent-skills/tree/main/plugins/develoop` | `agy plugin install https://github.com/comfuture/agent-skills/tree/main/plugins/writing` |

For individual skills, run `npx skills add comfuture/agent-skills` and
select the skills and hosts you want.
