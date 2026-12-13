# Agent Skills

This is [comfuture](https://github.com/comfuture)’s personal collection of
agent skills. Each plugin installs independently.

| Plugin | What it helps with |
| --- | --- |
| [Develoop](plugins/develoop/README.md) | Create GitHub issues, implement changes, review pull requests, and clean up workspaces. |
| [Writing](plugins/writing/README.md) | Plan an outline, draft prose, and review or revise a piece for clarity and consistency. |

## Install

From the repository root, register the marketplace once for your host.
Both plugins use the marketplace ID `develoop`.

| Host | Register the marketplace |
| --- | --- |
| Codex | `codex plugin marketplace add "$PWD"` |
| Claude Code | `claude plugin marketplace add "$PWD"` |

Run the command for the plugin you want. Antigravity installs directly.

| Host | Develoop | Writing |
| --- | --- | --- |
| Codex | `codex plugin add develoop@develoop` | `codex plugin add writing@develoop` |
| Claude Code | `claude plugin install develoop@develoop --scope user` | `claude plugin install writing@develoop --scope user` |
| Antigravity | `agy plugin install ./plugins/develoop` | `agy plugin install ./plugins/writing` |

For individual skills, run `npx skills add comfuture/agent-skills` and
select the skills and hosts you want.
