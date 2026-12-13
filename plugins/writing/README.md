# Writing

Use **Writing Strategy** to choose a structure. It checks what readers already
know and whether each section gives them the evidence they need. It recommends
a strategy from the Korean and English reference library, builds an outline,
and offers alternative approaches.

Use **Writing Editor** to draft a new piece from notes, a brief, or an
outline. It follows the author's voice and keeps facts, interpretations,
and untested expectations distinct.

Use **Writing Review** to assess an existing outline or draft. It follows
the reader through the piece, points to missing or misplaced evidence, and
checks for logical leaps, contradictions, repetition, and shifts in style.
A review leaves the original alone. Ask for a revision to get edited prose,
or request both to see the findings first. Use finding IDs to select fixes
or check a revision.

Writing Editor and Writing Review apply the same guidance on AI filler
and translationese. Both preserve intentional repetition and the author's
register.

## Try it

> I interviewed three shop owners about their first year in business.
> Suggest an outline for a feature that compares the decisions they made.

> 아래 회의 메모로 조합원에게 보낼 안내문을 써 줘. 신청 기한과 예외 조건은 그대로 넣어 줘.

> 제안서를 읽고 결론을 뒷받침할 근거가 빠졌거나 너무 늦게 나오는 곳을 짚어 줘. 원문은 그대로 둬.

> 이 보고서에서 AI 티와 번역투를 걷어 내고, 조사한 사실과 추정한 내용을 구분해 줘.

## Upgrading from Develoop

Starting with Develoop 0.1.5, install Writing separately to keep using
`writing-strategy`. If your current Develoop version still includes the
skill, update Develoop first to avoid duplicate entries. The standalone
skill name is unchanged. Update any pinned paths to
`plugins/writing/skills/writing-strategy`.

## Install

If you registered the old `develoop` marketplace, follow the
[migration guide](https://github.com/comfuture/agent-skills/blob/main/MIGRATION.md)
before installing from GitHub.

### Codex

Register the `comfuture` marketplace from GitHub once and install Writing.

```bash
codex plugin marketplace add comfuture/agent-skills
codex plugin add writing@comfuture
```

Start a new task and use `$writing-strategy`, `$writing-editor`, or `$writing-review`.

### Claude Code

```bash
claude plugin marketplace add comfuture/agent-skills
claude plugin install writing@comfuture --scope user
```

If the marketplace is already registered, refresh it with
`claude plugin marketplace update comfuture`. Reload plugins and use
`/writing:writing-strategy`, `/writing:writing-editor`, or `/writing:writing-review`.

### Antigravity

```bash
agy plugin install https://github.com/comfuture/agent-skills/tree/main/plugins/writing
```

Use `/writing-strategy`, `/writing-editor`, or `/writing-review`.
From a checkout, install just this directory with
`agy plugin install ./plugins/writing`.

### Standalone

```bash
npx skills add comfuture/agent-skills --skill writing-strategy
npx skills add comfuture/agent-skills --skill writing-editor
npx skills add comfuture/agent-skills --skill writing-review
```

To install one skill globally for a specific host, choose one of these
examples. The local installer preserves the existing Codex `AGENTS.md`
when run with `--no-agents`.

```bash
npx skills add comfuture/agent-skills --skill writing-strategy -g -a codex -y
gh skill install comfuture/agent-skills writing-editor --agent claude-code --scope user
scripts/install.sh --no-agents writing-review
```

## Consistency checks

Writing Review includes a read-only Python 3.9+ helper. It flags possible
terminology changes, inconsistent values, similar passages, Korean register
changes, and unresolved Markdown references. It also lists ranges to review.
The reviewer checks each candidate against the text and the author's intent.

From the repository root, pass the files of one document in reading order.

```bash
python3 plugins/writing/skills/writing-review/scripts/check_consistency.py draft.md appendix.md
```

See the [checker guide](skills/writing-review/references/consistency.md)
for scope, examples, and limits. Manual review works without Python.

## Privacy

The checker runs locally with the Python standard library. It reads only
the supplied text, prints JSON, and makes no network requests or file edits.
Its output can include file paths, terms, labels, and values from the draft.
The agent host processes your prompts and shared materials under its own
privacy settings and policies.

## Terms and licenses

The [plugin metadata and Python script](LICENSE) are under MIT. The
[Writing Strategy](skills/writing-strategy/LICENSE.md),
[Writing Editor](skills/writing-editor/LICENSE.md), and
[Writing Review](skills/writing-review/LICENSE.md) content is licensed under
CC BY-NC-SA 4.0. Review those terms before reusing it.

## Support

Report installation problems in [GitHub Issues](https://github.com/comfuture/agent-skills/issues).
Include the host and plugin version. Omit private drafts and personal information.
