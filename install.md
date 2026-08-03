# Installing the research, report and disclosure skills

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
| `skills/claude-code/research/`, `skills/claude-code/report/`, `skills/claude-code/disclosure/` | `~/.claude/skills/research/`, `~/.claude/skills/report/`, `~/.claude/skills/disclosure/` |
| `skills/codex/research/`, `skills/codex/report/`, `skills/codex/disclosure/` | `~/.codex/skills/research/`, `~/.codex/skills/report/`, `~/.codex/skills/disclosure/` |

Install for whichever harness(es) the machine has (`~/.claude` and/or `~/.codex` existing is
the signal; ask the user if neither exists or if it is unclear which they want).

Copy **every file** in each skill directory, not just `SKILL.md`. This matters: the Codex
variants keep their explicit-only invocation policy in `agents/openai.yaml`, a separate file
that MUST travel with the skill.

## Choose the install mode

Ask the user which of two modes they want — **standalone is the default**; linked is for
people who maintain or edit the method itself:

- **Standalone** — each installed skill folder carries its own copy of the method documents
  (and `report` carries `pipeline/`), so nothing outside the skills directory is needed at
  run time. This is the Agent Skills convention — a skill is a self-contained directory —
  and it means the clone of this repo is needed only during the install and can be deleted
  once verification passes. The copies are **install artifacts: never edit them in place.**
  Edits happen in this repository; an upgrade is a re-run of this install from a fresh clone.
- **Linked** — the skills point at this repository's working copy, so method edits and
  `git pull` take effect immediately, with no re-install. The repo must then stay at a
  stable path for as long as the skills are installed.

In standalone mode, copy into **each** installed skill folder, alongside its template files:
`research-method.md`, `report-writing.md` and `disclosure-writing.md` — all three into all
three skills, because they cross-reference each other and are small — plus `pipeline/`
(excluding any `__pycache__/`) and `example-style-guide.md` into the `report` skill only (the
example travels even when the user binds their own guide; a user-named house guide stays at
its external path). Never copy `smoke/` or `guide/`; they serve the install, not the skills.

## The two values you need

1. **Method folder** — what `__METHOD_DIR__` is substituted with, and it depends on the mode.
   *Linked:* the absolute path of this repository (where `research-method.md`,
   `report-writing.md`, `disclosure-writing.md` and `pipeline/` live) — sanity-check that
   those files actually exist there before proceeding. *Standalone:* each installed skill's
   **own** absolute directory (e.g. `/home/<user>/.claude/skills/report/`) — the copies made
   above are what the path resolves to, so each skill names itself.
2. **Style guide** — the absolute path of the print style guide `.md`. **Default:
   `example-style-guide.md` in the method folder** (standalone: the copy in the `report`
   skill's own folder, made above) — the unbranded style the shipped pipeline implements, so
   a user with no house guide gets working PDFs with no further questions. Ask
   whether the user has a branded house guide of their own; if so use its absolute path
   instead (it lives outside this repo — the branded layer always does) and verify the file
   exists. Only the `report` skill uses it — `research` and `disclosure` need the method
   folder alone.

## What each skill requires of the machine

The requirements are declared here, per skill and machine-neutrally; *how* each is satisfied is
per-machine — which engine, which fonts, which converters this environment actually has — and
that is what you investigate at install time. The proof is never presence on PATH: it is the
smoke test in the verification checklist below, which builds a real artefact and inspects it.

| Skill | Requires | Proven by |
|---|---|---|
| `research` | nothing beyond the harness | — |
| `report` | `pandoc`; `lualatex` (or an equivalent Unicode engine); the body/heading/mono and CJK font families named in `pipeline/report.tex`; `pymupdf` or equivalent to inspect output | building `smoke/report (EN).md` and `(ZH).md` |
| `disclosure` | `pandoc` | building `smoke/disclosure (EN).md` and `(ZH).md` |

A missing tool is a **gap to report, not to fix silently**: name what is missing and the install
command for this machine's package manager, and let the user run it — toolchain installs are
system-level changes and theirs to make. A skill whose toolchain fails still installs (warn,
don't fail): a machine without LaTeX keeps `research`, `disclosure` and the drafting half of
`report`; only the blocked build step is lost.

## Substitution rules

In every installed `*.md` file, replace:

- `__METHOD_DIR__` → the method folder path per the chosen mode, with a trailing `/`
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
  (see §2 of `guide/README.md`), implemented *differently per harness*: Claude Code uses
  `disable-model-invocation: true` in the SKILL.md frontmatter; Codex ignores that key and
  uses `policy.allow_implicit_invocation: false` in the skill's `agents/openai.yaml`. Keep
  both mechanisms exactly as shipped — do not "simplify" one into the other, and do not drop
  the yaml because the frontmatter looks sufficient.
- **Overwriting an existing install:** re-installing over `~/.claude/skills/report/` etc. is
  the normal upgrade path, but confirm with the user before replacing a directory that already
  exists — it may carry local edits they made by hand.
- **Copies of the method exist only where the mode says so.** Linked: do not copy `pipeline/`
  or the method documents anywhere — skills reference them in place at the repo. Standalone:
  they are copied **only** into the installed skill folders, as read-only artifacts. In
  neither mode is the pipeline ever copied into a report folder — reports run it from the
  method folder their skill names, which in a standalone install is the `report` skill's own
  `pipeline/`. A second *editable* copy is how implementations drift apart.

## Verification checklist — run all of it, report the results

1. `grep -r '__METHOD_DIR__\|__STYLE_GUIDE__' <dest>` finds nothing; `grep -r '{{STYLE_GUIDE}}'`
   still finds the intact token where the source had it.
2. Every path now written into the installed SKILL.md files resolves: the method folder each
   SKILL.md names contains the three method documents, and the one the `report` skill names
   contains `pipeline/build_tex.py`; the style guide file exists. Standalone additionally:
   no installed file points back into the clone — the skills must survive the clone being
   deleted.
3. For Codex installs: `agents/openai.yaml` is present in each installed skill and still says
   `allow_implicit_invocation: false`.
4. **Smoke-test each toolchain by building the shipped minimal examples** (warn per skill,
   don't fail the install). Copy `smoke/` from this repository's clone (in standalone mode
   the installed method folders deliberately don't carry it) to a temporary directory —
   never build inside the repo — and there:
   - **report:** `python3 <method folder>/pipeline/build_tex.py "report (EN).md" en`, and the
     same for `(ZH).md` with `zh` — where `<method folder>` is the one the installed skill
     names, so a standalone install is tested through its own `pipeline/` copy, the artefact
     that will actually run. The build already fails loudly on unresolved references,
     undefined citations and missing glyphs; what it cannot see, inspect in the produced PDFs —
     the pages render, the figure landed (an embedded vector-PDF figure shows as a form
     XObject, e.g. pymupdf `page.get_xobjects()`; a raster one via `page.get_images()`), and
     the ZH PDF's extracted text still contains its Chinese.
   - **disclosure:** `pandoc "disclosure (EN).md" -o "disclosure (EN).docx"`, and the same for
     `(ZH)`. Inspect each `.docx`: a `word/media/` entry carrying the embedded figure, the form
     headings present, CJK intact in the ZH file.
   - **research:** nothing to test.
   Report the outcome per skill, then delete the temporary directory. For any failure, name
   the missing piece and the suggested install command (per this machine's package manager)
   rather than installing it yourself.
5. Tell the user to start a **fresh session** and invoke the skill with a throwaway topic
   (`/research` in Claude Code, `$research` in Codex). It should read `research-method.md` and
   stop at a proposed sub-question split. If it starts searching the web instead, it never
   read the method — the paths at the top of the installed files are wrong.

Full background on the method itself: `README.md` and `guide/README.md`.
