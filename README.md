# research-skills

A method for running technical research studies and writing them up, plus three agent skills that drive it
in [Claude Code](https://code.claude.com) or [OpenAI Codex](https://developers.openai.com/codex).

The method is the substance; the skills are ~40-line pointers into it.

| | |
|---|---|
| **[`research-method.md`](research-method.md)** | Running a study: framing the decision, gathering, evidence codes, claim strength, worked quantities. Ends with a five-item hand-off condition. |
| **[`report-writing.md`](report-writing.md)** | Writing it up: structure, numbers, equations, figures, citations, the bilingual mirror, production, self-review, revision discipline. Opens by checking the same five items. |
| **[`disclosure-writing.md`](disclosure-writing.md)** | Filing an invention a study surfaced: the patent disclosure (技术交底书) form section by section, the English source and Chinese mirror, production as `.docx`, self-review. |
| **[`example-style-guide.md`](example-style-guide.md)** | The unbranded print style the shipped pipeline implements — palette, type scale, page geometry, authoring conventions. The default `{{STYLE_GUIDE}}` binding; swap in your own to rebrand. |
| **[`skills/`](skills/)** | The `research`, `report` and `disclosure` skills — one set per harness, as templates. Manual-invocation-only by default. |
| **[`pipeline/`](pipeline/)** | The shared report build: pandoc → lualatex, symbolic cross-references, live citations, fail-loud checks. Run in place, never copied into a report. |
| **[`smoke/`](smoke/)** | Minimal examples the install's toolchain test builds and inspects. |
| **[`guide/`](guide/)** | Setup guide: install, the rationale, how to drive them, what to expect. English + Chinese. |

## Install

There is no install script — your AI assistant is the installer. Point it at this repo and say:

> Install the research, report and disclosure skills by following `install.md`.

It asks which harness you use, whether the install should be **standalone** (self-contained skill
folders that carry their own copy of the method — the clone is only needed during the install) or
**linked** (skills follow this repo's working copy — for people maintaining the method), and whether
you have a house print style guide (the shipped example is the default). It then writes the skills
accordingly and runs the verification checklist
at the end of `install.md` — including a smoke test that proves each skill's toolchain by building
the minimal examples in `smoke/` and inspecting the artefacts, rather than trusting that the right
binaries are on PATH.

Then start a fresh session: `/research`, `/report` and `/disclosure` in Claude Code, `$research`,
`$report` and `$disclosure` in Codex (`/skills` lists them).

All three are installed **manual-invocation-only** — the agent won't start a study off its own reading of a
prompt. See §2 of the guide for how that's enforced on each harness, and how to turn it off.

## The style guide

`report-writing.md` refers to `{{STYLE_GUIDE}}` and deliberately leaves it unbound, so the method never
names a style. **An unbranded example ships** — `example-style-guide.md`, documenting the style
`pipeline/report.tex` implements — and the install binds the hole to it by default, so PDFs work out of
the box with no style guide of your own. To carry your organisation's branding instead, keep a house
style guide outside the repo and name it at install; the installed `report` skill is what passes the
binding through.

## Read this first

**[`guide/README.md`](guide/README.md)** — 中文版：[`guide/README.zh-CN.md`](guide/README.zh-CN.md).

It covers what the skills do and refuse to do, why the design is split the way it is, installation on either
harness, how a normal multi-session study runs, what to expect, and the known sharp edges.
