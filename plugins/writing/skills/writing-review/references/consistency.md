# Reviewing consistency candidates

Run the script from this skill's directory with Python 3.9 or later.
It uses the standard library and writes JSON to standard output. No source
file, review log, or cache is created. Treat output as private draft material.

## Select the text

Pass only the files of one document, in reading order. Use plain text or
Markdown. Footnotes and link definitions can resolve across those files.
Check separate editions or unrelated documents in separate runs.

```bash
python3 scripts/check_consistency.py --term '고객=사용자' --term 'sign in=log in' intro.md guide.md
python3 scripts/check_consistency.py - < notice.txt
```

Use `-` for standard input, including pasted text sent through a tool's
literal stdin facility. Keep prose out of shell commands. Do not save
pasted text to disk just to run the check. If that input path is unavailable,
check it manually. For invalid input the command exits unsuccessfully.

## Read the locations

Each candidate gives one or more locations. Lines and character columns
start at 1. Open the indicated passages with surrounding context. The
scanner masks common Markdown code fences and inline code. Complex markup,
soft line breaks and embedded data can affect matches.

| Kind | What triggered it | What to verify |
| --- | --- | --- |
| `terminology` | Variants such as 개인 정보/개인정보, OpenAI/openai, e-mail/email, or terms grouped with `--term` | Do they name the same thing? Preserve official names and distinctions between roles. Include spacing variants explicitly when needed. |
| `quantity` | Different numbers, dates, times or units near a matching label | Compare populations, baselines, periods and equivalent units. Similar labels can refer to different measures. |
| `duplicate` | A repeated or similar sentence or paragraph of at least ten letters or digits | Check the later occurrence for a new condition, useful reminder or change in emphasis. |
| `register` | A change between recognized Korean endings | Check quotations, section purpose and shifts in speaker. Review other languages and wider voice changes manually. |
| `reference` | An unresolved `[^note]`, `[label][id]` or numeric `[1]` marker | Look for a definition such as `[1]: source` or the document's own bibliography convention. Confirm that the actual source supports the claim. |

Matches are illustrative anchors. For a recurring pattern, check its extent
in the text. Similarity uses character trigrams and a bounded search for
near matches. Paraphrases can escape it. A label match cannot prove a
contradiction. A resolved reference cannot establish that evidence is
adequate. The checker never opens links.

The default output shows up to 50 candidates per kind. If `omitted` has
entries, increase `--limit` to inspect the remaining candidates, or report
the limit on what was checked.

## Account for the reader's path

Compare the requested scope with the supplied files. The checker cannot
discover omitted files. Each `coverage` entry describes an inclusive range
of lines. All start unread. Read every range in order, including ranges
without matches, and check transitions across boundaries.

After reading a range, rerun with its ID. Repeat `--reviewed` for every
range already read. Replace the example IDs with IDs from the first run.

```bash
python3 scripts/check_consistency.py --reviewed ID1 --reviewed ID2 intro.md guide.md
```

Only the supplied IDs are marked `reviewed` for that run. Check every
remaining `false` entry before claiming full coverage. IDs depend on the
input path, start line and text. After a revision, get fresh coverage and
reread changed ranges and their dependencies. Unknown or stale IDs fail.
