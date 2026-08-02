# research-standard

A method for running technical research studies and writing them up, plus two agent skills that drive it in
[Claude Code](https://code.claude.com) or [OpenAI Codex](https://developers.openai.com/codex).

The method is the substance; the skills are ~30-line pointers into it.

| | |
|---|---|
| **[`research-method.md`](research-method.md)** | Running a study: framing the decision, gathering, evidence codes, claim strength, worked quantities. Ends with a five-item hand-off condition. |
| **[`report-writing.md`](report-writing.md)** | Writing it up: structure, numbers, equations, figures, citations, the bilingual mirror, production, self-review, revision discipline. Opens by checking the same five items. |
| **[`skills/`](skills/)** | The `research` and `report` skills — one set per harness, as templates. Manual-invocation-only by default. |
| **[`guide/`](guide/)** | Setup guide: install, the rationale, how to drive them, what to expect. English + Chinese, markdown + PDF. |

## Install

There is no install script — your AI assistant is the installer. Point it at this repo and say:

> Install the research and report skills by following `install.md`.

It asks which harness you use and where your print style guide is, writes the skills with both paths
filled in, and runs the verification checklist at the end of `install.md`.

Then start a fresh session: `/research` and `/report` in Claude Code, `$research` and `$report` in Codex
(`/skills` lists them).

Both are installed **manual-invocation-only** — the agent won't start a study off its own reading of a
prompt. See §2 of the guide for how that's enforced on each harness, and how to turn it off.

## The one thing that isn't here

**A print style guide.** `report-writing.md` refers to `{{STYLE_GUIDE}}` and deliberately leaves it unbound,
so the method carries no house style and no organisation's branding. The install (`install.md`) binds that
hole to whatever style guide you point it at, and the installed `report` skill is what passes the binding
through.

If you have no print style guide, `research` and the drafting half of `report` still work; only the PDF step
needs one.

## Read this first

**[`guide/README.md`](guide/README.md)** — or `guide/setup-guide (EN).pdf`. 中文版：
[`guide/README.zh-CN.md`](guide/README.zh-CN.md) / `guide/setup-guide (ZH).pdf`.

It covers what the skills do and refuse to do, why the design is split the way it is, installation on either
harness, how a normal multi-session study runs, what to expect, and the known sharp edges.
