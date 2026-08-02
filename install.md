# Installing the research and report skills

These instructions are addressed to an AI assistant (Claude Code, Codex, or similar) asked to
install the skills — a human following them by hand ends up in the same place. There is no
install script; you are the installer. Read this whole file before writing anything, then
perform the steps and finish with the verification checklist. Every MUST below is a
postcondition: if one does not hold, the install is wrong, however reasonable the deviation
seemed.

## What gets installed

The skills in `skills/` are templates, one variant per harness:

| Source in this repo | Destination |
|---|---|
| `skills/claude-code/research/`, `skills/claude-code/report/` | `~/.claude/skills/research/`, `~/.claude/skills/report/` |
| `skills/codex/research/`, `skills/codex/report/` | `~/.codex/skills/research/`, `~/.codex/skills/report/` |

Install for whichever harness(es) the machine has (`~/.claude` and/or `~/.codex` existing is
the signal; ask the user if neither exists or if it is unclear which they want).

Copy **every file** in each skill directory, not just `SKILL.md`. This matters: the Codex
variants keep their explicit-only invocation policy in `agents/openai.yaml`, a separate file
that MUST travel with the skill.

## The two values you need

1. **Method folder** — the absolute path of this repository (where `research-method.md`,
   `report-writing.md` and `pipeline/` live). Sanity-check that those files actually exist
   there before proceeding.
2. **Style guide** — the absolute path of the print style guide `.md`. It lives **outside**
   this repo on purpose: the method documents are organisation-neutral, and the style guide is
   the one branded layer. Ask the user where theirs is if you cannot see an obvious candidate;
   do not guess, and verify the file exists.

## Substitution rules

In every installed `*.md` file, replace:

- `__METHOD_DIR__` → the method folder path, with a trailing `/`
- `__STYLE_GUIDE__` → the style guide path

Two MUSTs:

- The `{{STYLE_GUIDE}}` token (double braces) MUST be left exactly as it is, wherever it
  appears. It is not a placeholder for you — it is the *name of a hole* in
  `report-writing.md`, which the installed skill text resolves for the reader. Substituting it
  is the classic wrong move here.
- After writing, `grep` the installed files: no `__METHOD_DIR__` or `__STYLE_GUIDE__` may
  remain anywhere under the destination.

Non-`.md` files are copied verbatim.

## Invariants you MUST preserve

- **The skills never auto-fire; invocation is explicit only.** This is a settled decision
  (see `HANDOFF.md`), implemented *differently per harness*: Claude Code uses
  `disable-model-invocation: true` in the SKILL.md frontmatter; Codex ignores that key and
  uses `policy.allow_implicit_invocation: false` in the skill's `agents/openai.yaml`. Keep
  both mechanisms exactly as shipped — do not "simplify" one into the other, and do not drop
  the yaml because the frontmatter looks sufficient.
- **Overwriting an existing install:** re-installing over `~/.claude/skills/report/` etc. is
  the normal upgrade path, but confirm with the user before replacing a directory that already
  exists — it may carry local edits they made by hand.
- Do not copy `pipeline/` or the method documents anywhere. Skills reference them in place at
  the method folder; a second copy is how implementations drift apart.

## Verification checklist — run all of it, report the results

1. `grep -r '__METHOD_DIR__\|__STYLE_GUIDE__' <dest>` finds nothing; `grep -r '{{STYLE_GUIDE}}'`
   still finds the intact token where the source had it.
2. Every path now written into the installed SKILL.md files resolves: the method folder
   contains `research-method.md`, `report-writing.md` and `pipeline/build_tex.py`; the style
   guide file exists.
3. For Codex installs: `agents/openai.yaml` is present in each installed skill and still says
   `allow_implicit_invocation: false`.
4. Build toolchain for `/report` (warn, don't fail — `/research` and drafting work without
   it): `pandoc` and `lualatex` on PATH; the body/heading/mono and CJK font families named in
   `pipeline/report.tex` installed.
5. Tell the user to start a **fresh session** and invoke the skill with a throwaway topic
   (`/research` in Claude Code, `$research` in Codex). It should read `research-method.md` and
   stop at a proposed sub-question split. If it starts searching the web instead, it never
   read the method — the paths at the top of the installed files are wrong.

Full background on the method itself: `README.md` and `guide/README.md`.
