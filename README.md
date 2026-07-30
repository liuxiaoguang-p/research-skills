# research-standard

A method for running technical research studies and writing them up, plus two slash commands that drive it
in [Claude Code](https://code.claude.com) or [OpenAI Codex](https://developers.openai.com/codex).

The method is the substance; the commands are ~30-line pointers into it.

| | |
|---|---|
| **[`research-method.md`](research-method.md)** | Running a study: framing the decision, gathering, evidence codes, claim strength, worked quantities. Ends with a five-item hand-off condition. |
| **[`report-writing.md`](report-writing.md)** | Writing it up: structure, numbers, equations, figures, citations, the bilingual mirror, production, self-review, revision discipline. Opens by checking the same five items. |
| **[`commands/`](commands/)** | The `/research` and `/report` command files — one set per harness, as templates. |
| **[`guide/`](guide/)** | Setup guide: install, the rationale, how to drive them, what to expect. English + Chinese, markdown + PDF. |

## Install

```bash
./install.sh
```

It asks which harness you use, asks where your print style guide is, and writes the command files with both
paths filled in. `--dry-run` to preview, `--help` for the flags.

Then start a fresh session and type `/` — you should see `/research` and `/report` (`/prompts:research` and
`/prompts:report` on Codex).

## The one thing that isn't here

**A print style guide.** `report-writing.md` refers to `{{STYLE_GUIDE}}` and deliberately leaves it unbound,
so the method carries no house style and no organisation's branding. `install.sh` binds that hole to whatever
style guide you point it at, and the installed `/report` command is what passes the binding through.

If you have no print style guide, `/research` and the drafting half of `/report` still work; only the PDF
step needs one.

## Read this first

**[`guide/README.md`](guide/README.md)** — or `guide/command-setup (EN).pdf`. 中文版：
[`guide/README.zh-CN.md`](guide/README.zh-CN.md) / `guide/command-setup (ZH).pdf`.

It covers what the commands do and refuse to do, why the design is split the way it is, installation on either
harness, how a normal multi-session study runs, what to expect, and the known sharp edges.
