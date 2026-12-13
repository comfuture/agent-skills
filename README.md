# Agent Skills

This is [comfuture](https://github.com/comfuture)’s personal collection of
agent skills. Each plugin installs independently.

| Plugin | What it helps with |
| --- | --- |
| [Develoop](plugins/develoop/README.md) | Create GitHub issues, implement changes, review pull requests, and clean up workspaces. |
| [Writing](plugins/writing/README.md) | Plan an outline, draft prose, and review or revise a piece for clarity and consistency. |
| [3D Printing](plugins/3d-printing/README.md) | Model printable parts, test joint clearances, illustrate assembly, and inspect sliced layers. |

## Install

Register the `comfuture` marketplace from GitHub once per host.
If you registered the old `develoop` marketplace, follow the
[migration guide](MIGRATION.md) first.

| Host | Register the marketplace |
| --- | --- |
| Codex | `codex plugin marketplace add comfuture/agent-skills` |
| Claude Code | `claude plugin marketplace add comfuture/agent-skills` |

Run the command for the plugin you want. Antigravity installs directly.

| Plugin | Codex | Claude Code | Antigravity |
| --- | --- | --- | --- |
| Develoop | `codex plugin add develoop@comfuture` | `claude plugin install develoop@comfuture --scope user` | `agy plugin install https://github.com/comfuture/agent-skills/tree/main/plugins/develoop` |
| Writing | `codex plugin add writing@comfuture` | `claude plugin install writing@comfuture --scope user` | `agy plugin install https://github.com/comfuture/agent-skills/tree/main/plugins/writing` |
| 3D Printing | `codex plugin add 3d-printing@comfuture` | `claude plugin install 3d-printing@comfuture --scope user` | `agy plugin install https://github.com/comfuture/agent-skills/tree/main/plugins/3d-printing` |

For individual skills, run `npx skills add comfuture/agent-skills` and
select the skills and hosts you want.
