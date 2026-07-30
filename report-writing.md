# Report writing — how to write the study up

How a finished study becomes a report someone can decide from: structure, quantities, equations, figures,
citations, the bilingual mirror, production, and what to check before delivery. Written for technical
research reports generally — company, academic or otherwise — not for one organisation's house practice.

Its companion `research-method.md` covers the work itself: framing, gathering, evidence labels, analysis. It
assumes you arrive here with a study folder whose `notes-*.md` files hold labelled evidence and reproducible
calculations. Visual form — type scale, page geometry, cover, stylesheet — is specified separately in
`{{STYLE_GUIDE}}`.

**`{{STYLE_GUIDE}}` is a placeholder, deliberately left unbound.** This document is style-agnostic: the
command that invoked it names the print style guide to use, and that is what `{{STYLE_GUIDE}}` means wherever
it appears below. If nothing bound it, ask which style guide governs before producing any PDF.

These are general rules. They are written to outlast any particular document.

---

## Before you draft — the entry condition

This document assumes a study folder (`research-method.md` §2) that has reached its hand-off condition.
Verify it by reading the folder, not by asking:

- [ ] `README.md` names the decision, who makes it, and the sub-questions — these become the report's
      sections (§1);
- [ ] every sub-question has a `notes-*.md` file, or an explicit line recording that it was dropped and why;
- [ ] every finding you intend to promote into the report carries a label (`research-method.md` §7) and a
      citation that resolves;
- [ ] the primary material is in `sources/`, not merely linked (`research-method.md` §6);
- [ ] every deciding quantity has a script in `assets/` that still runs, and the questions research could not
      settle are written down.

**A failed check is not a reason to stop.** Which branch to take depends on how much is missing:

- **Nothing is there** — this is a research task in the shape of a write-up request. Start at
  `research-method.md` §1. Drafting now would mean inventing the evidence base.
- **Some of it is there** — draft, and carry the gaps rather than closing them: each unbacked claim is
  labelled `[U]`, and each open question goes into the closing table (§1). A gap that is labelled is a
  finding; a gap that is smoothed over is a defect.
- **Revising an existing report** (Rev *n*) — the entry condition applies only to what the revision touches;
  the rest of the document already passed it.

The study folder is re-enterable. Studies loop — draft, find a hole, research, redraft — so returning to
`research-method.md` part-way through a write-up is normal, not a restart.

---

## Part I — Structure

### 1. The report is shaped by the decision it serves

The decision, its owner and its sub-questions were fixed before the research started
(`research-method.md` §1). The report's job is to answer them in the order a decision-maker needs them. A
report that ends in a summary rather than a verdict has failed.

- **Lead with the answer.** A reader who stops after the first page must still have the verdict and its
  basis. Evidence before conclusions *within* a section; conclusions before evidence *across* the document.
- **Give each sub-question its own section and its own answer.** Do not weld one verdict over sub-questions
  whose answers diverge — say plainly that two of the three are yes and the third is not.
- **Cover the risks that nobody prices** — management attention, staff diverted from the core product,
  single points of failure — alongside the technical and financial ones.
- **Order the recommendations cheapest-and-most-decisive first**, and say explicitly which steps commit
  money and which do not.
- **Close with what desk research cannot settle**: a table of question → why it matters → who can answer it,
  and where possible a named call list with the question phrased so the answer is a number.

---

## Part II — Substance

### 2. Numbers, money and units

- **Every figure states its currency.** Never a bare number. A converted figure keeps its source currency
  alongside, and the conversion is marked as one.
- **Every price is either sourced or a labelled planning estimate**, labelled at the point of use — not only
  in a footnote. Never let an estimate sit in a table where it reads like a quotation. A document containing
  prices carries that caveat near the top.
- Show the arithmetic behind any threshold that drives a recommendation, so a reader can flex an assumption
  and watch the answer move.
- **Cost figures must reconcile against the governing budget or funding model** — whatever holds the
  authority for the decision at hand: a company budget, a grant or programme budget, a departmental plan.
  Do the reconciliation before delivery, or state in the report that it has not been done.

### 3. Equations

**Author equations in LaTeX.** For LaTeX deliverables they go in directly. For HTML or Markdown deliverables,
render the LaTeX to SVG and inline the result — this keeps the output vector, self-contained, and free of
any runtime dependency in the PDF pipeline. Keep the `.tex` source next to the document so the equation can
be re-rendered rather than re-typed.

This needs a LaTeX installation with `standalone`, and `dvisvgm` or `inkscape` to convert (see §7). Use a
Unicode-capable engine — `lualatex` or `xelatex` — wherever CJK appears in an equation.

Every displayed equation is followed by a definition of its symbols and units, and — where it drives a
conclusion — by the worked number.

### 4. Figures

**Include a figure whenever it explains a concept, or illustrates a calculation or model result, better than
prose does.** Architecture comparisons, process cross-sections, scaling relationships, parameter sweeps and
trade-off curves usually qualify. Decoration does not: a figure earns its place by carrying information the
text cannot carry as compactly.

**Format — choose by target, not by dogma.** The test that matters is whether the smallest text in the
figure is crisp at final print size, not whether the file is vector.

| Deliverable | Preferred | Also fine | Avoid |
|---|---|---|---|
| Markdown → PDF (`pandoc` → `weasyprint`, §7) | **SVG** — vector, and the renderer embeds local files, so the PDF stays self-contained either way. Check it in the rendered PDF: SVG support is partial and an unsupported feature fails silently | **PNG**, sized by the pixel rule below | **EPS and PDF** — neither renders reliably through this pipeline |
| LaTeX | **TikZ / PGFPlots** (native, styled with the document) | **PDF** for externally generated plots; **PNG at ≥300 dpi** | **EPS** (legacy PostScript-era; needs a conversion shim); **SVG** (needs `--shell-escape` + Inkscape — fragile) |

- **Diagrams** — architecture, process cross-sections, schematics — should be vector, because they are mostly
  text and lines and will be zoomed.
- **Data plots** may be raster. Prefer raster outright for dense content — large scatters, heatmaps, contour
  fills, anything with alpha blending — where vector output balloons the file and can stall the renderer. A
  useful middle path is rasterising only the heavy data layer while keeping axes and labels vector.
- **Size raster figures in pixels, not by a dpi setting.** "300 dpi" means nothing until the placed width
  is fixed: required width in pixels = 300 × the figure's final width on the page, in inches. A plot placed
  5 in wide needs ≥ 1500 px. Exporting at 300 dpi from a screen-sized canvas lands nearer 100 dpi on paper.
- **Keep the generating script**, and the format becomes a one-line change. That matters more than the
  choice itself.
- **Build figures from real data**, not from illustrative shapes. A plot of a calculation must be generated
  from the same script that produced the numbers in the text, and that script is kept with the study.
- Every figure carries a caption and a source or derivation line — measured, vendor-published, or computed
  here from cited inputs, naming the generating script where the figure is computed.
- Legible at print size: check the rendered PDF, not the screen. Don't encode meaning in colour alone.
- Match the house visual style for branded deliverables — the same palette, type and line weights across
  every figure in the report, so the set reads as one document rather than a collage.

### 5. Citations

- **IEEE style, numbered, cited as `[n]` at the point of use**, alongside naming the source inline where
  that helps. Organisation/author, title, venue, date, URL, accessed date. One reference per line, single
  continuous numbering.
- Vendor pages, patents, filings and tender notices are primary sources here and are cited as such.
- Cite internal documents too, by path, so a later session can find the basis.
- **Once a document has been circulated, append new references rather than renumbering.** Renumbering
  invalidates every note a reader has taken and breaks any translated mirror. Say in the reference preamble
  that later entries are appended.

---

## Part III — The bilingual mirror

### 6. Bilingual deliverables

Work that informs capital allocation or goes to external parties is produced as **English plus a genuine
Chinese mirror, with PDFs of both**. Per-directory language rules still take precedence for folders that
work natively in Chinese.

- A mirror is a mirror: same structure, same tables, same numbers, same citation sequence — not a summary.
- **Verify the mirror by reading it against the English, section by section.** The Chinese version is a
  direct and faithful translation: the same content, the same numbers, the same citation sequence — nothing
  added, nothing summarised away. Counting citation markers, headings and callouts between the two renders is
  a useful backstop for dropped elements, but it is not the check: a mistyped figure or a quietly-reworded
  conclusion passes every count.
- **Evidence codes are language-neutral** (`research-method.md` §7) — `[P]` stays `[P]` in both documents, so
  their counts and positions must match exactly, and only the legend table is translated. A code that differs
  between the two versions is an error in one of them.
- Chinese text needs its own typographic settings, or the translated document runs materially longer.
- Name Chinese organisations in both languages, in both documents.

---

## Part IV — Production

### 7. Toolchain

**One pipeline for long-form reports: Markdown → `pandoc` → `weasyprint`.** Markdown keeps the source
diffable and translatable; weasyprint carries the print CSS a browser print path cannot — `@page` counters,
so pages are numbered, and dependable page-break control. Don't maintain a second route. The stylesheet,
page geometry, type scale, authoring conventions and exact build commands are specified in
`{{STYLE_GUIDE}}`; what follows is only what has to be true of the machine.

**Tools a report assumes.** These guidelines don't install anything — whoever runs the study is responsible
for having them present, and for checking rather than assuming:

| Need | Tool |
|---|---|
| Markdown → standalone HTML | `pandoc` |
| HTML → paginated PDF | `weasyprint` |
| Inspecting the produced PDF — page count, fonts, figures, glyph coverage | `pymupdf` |
| Equations → SVG | a LaTeX installation with `standalone`, plus `dvisvgm` or `inkscape` |
| Reading source material — Office documents, layout-heavy PDFs | a Markdown converter and page-level PDF extraction |
| Fonts, installed locally | the report's body, heading, mono and CJK families — weasyprint renders offline and silently substitutes whatever it cannot find |

Anything that shells out to a converter you have not confirmed is installed will fail at the worst possible
moment. Check first.

**Always inspect the generated PDF before calling it done** — page count, figure count, and for Chinese
output the CJK glyph count. Font-fallback failures render as blank boxes and are invisible otherwise.
Record the resulting baseline in the study's handoff notes so later drift is detectable.

Use the matching document skill for `pptx` / `docx` / `xlsx` deliverables rather than hand-rolling the file,
and the applicable design system or house style for anything branded. Convert source material rather than
guessing at it: markdown converters for text, page-level extraction for layout-heavy PDFs, and read scanned
or vector-outlined pages as images.

---

## Part V — Before and after delivery

### 8. Self-review before delivery

The characteristic failure here is not a missing source. It is **a claim in one section contradicted by a
fact already stated in another**. Before delivering, check that:

- [ ] no claim contradicts something the document already establishes elsewhere — read the summary against
      the body, and any claimed advantage against the competitive analysis;
- [ ] every strong claim is as narrow as its evidence;
- [ ] every substantive claim and hard figure carries an evidence code (`research-method.md` §7), none left
      bare and none inflated — check `[C]` posing as `[P]`, and `[D]` or `[S]` posing as `[M]`;
- [ ] the legend for those codes is reproduced near the top of the document, in both language versions;
- [ ] the words *only*, *nobody*, *every*, *first*, *the one thing* have each been re-read against what the
      evidence actually supports (`research-method.md` §8);
- [ ] every internal cross-reference still resolves after editing;
- [ ] every price carries a currency and a sourced/estimate label, and every cost figure reconciles against
      the governing budget or funding model — or says that it does not;
- [ ] every figure has a caption, a source line, and is legible in the rendered PDF;
- [ ] every computed number, table and figure names the script that produced it, and that script is in the
      study folder;
- [ ] the Chinese mirror has been read against the English section by section — same content, same numbers,
      same labels, same citation sequence;
- [ ] the folder's notes and conventions still describe what the report now says.

**When a contradiction surfaces — found internally or raised by the reader — treat it as a substantive
error, not a wording problem.** Fix the claim, then propagate the correction into the summary, the tables,
the labels and the folder notes. Half-fixing the sentence that was pointed at leaves the report wrong.

### 9. Revision discipline

- **The body states the current conclusions only.** A report of this kind goes through several rounds, and
  the thinking changes along the way. A reader who meets a superseded idea in the body has no way to tell
  that it is superseded, and may act on it — so the body must never narrate its own revision history. Where
  the evolution is worth preserving, it goes in an appendix, which also records reversed conclusions and
  points to the section that now holds the current position.
- **Dated filenames.** A revision to an existing study is made in place and keeps its original date — it is
  Revision *n* of that document. Only a genuinely new study gets a fresh date, because the earlier snapshot
  is the record of what was known when a decision was made.
- **Stamp the revision and its date on the cover** — `Rev n · YYYY-MM-DD` — so a reader can say which
  version they are holding. This is also what makes §5's append-only reference numbering unambiguous:
  references [1]–[n] belong to Rev 1, and later entries were appended in a named later revision.
- Update the study's handoff notes in the same pass: what changed, what it unblocked, what it invalidated.

### 10. Cautions

- Outputs inform **technical, business and IP decisions but are not legal, environmental-compliance or
  investment advice.** Flag genuinely close freedom-to-operate calls for counsel; flag permitting and
  export-control questions for a qualified consultant rather than answering from recall.
- **Competitive, financial, patent and equipment facts go stale.** Cite the source and date of every concrete
  claim so a future reader can re-verify it.
- Personal data, confidential financials and identifiers stay inside the folder that owns them — not copied
  into unrelated documents, not sent outward.
- **Know how the folder is stored and versioned before reorganising it.** A cloud-synced tree, a shared
  drive and a git repository each punish a different mistake, and filename-based version history is easy to
  destroy. Don't move, rename or bulk-reorganise as cleanup without asking.
