# Research method — how to run a study

How the work is done: framing the question, gathering evidence, judging what it supports, and carrying the
analysis far enough to answer something. Written for technical research generally — company, academic or
otherwise — not for one organisation's house practice.

Its companion `report-writing.md` covers the write-up: structure, figures, citations, bilingual mirrors,
production and self-review. The hand-off between the two is the study folder's `study/notes-*.md` files (§2): this
document says how evidence gets into them, that one says how it gets out.

These are general rules. They are written to outlast any particular study.

---

## Part I — Framing

### 1. State the purpose and viewpoint, then split the question

**Before searching, establish the study's purpose, intended reader and viewpoint.** A decision study names
the decision and who makes it; an impartial survey names the question and scope. Use the commission and
local instructions when they settle this. If the viewpoint is unclear and would change the framing or
recommendations, ask the user. Record the agreed framing in `README.md`. Viewpoint guides relevance and
presentation; it does not change the standard of evidence.

- **Split the question into sub-questions that can have different answers.** A single "should we do this?"
  usually hides two or three questions whose answers diverge; researching them as one produces mush. The
  split drives everything downstream — one sub-question per fan-out brief (§4), one per notes file (§2), one
  per report section.
- Write the sub-questions down before starting. They are the study's scope, and the record of what was in
  it if the answer later looks incomplete.
- For a decision study, say which sub-question decides the matter. Studies drift toward whichever question
  is easiest to answer.

### 2. The study folder

Use the existing idea folder when there is one. For a systematic study, keep its working material under
`study/` so the folder root remains an entry point to the commission, current state and deliverables.
Read the folder's instructions and storage conventions before creating anything. A small exploratory
brainstorm does not need this study layout or empty scaffolding.

```
<idea>/
  README.md                        the purpose, reader, viewpoint, scope and sub-questions. Entry point.
  HANDOFF.md                       state for the next session; the map into study/
  AGENTS.md / CLAUDE.md            project instructions, when present; do not create by default
  YYYY.MMDD <Title> (EN).md        the deliverable — markdown is the source of truth
                        (EN).tex   build artefact from pandoc; never hand-edited
                        (EN).pdf   compiled from the .tex, per report-writing.md §7
  YYYY.MMDD <Title> (ZH).*         the mirror, per report-writing.md §6
  references/                     readable PDFs cited by the delivered report (§6; report-writing.md §7)
  study/
    notes-<sub-question>.md        one file per sub-question from §1, evidence with its labels
    sources/                       captured primary material — PDFs, saved pages, extracted text
    fetch-list.html                current human source requests, when any are outstanding
    assets/                        figure and calculation scripts; preamble-local.tex if needed
    <inventory>.csv                patent lists, part comparisons, vendor matrices — tabular, not prose
```

**`README.md` and `HANDOFF.md` stay at the root with the deliverables and any project instructions.**
The README is the commission. It holds the agreed framing constraints; some are instructions to the
researcher and deliberately never appear in the report. Losing it is how a later pass
silently reintroduces a filter the framing excluded. The HANDOFF is the map *into* `study/`; burying it
inside the thing it maps defeats the purpose.

If a distinct second commission develops within the same idea, give its evidence a named area under
`study/` and identify that area in the root README and HANDOFF. It holds that commission's notes, sources,
assets and fetch list; the hand-off checks below apply to that area. Keep the report build's shared
`study/assets/preamble-local.tex` in its expected place. Do not rearrange an existing cloud-synced folder
just to match this example.

The notes files earn their place: they are where retrieval output lands and where evidence accumulates,
and they stay with the study after the report is written. A finding that was cut from the report is still
in the notes when the question comes back. **Keep them inside the idea folder, not in a sibling folder** —
paths in the report and the handoff are relative, the folder has to stay archivable and verifiable as one
unit, and evidence separated from its conclusion is evidence that drifts out of sync with it.

---

## Part II — Gathering

### 3. Ground before searching

Read what is already on disk before fetching anything. A working archive accumulates decks, filings, patents,
datasheets, measurement data and prior studies, and the answer is often already there — usually more specific
and more trustworthy than what a search returns. A study that re-derives from the web what a neighbouring
folder already established wastes effort and, worse, tends to contradict it.

Start by locating: the document that currently states the strategy, plan or numbers the study has to be
consistent with; the folder that owns the topic; and any prior study of the same question, including its
handoff notes. Then search for what is genuinely missing.

### 4. Parallelise — use sub-agents by default

**Whenever a task decomposes into independent sub-tasks, fan them out to sub-agents rather than doing them
in sequence.** This is the standing default, not something to ask about each time.

- **Check dependencies first.** If step B needs step A's output, they stay serial. Only fan out work that is
  genuinely independent.
- **Launch concurrently** — issue the sub-agent calls together in one message, not one after another.
- **Give each a self-contained brief** and ask for the conclusion, not the raw material. A sub-agent that
  returns twenty pages of page-dumps has moved the work, not done it.
- **The orchestrator keeps the synthesis.** Sub-agents gather and analyse; judgement, reconciliation of
  conflicting findings, and the final verdict stay with the main thread.
- Good candidates: sweeping several vendors, competitors or patents at once; investigating several
  independent questions; reading across many files; applying the same check to separate targets.
- Don't parallelise for its own sake. Small or serial work is done directly.

### 5. Model routing

Match model capability to the task when the harness allows a choice. Use the available models rather
than assuming names or tiers shared by Claude Code, Codex and other harnesses.

| Task | Capability | Why |
|---|---|---|
| Web search and retrieval — sweeping vendors, competitors, patents, standards; broad discovery | Fast model suited to broad retrieval | The work is finding and filtering, not judging. |
| Analysis of gathered material — reading long documents, extracting specs, reconciling sources that disagree, judging what a source actually supports | Strongest available analytical model | This is where errors are expensive and subtle. |
| New idea synthesis — generating architectures, framings, options, alternative business models | Model suited to divergent generation | Generate options before evaluating them. |
| Drafting report prose once the conclusions are fixed | Efficient writing model | Execute against a settled outline. |

The split matters most at the seam between search and analysis: a retrieval pass that also draws
conclusions will smuggle a weak inference into the report as though it were a finding. Keep retrieval and
judgement in separate passes.

### 6. Search and source discipline

- Verify moving facts — legal status, pricing, market position, product availability — against a live
  source rather than a recalled answer.
- **Batched OR-searches under-report.** A candidate that survives a combined query must be re-checked with
  its own quoted search before it is called clean.
- Resolve patent portfolios by assignee, including predecessor and acquiring entities.
- Capture what matters locally. A source that only exists as a URL will be gone when someone tries to check
  it. Keep the PDF, or the extracted text, alongside the work — and **record, in the notes, which captured
  file backs which citation**. That register is for the study folder only: the report cites the original
  source (paper, datasheet, standard, filing), never the note or the capture (`report-writing.md` §5).
- For material likely to be cited in the report, record enough bibliographic detail and a stable original
  URL or identifier for readers to find it. Obtain the full PDF when one is available so the report can
  include a readable copy in its adjacent `references/` folder (`report-writing.md` §7). A note or file
  that exists only on this computer is a research lead, not a reader-accessible reference.
- **File each captured source once in the study's `sources/`, not once per sub-question.** A source may support
  several notes files, and the sub-question split may change. Keep the original and its extracted text
  together under the same descriptive stem. Start with a flat `sources/` folder; when it becomes hard to
  navigate, use shallow folders by stable source kind or collection (for example papers, patents or
  vendors), not by sub-question. Do not move existing captures merely to impose a new scheme.
- **Maintain `study/fetch-list.html` when human help is needed to obtain a source** (or `fetch-list.html`
  in a named study area under `study/`). Keep one current, self-contained HTML list and link it from the
  root `HANDOFF.md` while requests are open. For each item, give a direct DOI or source URL, enough
  bibliographic detail to identify it, the priority and reason it
  matters, the affected sub-question(s), what was accessible and what remains missing, and where to put the
  obtained file under the study's `sources/`. Date the list and keep only outstanding requests in it. When
  the human supplies a source, record its receipt and captured path in the notes or HANDOFF, then remove
  that item from the next HTML update. Read and verify the source before strengthening any claim or evidence
  code. A fetch-list entry records a gap; it does not satisfy the captured-primary-material hand-off check
  below. If no human fetch is needed, do not create an empty list.
- If a source could not be read — blocked, paywalled, abstract only — record that fact. Never imply
  something was read when it was not.

---

## Part III — Evidence

Labels and claim strength are applied **while gathering**, in the notes files — not retrofitted at write-up.
Provenance that was not recorded when the source was read cannot be reconstructed afterwards.

### 7. Label every substantive claim

One label per substantive claim and per hard figure, written as a bracketed letter at the end of the sentence
or table cell, after the citation. Two families, because a statement and a number fail in different ways: the
first asks *how do we know this*, the second *where did this number come from*.

**Facts and statements**

| Code | Name | 中文 | Means |
|---|---|---|---|
| **[P]** | PRIMARY | 一手记录 | A verifiable primary record — company registry, regulatory filing, granted patent, standard, datasheet, or the paper itself. Cited by number. |
| **[R]** | REPORTED | 二手报道 | Credible secondary reporting or a named interview — trade press, conference coverage. Weaker than a filing, far stronger than a rumour. |
| **[C]** | CLAIMED | 声称 | Asserted by the company or an interested party — website, press release, joint announcement. True *as a claim*; not independently confirmed. |
| **[U]** | UNCONFIRMED | 未确证 | Unverified, self-contradictory, or with no traceable original source — database valuations, unnamed customers, vague "shipping" language. Not a basis for a decision. |
| **[N]** | NEGATIVE | 未见证据 | Searched for and not found. Name what was checked. |

**Numbers and performance**

| Code | Name | 中文 | Means |
|---|---|---|---|
| **[M]** | MEASURED | 实测 | A measurement on real hardware — ours, or an independent measurement of a part that can be bought. Say whose, and on what part. |
| **[D]** | DEMONSTRATED | 研究验证 | Measured on a research vehicle — paper, conference demo, prototype. The physics works; it is not purchasable. |
| **[S]** | SIMULATED | 仿真/预测 | Simulation, model, roadmap figure or market forecast — a number describing something that does not yet exist. |
| **[I]** | INFERRED | 本报告推算 | Calculated or reasoned in this report from cited inputs. The inputs are sourced; the conclusion is ours. |

`[C]` and `[U]` apply to numbers as well: a vendor-asserted specification with no document behind it is `[C]`,
and a number with no traceable origin is `[U]`.

**Three inflations do the damage** — reading `[C]` as `[P]`, `[D]` as `[M]`, and `[S]` as `[M]`. Each converts
something that cannot be bought or checked into something that can, which is precisely the error a report
exists to prevent.

- **When two codes apply to one fact, use the weaker one.** A vendor's simulated roadmap number is `[S]`, not
  `[C]`. A paper's measurement of a research device is `[D]`, not `[M]`.
- **A compound code marks a compound sentence, not a compromise.** `[P/C]` is legitimate where one sentence
  carries two facts of different provenance — a registry-confirmed subsidiary alongside the company's own
  account of why. Prefer splitting the sentence so each fact carries its own code; where it must stay whole,
  the weaker code governs any conclusion drawn from it.
- **Every report reproduces the legend** near the top. Single letters are terse by design, and a reader
  cannot infer them.
- **The markers are language-neutral.** `[P]` is `[P]` in the English and in the Chinese mirror; only the
  legend is translated. Nothing to mistranslate, and the mirror's marker count becomes an exact check
  (`report-writing.md` §6).
- **Primary sources, not assertion.** If a part fails a spec, put the actual datasheet figures in the notes
  rather than asserting the mechanism. Verify even the requester's own stated premises against datasheets
  and standards.
- **When reporting a negative, state what was checked.** "No supplier publishes a price" is worthless;
  naming the suppliers checked makes it auditable and re-testable.
- **Don't discard an unbacked vendor figure** as merely unverified — label it `[C]`, attribute it, and
  footnote what the source does and does not show. It is often the only number available.
- **Sub-agent findings are labelled on the same basis as the main thread's.** A sub-agent that reads a page
  has seen the source, and its finding carries the code its evidence earns. What it must return with the
  finding is the citation — document or URL, plus accessed date — and the captured source per §6. A finding
  whose source cannot be resolved is `[U]`, whoever produced it.
- **Keep a metrics-vs-evidence table** for any study that turns on performance numbers: one row per metric,
  with its value, its code and its source, and research demonstrators kept strictly separate from product.

### 8. Claim strength

**Prefer a narrow claim that survives to a broad one that reads better.** This is the most common failure
mode in this kind of work, and the most damaging, because an overstated advantage misdirects real capital.

- "Nobody advertises X" is not "nobody can do X". Say which one is meant.
- A negative search result is weaker than a capability finding. Mark the difference explicitly.
- Distinguish a **structural** advantage (competitors cannot follow) from a **timing** advantage
  (competitors have not yet bothered). Say which, and if it is timing, say how long it plausibly lasts.
- Watch the words *only*, *nobody*, *every*, *first*, *the one thing*. Each is a claim that one
  counter-example destroys.

**Commercialisation vocabulary must be tiered.** What a company says about its own maturity is the most
over-read evidence in competitive work, because every rung is *true* and only one of them is the one that
matters. Each proves exactly what it proves:

| Rung | Proves | Does not prove |
|---|---|---|
| Paper / chip experiment | the principle works; one sample reached one number | that the product is reliable, manufacturable or deployable |
| Trade-show demonstration | the system runs, and interoperates with a test setup | that any customer has accepted it |
| Engineering sample / evaluation platform | customers can begin testing | design-in, or any order |
| Pilot / design-in | the product is inside a customer's engineering process | volume purchasing |
| Purchase order | a defined commercial requirement exists | recognised revenue, or repeat business |
| Volume delivery | the supply chain can execute | profitability, or deployment at scale |
| Verifiable revenue | commercialisation produced a financial result | that the revenue is sustainable or the margin healthy |

Never write an investment, a partnership, a consortium membership, a joint appearance or "in discussions with
customers" as a customer order. State which rung the evidence actually reaches, and label it (§7). The same
discipline applies to a company's own roadmap: a published 2027 figure is `[S]`, at whatever rung the company
has reached today.

---

## Part IV — Analysis

### 9. Analysis means worked quantities, not asserted mechanisms

A mechanism explains *why*. A magnitude can decide *whether*. When a sub-question depends on a
quantity, work it through; a decision study that stops at the mechanism cannot support a decision.

- Carry the calculation through with real constants, and state where each constant came from.
- Define every symbol, with units. State the assumptions inline, at the point of use, rather than burying
  them — and say which way the answer moves if an assumption changes.
- Identify the threshold that decides the question, compute it, and compare it against what is actually
  available. A number that ends an argument is worth more than a page of discussion.
- Keep the calculation reproducible: the script or worksheet lives in the study folder, so a later session
  can re-run it after an input changes — and every number, table and figure it produces names it in the
  source line, so a reader can tell which script produced which result.
- Sensitivity matters more than precision. Say which input the answer is most sensitive to.

---

## Handing off to the write-up

The study is ready to be written up when all five of these hold. `report-writing.md` opens by checking the
same five from the other side — it is one gate, described twice:

- [ ] `README.md` names the purpose, reader, viewpoint and sub-questions; for a decision study, it also
      names the decision and who makes it (§1);
- [ ] every sub-question has a `study/notes-*.md` file, or an explicit line recording that it was dropped and why;
- [ ] every finding carries a label (§7) and a citation that resolves;
- [ ] the primary material is in `study/sources/`, not merely linked (§6);
- [ ] every computed quantity used to answer a sub-question has a script in `study/assets/` that still
      runs (§9), and the questions research could not settle are written down — they are a required input
      to the report's closing table, not a shortfall.

Then continue in `report-writing.md`. Reaching the hand-off does not close the study: returning here
part-way through a write-up, because drafting exposed a hole, is normal.
