# Switching to the comfuture marketplace

This guide applies to Codex and Claude Code installations from the
`comfuture/agent-skills` repository under the old marketplace ID `develoop`.
It covers both local checkouts and GitHub sources. The repository name,
plugin names, and skill names stay the same.

**OpenAI directory users can skip this migration.** The published plugin
still uses `develoop@openai-curated-remote`. Antigravity and standalone
skills also use separate installation paths.

Before starting, check which plugins you installed and record their scopes.
If you use a local checkout, do this before pulling the changed catalog.
A marketplace refresh alone does not migrate installed plugin IDs.

Use the section for your host. Run only the uninstall and install lines
for the plugins you use. If you already have `comfuture` registered,
skip its registration command.

## Codex

Check `codex plugin marketplace list` and `codex plugin list`. A Git
marketplace upgrade can fail with a name mismatch. A changed local
catalog can also hide old entries from the plugin list. Remove the old
IDs you installed, then replace the old registration.

```bash
codex plugin remove develoop@develoop
codex plugin remove writing@develoop
codex plugin marketplace remove develoop

codex plugin marketplace add comfuture/agent-skills
codex plugin add develoop@comfuture
codex plugin add writing@comfuture
codex plugin list --marketplace comfuture
```

Start a new task after installation.

## Claude Code

Check `claude plugin marketplace list` and `claude plugin list`.
The example uses user scope. Match the scope of each installation and
coordinate changes to shared project settings first. The marketplace
removal below clears the old registration across scopes. Removing only
one declaration can leave the old marketplace cached under its former ID.

```bash
claude plugin uninstall develoop@develoop --scope user --keep-data
claude plugin uninstall writing@develoop --scope user --keep-data
claude plugin marketplace remove develoop

claude plugin marketplace add comfuture/agent-skills
claude plugin install develoop@comfuture --scope user
claude plugin install writing@comfuture --scope user
claude plugin list
```

Reload plugins or start a new session. Check that each selected plugin
appears once under `@comfuture`. Update any explicit plugin IDs in project
settings or provisioning scripts. Skill commands such as
`/develoop:gh-create-issue` and `/writing:writing-review` stay the same.
