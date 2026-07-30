# The `/research` and `/report` commands — setup, rationale, and use

*How to install the two research commands on a machine that doesn't have them, why they're built the way
they are, how to drive them, and what a normal session actually looks like.*

*Written for someone joining this workflow from outside. It assumes **either** Claude Code **or** OpenAI
Codex — both are covered, with a ready-made copy of each command for each tool.*

---

## 1. What you're installing

Two slash commands. Neither contains the method — each is a ~30-line pointer that loads a long spec document
and then walks you through it in order:

| Command | Fires when | Does | Refuses to |
|---|---|---|---|
| `/research` | You're starting or continuing a study | Frames the decision, sets up the study folder, gathers, labels every finding with an evidence code, computes the deciding quantities | Draft the report |
| `/report` | A study folder already holds labelled evidence | Checks the entry condition, drafts, builds the Chinese mirror, produces and inspects the PDF, runs the self-review checklist | Invent an evidence base that isn't there |

The method they load lives in three documents, deliberately split across two locations:

- **`research-method.md`** — framing, gathering, the evidence-code system, claim strength, worked quantities.
- **`report-writing.md`** — structure, numbers, equations, figures, citations, the bilingual mirror,
  production, self-review, revision discipline.
- **`zoryx-report-style-guide.md`** (+ `assets/zoryx-report.css`) — the print form: type scale, A4 geometry,
  cover, components, exact build commands. *Kept outside this repository — see §3.1.*

![Figure 1 — Three layers, and what is portable.](figures/architecture.svg){width=100%}

The first two are deliberately **organisation-neutral** — they're written as general technical-research
practice, not house habit, so they survive being read by someone outside the company. That is why they are
the two that live in this repository. Only the style guide is branded, and it is kept separate.

---

## 2. Why it's built this way

Six decisions worth understanding before you change anything, because each one is load-bearing.

**The command is a pointer, not the method.** ~30 lines in the command, ~800 in the method documents. The
method is a git repository; the commands are machine-local config. Keeping the method out of the command
means you edit the method in one place, in a normal document you can read and diff, with real history behind
it, and every machine picks the change up on the next `git pull` — without anyone touching harness config. It
also means the method is portable across tools: the same three documents drive Claude Code and Codex
identically, because they're just prose.

**Split by when the rule fires, not by topic.** The two documents could have been one. They're split because
gathering rules and writing-up rules fire at different moments, and a single document means carrying the
whole thing in context to do either half. You load the half you're in.

**One gate, written twice.** `research-method.md` ends with a five-item hand-off condition;
`report-writing.md` opens by checking the same five items from the other side. That redundancy is the point —
whichever command you invoke, the gate gets checked, and neither command has to trust that the other one ran.

**The study folder is the interface — and it's re-entrant.** The two commands don't hand state to each other
through the conversation. They hand it through files: `notes-<sub-question>.md`, `sources/`, `assets/`. So a
study survives a closed terminal, a different machine, a different agent, or a six-month gap. And going
*backwards* — drafting exposes a hole, so you re-enter `/research` — is normal, not a restart. It is not a
state machine.

**Deliberate invocation only.** Neither command auto-fires. There's no trigger block in any `CLAUDE.md` or
`AGENTS.md` telling the agent to notice research-shaped requests and start a study. This was decided
explicitly: a study commits real effort and creates a folder in a synced tree, so it starts when a person
says so. Both install formats in §3.3 preserve that: a command file runs only when you type it. §3.4 notes
where the alternatives would quietly break it.

**Labels applied while gathering, never retrofitted.** The evidence-code system (`research-method.md` §7 —
`[P] [R] [C] [U] [N]` for facts, `[M] [D] [S] [I]` for numbers) is the substance of the whole standard. The
codes must be written into the notes at the moment a source is read, because provenance that wasn't recorded
then cannot be reconstructed later. A report that tags claims after the fact is guessing. This is why
`/research` is a separate pass that ends before drafting starts.

---

## 3. Install

### 3.1 Get the method and the style guide onto the machine

The commands are useless without them, and they sit in two places on purpose.

**The method — this repository.** Clone it anywhere; `~/Coding/research-standard/` is the reference location:

```
research-standard/
├── research-method.md
├── report-writing.md
├── install.sh          ← the installer you run in §3.3
├── commands/           ← the command templates it fills in
└── guide/              ← this document, its figures and PDFs
```

**The print style guide — the one branded layer, kept out of the repository:**

```
~/Nutstore Files/Business/_ZORYX/templates/
├── zoryx-report-style-guide.md
└── assets/zoryx-report.css
```

`/research` needs only the first. `/report` needs both: the method for structure and evidence codes, the
style guide before it produces any PDF. **Note both paths — you'll paste them in at §3.3.** Nothing in the
method depends on either location, so if your copies live elsewhere, use your own paths.

### 3.2 Check the toolchain

`report-writing.md` §7 is explicit that it installs nothing and assumes these are present. Check, don't
assume — a converter that isn't there fails at the worst moment:

| Need | Tool | Check |
|---|---|---|
| Markdown → HTML | `pandoc` | `pandoc --version` |
| HTML → paginated PDF | `weasyprint` | `uvx weasyprint --version` |
| PDF inspection (pages, fonts, glyphs) | `pymupdf` | `pymupdf --help` |
| Reading Office docs / PDFs | `markitdown` | `markitdown --version` |
| Body / heading / mono fonts | IBM Plex Sans, Serif, Mono | `fc-list "IBM Plex Serif"` |
| CJK font, if you produce Chinese | Microsoft YaHei (see §6) | `fc-list "Microsoft YaHei"` |

Reference: on the origin machine these are `pandoc 3.1.3`, `WeasyPrint 69.0`, fonts under
`~/.local/share/fonts/{ibm-plex,YaHei}` (run `fc-cache -f` after adding any).

`weasyprint` does **not** need a permanent install — `uvx weasyprint …` fetches and runs it on demand, which
is what the style guide's build pipeline uses. It does need system Pango present, which any normal Linux
desktop has.

**Do not substitute a second PDF route.** Chromium/Edge `--print-to-pdf` cannot render CSS `@page`
counters, so reports come out with no page numbers. This was settled; one pipeline only.

### 3.3 Install the two commands

Run the installer from the repository root:

```bash
./install.sh
```

It asks which harness you use, offers the style guide it can find (or asks for the path), and writes the
command files with both paths already filled in. Non-interactively:

```bash
./install.sh --tool both --style-guide ~/path/to/your-style-guide.md
```

`--dry-run` shows what it would write without writing it; `--help` lists the rest.

Where things land:

| | Claude Code | Codex |
|---|---|---|
| **Template** | `commands/claude-code/` | `commands/codex/` |
| **Installed to** | `~/.claude/commands/` | `~/.codex/prompts/` |
| **Command becomes** | `/research`, `/report` | `/prompts:research`, `/prompts:report` |
| **Name comes from** | The filename | The filename |
| **Arguments** | `$ARGUMENTS`, plus `$1`, `$2`, named | `$ARGUMENTS`, plus `$1`–`$9`, `KEY=value` |

**What gets filled in.** The templates carry two placeholders — `research.md` uses the first, `report.md`
both:

```markdown
**Method folder:** `__METHOD_DIR__`     ← this repository
**Style guide:** `__STYLE_GUIDE__`      ← the branded layer, from §3.1
```

**Why the style guide is a parameter at all.** `report-writing.md` never names one. It refers to
`{{STYLE_GUIDE}}` and deliberately leaves it unbound, so the method stays style-agnostic and can serve any
organisation's print form; the installed `/report` command is what binds the hole to a real file. That token
is **not** a path — the installer leaves it exactly as it is. Installing by hand means copying the two files
and replacing only the `__…__` tokens.

The two template sets differ only in cross-references (`/report` vs `/prompts:report`) and one line about parallel
sub-agents. Keep them separate; there's no reason to make one file serve both.

This document writes `/research` and `/report` throughout — read them as `/prompts:research` and
`/prompts:report` on Codex.

### 3.4 Two things worth knowing about the formats

**Claude Code has merged custom commands into skills.** A file at `~/.claude/commands/research.md` and a
skill at `~/.claude/skills/research/SKILL.md` both produce `/research` and behave the same way; the
`commands/` form keeps working and is what the origin machine uses. Skills only add things these commands
don't need — a folder for supporting files, and letting the model invoke them on its own. Since these
commands are deliberately manual-only (§2), the plain command file is the better fit.

**Codex's custom prompts are formally deprecated** in favour of its skills, but they still work in both the
CLI and the IDE extension. They also have a property that suits this workflow: a prompt only ever runs when
you type it. Codex skills, by contrast, can be activated by the model when it judges them relevant — which
is exactly the auto-firing behaviour §2 rules out. If Codex eventually drops prompts, the migration is to
`~/.codex/skills/research/SKILL.md` with `name:` and `description:` in the frontmatter.

### 3.5 Verify

1. Start a fresh session. (Claude Code picks up new command files without a restart, but if you just created
   `~/.claude/commands/` for the first time, restart once so it starts watching the directory.)
2. Type `/` and confirm both commands appear in the autocomplete list with their descriptions — `/research`
   and `/report` on Claude Code, `/prompts:research` and `/prompts:report` on Codex.
3. Invoke it with a throwaway topic. **It should immediately read `research-method.md` and then stop, showing you a
   proposed sub-question split and asking for agreement.** If it starts searching the web instead, the method
   folder path in §3.3 is wrong and it silently failed to read the method — that's the one failure mode worth
   testing for.

---

## 4. How to use them

![Figure 2 — The loop, and the gate in the middle.](figures/lifecycle.svg){width=100%}

Both take a topic as an argument, and ask if you leave it off:

```
/research Should we qualify a second foundry for the switch process?
/report   competitors/menlo-micro
```

**A normal study runs across several sessions**, not one. The shape:

1. **`/research <question>`.** It states the decision, who owns it, and a sub-question split — then stops for
   your agreement. Correct the split here; it determines the report's sections, the notes files, and the
   fan-out briefs, and it's expensive to change later.
2. It proposes a study folder location and name, and waits again before creating anything.
3. It gathers — reading what's already on disk first, then searching for what's genuinely missing — writing
   labelled findings into one `notes-<sub-question>.md` per sub-question and capturing sources into
   `sources/`.
4. It computes the quantity that decides each sub-question, keeping the script in `assets/`.
5. It closes by telling you which of the five gate items hold and which don't.
6. **`/report <folder>`.** It re-checks the gate, tells you which branch it's taking, drafts, mirrors into
   Chinese if the deliverable needs it, builds the PDF, inspects it, and reads you the self-review checklist
   item by item.

**Between the two**, read the notes files. That's the working record, and it's where a bad label or a
too-broad claim is cheapest to catch.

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

**Honest caveat:** as of the standard's build date (2026-07-30), the documents had **not yet been run
end-to-end on a real study**. They're a careful distillation of prior dossiers, not a battle-tested pipeline.
Expect to find places where the method is wrong, and expect to edit the spec documents rather than working
around them — that's the intended failure mode.

---

## 6. Sharp edges

**Chinese headings and tables can render as empty boxes without Microsoft YaHei.** The stylesheet's body
stack falls back to `Noto Serif CJK SC`, but the heading and table stacks end at `DejaVu Sans`, which has no
CJK coverage. So on a machine with Noto CJK but no YaHei, Chinese *body* text renders and Chinese *headings
and table cells* tofu — a partial failure that's easy to miss. Either install YaHei, or add a Noto CJK
fallback to those two stacks in `assets/zoryx-report.css`. *(Flagged, not changed — that stylesheet is the
house standard and isn't mine to edit.)*

**pandoc's default template centres the body in a narrow column.** The stylesheet resets
`body { max-width: none; width: auto; margin: 0 }` to fix it. If you build outside the documented pipeline,
you'll get ~40 mm side margins and won't know why.

**Escape the dot in table-of-contents numbers.** `- 12. Title` parses as a nested ordered list and renders as
"1.". Write `- 12\. Title`.

**Don't reorganise the synced tree.** This applies to the Nutstore side — the style guide and the study
folders — not to this repository. That tree is cloud-synced and versioned by dated filename
(`YYYY.MMDD <Title> (EN).md`), so moving or renaming files as cleanup churns the sync and destroys the
version history. It is not a git repo, and `.git` directories must stay out of it: a sync client writing
concurrently into one can corrupt the index and objects.

**The model-routing table (`research-method.md` §5) is hand-maintained.** Leave it alone; it's deliberately
exempt from staleness sweeps.

**Existing dossiers keep their original labels.** Some pre-date the current two-family code system and use
looser sets. Don't retrofit them; new work uses the current codes.

---

## Sources for the harness details in §3.3–§3.4

- [Claude Code — slash commands and skills](https://code.claude.com/docs/en/slash-commands) — `~/.claude/commands/<name>.md`,
  the commands-into-skills merge, frontmatter fields, and argument substitution.
- [Codex — Custom prompts](https://learn.chatgpt.com/docs/custom-prompts) — `~/.codex/prompts/`,
  `/prompts:<name>`, `description` / `argument-hint` frontmatter, placeholder forms, and the deprecation
  notice.
- [Codex — Build skills](https://developers.openai.com/codex/skills) — the migration target if prompts are
  removed: `~/.codex/skills/<name>/SKILL.md`, required `name`/`description`, invoked with `$<name>`.

*Harness details above were checked against these docs and against the local installs (Claude Code, and
`codex-cli 0.130.0`) on 2026-07-30 — both tools move quickly, so re-check if this reads as stale.*
