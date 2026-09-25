# The `research`, `report` and `disclosure` skills — setup, rationale, and use

*How to install the three research skills on a machine that doesn't have them, why they're built the way they
are, how to drive them, and what a normal session actually looks like.*

*Written for someone joining this workflow from outside. It assumes **either** Claude Code **or** OpenAI
Codex — both are covered, with a ready-made skill for each tool.*

---

## 1. What you're installing

Three skills. None contains the method — each is a ~40-line pointer that loads a long spec document and
then walks you through it in order. You invoke them by name: `/research`, `/report` and `/disclosure` in
Claude Code, `$research`, `$report` and `$disclosure` in Codex.

| Skill | Fires when | Does | Refuses to |
|---|---|---|---|
| `research` | You're starting or continuing a study | Frames the purpose and viewpoint, sets up the study folder, gathers, labels every finding with an evidence code, computes relevant quantities | Draft the report |
| `report` | A study folder already holds labelled evidence | Checks the entry condition, drafts, builds the Chinese mirror, produces and inspects the PDF, runs the self-review checklist | Invent an evidence base that isn't there |
| `disclosure` | A study has surfaced an invention worth filing | Checks the solution is concretely worked out, collects the inventors and contact from you, drafts the technical disclosure (技术交底书) in English, mirrors it into Chinese, builds the `.docx` pair for the patent agent | Invent inventors or contact details, or judge patentability |

The method they load lives in four documents, deliberately split across two locations:

- **`research-method.md`** — framing, gathering, the evidence-code system, claim strength, worked quantities.
- **`report-writing.md`** — structure, numbers, equations, figures, citations, the bilingual mirror,
  production, self-review, revision discipline.
- **`disclosure-writing.md`** — the patent disclosure: the 技术交底书 form section by section, writing for
  the agent, sufficiency of disclosure, trade-secret carve-outs, the bilingual pair, `.docx` production.
- **a print style guide** — the visual form: palette, type scale, page geometry, authoring conventions.
  **An unbranded example ships in the repo** (`example-style-guide.md`, documenting what
  `pipeline/report.tex` implements) and is the default; an individual report can select a branded guide
  (§3.1).

![Figure 1 — Three layers, and what is portable.](figures/architecture.svg){width=100%}

Everything the repository ships is deliberately **organisation-neutral** — general technical-research
practice, not house habit, down to the example style with its open fonts and generic palette — so it
survives being read or reused by someone outside the company. Branding enters through a separate style
guide selected for an individual report.

---

## 2. Why it's built this way

Six decisions worth understanding before you change anything, because each one is load-bearing.

**The skill is a pointer, not the method.** ~40 lines in the skill, ~850 in the method documents. The
method is a git repository; the skills are machine-local config. Keeping the method out of the skill
means you edit the method in one place, in a normal document you can read and diff, with real history behind
it, and every machine picks the change up on the next `git pull` — without anyone touching harness config. It
also means the method is portable across tools: the same documents drive Claude Code and Codex
identically, because they're just prose.

One nuance since the install grew a **standalone mode** (§3.3): there, each installed skill folder
carries its own copy of the method documents, so the machine needs nothing else at run time — the
live `git pull` update belongs to a **linked** install. In both modes the repository stays the only
place edits happen; installed copies are artifacts, upgraded by re-installing, never edited in
place.

**Split by when the rule fires, not by topic.** The method documents could have been one. They're split
because gathering rules, writing-up rules and filing rules fire at different moments, and a single document
means carrying the whole thing in context to do any one part. You load the part you're in.

**One gate, written twice.** `research-method.md` ends with a five-item hand-off condition;
`report-writing.md` opens by checking the same five items from the other side. That redundancy is the point —
whichever skill you invoke, the gate gets checked, and neither skill has to trust that the other one ran.

**The study folder is the interface — and it's re-entrant.** The skills don't hand state to each other
through the conversation. They hand it through files: `study/notes-<sub-question>.md`, `study/sources/`,
`study/assets/`. So a
study survives a closed terminal, a different machine, a different agent, or a six-month gap. And going
*backwards* — drafting exposes a hole, so you re-enter `/research` — is normal, not a restart. It is not a
state machine.

**Deliberate invocation only, and enforced.** No skill auto-fires. There's no trigger block in any
`CLAUDE.md` or `AGENTS.md` telling the agent to notice research-shaped requests and start a study. This was
decided explicitly: a study commits real effort and creates a folder in a synced tree, and a disclosure
names inventors on what becomes a legal filing — so each starts when a person says so.

Skills can normally be activated by the model when it judges them relevant, so this is *turned off* rather
than merely left alone — and the switch differs by harness, which is one reason the two skill sets aren't
interchangeable:

| Harness | Where the opt-out lives |
|---|---|
| Claude Code | `disable-model-invocation: true` in `SKILL.md` frontmatter, which also keeps the description out of the model's context entirely |
| Codex | `policy.allow_implicit_invocation: false` in the skill's `agents/openai.yaml` — Codex does not read the Claude frontmatter key |

Either way, explicit invocation still works. If you'd rather the agent could start a study on its own, remove
the relevant line.

**Labels applied while gathering, never retrofitted.** The evidence-code system (`research-method.md` §7 —
`[P] [R] [C] [U] [N]` for facts, `[M] [D] [S] [I]` for numbers) is the substance of the whole standard. The
codes must be written into the notes at the moment a source is read, because provenance that wasn't recorded
then cannot be reconstructed later. A report that tags claims after the fact is guessing. This is why
`/research` is a separate pass that ends before drafting starts.

---

## 3. Install

### 3.1 Get the method and the style guide onto the machine

The skills are useless without them, and they sit in two places on purpose.

**The method — this repository.** Clone it anywhere; this guide's examples use `~/Coding/research-skills/`:

```
research-skills/
├── README.md               ← the landing page
├── research-method.md
├── report-writing.md
├── disclosure-writing.md
├── example-style-guide.md  ← the default print style; swap in your own to rebrand
├── install.md          ← install instructions your assistant follows in §3.3
├── pipeline/           ← the shared report build (pandoc → lualatex), run in place
├── smoke/              ← minimal examples the install's toolchain test builds (§3.2)
├── skills/             ← the skill templates it fills in
└── guide/              ← this document and its figures
```

**The print style guide.** The repo ships `example-style-guide.md` — the unbranded style the pipeline
implements — and the install binds to it by default, so nothing more is needed. If your organisation has
a branded house guide, keep it wherever your branded material lives, **outside** this repository, and
select it for the report that needs it.

`/research` and `/disclosure` need only the method — a disclosure's `.docx` deliverable carries no house
styling. `/report` needs the method plus the style guide, which by default is the shipped example.
Nothing in the method depends on any location, so if your copies live elsewhere, use your own paths. In
a **standalone** install (§3.3) the clone is needed only while installing — the skills take their own
copies and the clone can go afterwards; in a **linked** install it must stay.

### 3.2 The toolchain — declared per skill, proven by building

The method installs nothing and assumes its tools are present (`report-writing.md` §7). What each skill
*requires* is declared machine-neutrally in `install.md`; *how* a requirement is satisfied — which engine,
which fonts, which converters — differs per machine, and that is what the installing assistant
investigates. The proof is never presence on PATH: the install ends with a **smoke test** that copies
`smoke/` to a temporary directory, builds the minimal examples there with the real pipeline, and inspects
the artefacts. A presence check passes on machines where the pipeline still fails — a font that exists but
lacks the glyphs a report uses, a converter that silently drops CJK — and the smoke test catches exactly
those.

| Skill | Requires | Proven by |
|---|---|---|
| `research` | nothing beyond the harness | — |
| `report` | `pandoc`; `lualatex`; the fonts named in `pipeline/report.tex`; `pymupdf` to inspect output | building `smoke/report (EN).md` + `(ZH).md` to PDF |
| `disclosure` | `pandoc` | building `smoke/disclosure (EN).md` + `(ZH).md` to `.docx` |

A failed toolchain **warns per skill rather than failing the install**: a machine without LaTeX still gets
`research`, `disclosure` and the drafting half of `report`. The installer reports what's missing with the
install command for your package manager; it does not install system tools itself — those are your changes
to make.

For closing gaps by hand, the tools behind the `report` row:

| Need | Tool | Quick check |
|---|---|---|
| Markdown → LaTeX | `pandoc` | `pandoc --version` |
| LaTeX → PDF | `lualatex` (TeX Live; or `xelatex`) | `lualatex --version` |
| CJK in LaTeX, if you produce Chinese | `luatexja-fontspec` (lualatex) or `xeCJK` (xelatex) | `kpsewhich luatexja-fontspec.sty` |
| PDF inspection (pages, fonts, glyphs) | `pymupdf` | `pymupdf --help` |
| Body / heading / mono fonts | IBM Plex Sans, Serif, Mono | `fc-list "IBM Plex Serif"` |
| CJK font, if you produce Chinese | Noto Sans CJK SC (see §6) | `fc-list "Noto Sans CJK SC"` |

For the gathering side of `research`, a Markdown converter for Office documents (e.g. `markitdown`)
helps but is optional — `report-writing.md` §7 names the need generically.

Known-good versions: `pandoc 3.1.3`, TeX Live `lualatex`, fonts under `~/.local/share/fonts/`
(run `fc-cache -f` after adding any).

**The LaTeX engine must run more than once.** One pass leaves cross-references and the table of contents
unresolved, emits `??` into the PDF, and still exits successfully. The shared build
(`pipeline/build_tex.py`) handles this itself — re-running until the references settle, then failing
loudly on anything unresolved — so this bites only if you compile by hand.

There is no HTML route. Reports build Markdown → pandoc → LaTeX → PDF, full stop — the CSS/weasyprint
path that predated the LaTeX pipeline was retired because it costs real cross-references and selectable
equations (the rationale is in `report-writing.md` §7).

### 3.3 Install the skills

There is no install script — the assistant you are installing the skills *for* is also the installer.
From the repository root, tell it:

> Install the research, report and disclosure skills by following `install.md`.

It asks which harness you use and which install mode you want (below), writes the skill directories
with the shipped unbranded style guide as the default, and finishes by running `install.md`'s
verification checklist —
which includes §3.2's build-and-inspect smoke test and the fresh-session check in §3.5. `install.md` is written as explicit
postconditions, so any capable assistant (or a human by hand) produces the same install.

Where things land:

| | Claude Code | Codex |
|---|---|---|
| **Template** | `skills/claude-code/` | `skills/codex/` |
| **Installed to** | `~/.claude/skills/<name>/` | `~/.codex/skills/<name>/` |
| **Invoked as** | `/research`, `/report`, `/disclosure` | `$research`, `$report`, `$disclosure` — or `/skills` to pick from a list |
| **Name comes from** | The directory name | The directory name, which must match `name:` in the frontmatter |
| **Arguments** | `$ARGUMENTS`, plus `$1`, `$2`, named | No substitution — name the topic in your sentence |
| **Manual-only via** | `disable-model-invocation: true` | `agents/openai.yaml` (§2) |

**Two install modes.** The installer asks which you want:

- **Standalone (the default)** — each skill folder carries its own copy of the method documents,
  and the `report` skill carries `pipeline/` and `example-style-guide.md`. Nothing outside the skills directory is needed at
  run time, so the clone can be deleted once verification passes; upgrading means re-running the
  install from a fresh clone. Never edit the installed copies — edits belong in the repository.
- **Linked (for maintainers)** — the skills point at the repository's working copy, so method
  edits and `git pull` take effect immediately; the repo must stay at a stable path.

**What gets filled in.** The templates carry two placeholders — `research` and `disclosure` use the
first, `report` both:

```markdown
**Method folder:** `__METHOD_DIR__`     ← this repository (linked) or the skill's own folder (standalone)
**Default style guide:** `__STYLE_GUIDE__`      ← the shipped unbranded example
```

**Why the style guide is a parameter at all.** `report-writing.md` never names one. It refers to
`{{STYLE_GUIDE}}` and deliberately leaves it unbound, so the method stays style-agnostic and can serve any
organisation's print form; the installed `report` skill is what binds the hole to a real file — the
shipped `example-style-guide.md` by default. Select another guide for an individual report when
its commission calls for one. That token is **not**
a path — the installer leaves it exactly as it is. Installing by hand means copying the
skill directories and replacing only the `__…__` tokens.

The two skill sets differ in argument handling (§3.4), in how manual-only invocation is expressed (§2), in
cross-references — and the `research` skill's fan-out step is phrased permissively in the Codex variant,
whose sub-agent support varies. Keep them separate; there's no reason to make one file serve both.

This document writes the Claude Code form (`/research`, `/report`, `/disclosure`) throughout — read them
as `$research`, `$report`, `$disclosure` on Codex.

### 3.4 Why skills, and not slash commands

Both harnesses are moving off per-tool command files, in the same direction but not at the same speed:

- **Codex** marks custom prompts (`~/.codex/prompts/*.md`, invoked `/prompts:name`) **formally deprecated**,
  pointing at skills instead.
- **Claude Code** has **merged** custom commands into skills: `~/.claude/commands/research.md` and
  `~/.claude/skills/research/SKILL.md` both give you `/research` and behave the same way. Existing
  `commands/` files keep working — there's no cutoff — but skills are the concept the documentation is
  built around now.

Skills are also the better fit on the merits. They're a *directory*, so a skill can carry supporting files —
which is exactly how Codex's explicit-only policy is expressed (§2), and there's nowhere to put that in a
single command file. And they follow the [Agent Skills](https://agentskills.io) open standard, so the shape
is the same across tools even where the details aren't.

**What you give up is nothing you were using.** The one feature slash commands had here was that they only
ever ran when typed; §2 shows how to get that back explicitly on both harnesses.

**One difference to know about arguments.** Claude Code substitutes `$ARGUMENTS` in a skill, so its
`research` skill still says `Topic: $ARGUMENTS`. Codex does not substitute anything in skills, so its copy
asks for the topic in plain language instead. This is the main reason the two skill sets are kept
separate rather than shared.

### 3.5 Verify

1. Start a fresh session. (Claude Code picks up new skills without a restart, but if you just created
   `~/.claude/skills/` for the first time, restart once so it starts watching the directory.)
2. Confirm all three appear: type `/` in Claude Code and look for `/research`, `/report` and
   `/disclosure`; in Codex run `/skills`, or type `$` to mention one.
3. Invoke it with a throwaway topic. **It should immediately read `research-method.md` and then stop, showing you a
   proposed sub-question split and asking for agreement.** If it starts searching the web instead, the method
   folder path in §3.3 is wrong and it silently failed to read the method — that's the one failure mode worth
   testing for. (A standalone install largely removes it — the method travels inside the skill folder — but
   the check costs nothing.)

---

## 4. How to use them

![Figure 2 — The loop, and the gate in the middle.](figures/lifecycle.svg){width=100%}

All three take a topic as an argument, and ask if you leave it off:

```
/research   Should we qualify a second foundry for the switch process?
/report     studies/second-foundry
/disclosure studies/second-foundry
```

**A normal study runs across several sessions**, not one. The shape:

1. **`/research <question>`.** It states the purpose, reader, viewpoint and sub-question split (plus the
   decision and owner when relevant) — then stops for your agreement. Correct the split here; it
   determines the report's sections, the notes files, and the
   fan-out briefs, and it's expensive to change later.
2. It proposes a study folder location and name, and waits again before creating anything.
3. It gathers — reading what's already on disk first, then searching for what's genuinely missing — writing
   labelled findings into one `study/notes-<sub-question>.md` per sub-question and capturing sources into
   `study/sources/`.
4. It computes the quantity that decides each sub-question, keeping the script in `study/assets/`.
5. It closes by telling you which of the five gate items hold and which don't.
6. **`/report <folder>`.** It re-checks the gate, tells you which branch it's taking, drafts, mirrors into
   Chinese if the deliverable needs it, builds the PDF, inspects it, and reads you the self-review checklist
   item by item.

**When a study surfaces an invention worth filing**, `/disclosure <folder>` turns it into the patent
disclosure pair. It checks the solution is concretely worked out — mechanism and structure, not just the
effect it achieves — asks you for the inventors and technical contact rather than inferring them, asks
about trade-secret carve-outs before finalising the solution section, drafts the English source on the
standard 技术交底书 form, mirrors it into Chinese, and builds the `.docx` pair the patent agent will work
in. The pair stays in the study folder: nothing is circulated or published before filing, because public
disclosure destroys novelty.

**Between research and report**, read the notes files. That's the working record, and it's where a bad
label or a too-broad claim is cheapest to catch.

**To revise later**, run `/report` again on the same folder. It keeps the original filename date, increments
`Rev n` on the cover, and appends new references rather than renumbering them — because renumbering
invalidates every note a reader has taken and breaks the Chinese mirror's citation sequence.

---

## 5. What to expect

**It will stop and ask, twice, early.** At the sub-question split and before creating the study folder. This
is deliberate — it isn't stuck. If you want it to just go, say so at the split.

**It won't draft during `/research`.** If you want prose, that's `/report`. Asking `/research` for a
write-up gets you notes.

**`/report` may refuse.** If the folder has no evidence base, it says so and stops rather than producing a
confident document with invented sourcing. If evidence is *partial*, it drafts anyway and carries the gaps —
each unbacked claim labelled `[U]`, each open question in the closing table. A labelled gap is a finding; a
smoothed-over gap is a defect.

**Output is dense and heavily marked up.** Every hard figure and substantive claim carries a bracketed code
and a numbered citation, and the legend is reproduced near the top of every report. If that reads as clutter,
it's doing its job: the three inflations the system exists to prevent are reading `[C]` as `[P]`, `[D]` as
`[M]`, and `[S]` as `[M]` — each turns something you cannot buy or check into something you can.

**Expect parallel sub-agents during gathering**, and different models for different jobs: search and
retrieval on a fast broad model, analysis of gathered material on the strongest one, drafting on a mid-tier
model once conclusions are fixed (`research-method.md` §5). If your harness can't fan out, the work is serial
and slower — that's the only degradation; nothing gets skipped.

**Expect the PDF step to be checked, not assumed.** It renders, then inspects page count, figure count, fonts
and — for Chinese output — CJK glyph count, and records that baseline in the folder's `HANDOFF.md`. Font
fallback failures render as blank boxes and are otherwise invisible.

**Expect a full dossier, not a memo.** There's deliberately no lightweight tier — 10–40 pages, footnoted,
cited, often bilingual. A quick answer isn't what this is for.

**Field status:** the standard was first exercised end-to-end on 2026-08-01/02, across three real studies
— each re-run through `/research` and `/report` to a Rev 2 bilingual PDF. The method documents survived
unchanged; the defects found were in the branded style layer outside this repository. Still expect to find
places where the method is wrong, and edit the spec documents rather than working around them — that's the
intended failure mode. The `disclosure` skill is newer (2026-08-03) and has not yet produced a real
filing.

---

## 6. Sharp edges

**The CJK face is hard-named.** `pipeline/report.tex` sets Noto Sans CJK SC for Chinese; a machine
without it fails the ZH build loudly at font load. Install it (open-licensed, packaged on every major
distro), or override the family — e.g. to a house face like Microsoft YaHei — in that report's
`study/assets/preamble-local.tex`. Note also that CJK faces lack many technical glyphs
(sub/superscripts, arrows) — the template routes the common ones back to the Latin faces, and the
build's missing-glyph check catches the rest.

**Don't reorganise the synced tree.** This applies to the cloud-synced tree your study folders (and a
branded house guide, if you keep one) live in — not to this repository. Such a tree is versioned by dated
filename (`YYYY.MMDD <Title> (EN).md`), so moving or renaming files as cleanup churns the sync and
destroys the version history. It is not a git repo, and `.git` directories must stay out of it: a sync
client writing concurrently into one can corrupt the index and objects.

**The model-routing table (`research-method.md` §5) is hand-maintained.** Leave it alone; it's deliberately
exempt from staleness sweeps.

**If you adopt this over an existing archive, old dossiers keep their original labels.** Reports that
pre-date the two-family code system may use looser sets. Don't retrofit them; new work uses the current
codes.

---

## Sources for the harness details in §3.3–§3.4

- [Claude Code — skills](https://code.claude.com/docs/en/slash-commands) — `~/.claude/skills/<name>/SKILL.md`,
  the commands-into-skills merge, the frontmatter reference including `disable-model-invocation`, and
  `$ARGUMENTS` substitution.
- [Codex — Build skills](https://learn.chatgpt.com/docs/build-skills) — `SKILL.md` with required
  `name`/`description`, explicit invocation with `$<name>`, and `agents/openai.yaml` carrying
  `policy.allow_implicit_invocation` (default `true`; set `false` for explicit-only).
- [Codex — Custom prompts](https://learn.chatgpt.com/docs/custom-prompts) — the deprecated predecessor:
  `~/.codex/prompts/`, `/prompts:<name>`, and the notice pointing at skills.
- [Agent Skills](https://agentskills.io) — the open standard both harnesses build on.

*Harness details above were checked against these docs and against the local installs (Claude Code, and
`codex-cli 0.130.0`) on 2026-07-30 — both tools move quickly, so re-check if this reads as stale.*
