# Report writing — how to write the study up

How a finished study becomes a report someone can use: structure, quantities, equations, figures,
citations, the bilingual mirror, production, and what to check before delivery. Written for technical
research reports generally — company, academic or otherwise — not for one organisation's house practice.

Its companion `research-method.md` covers the work itself: framing, gathering, evidence labels, analysis. It
assumes you arrive here with a study folder whose `study/notes-*.md` files hold labelled evidence and reproducible
calculations. Visual form — type scale, page geometry, cover, the document template — is specified separately in
`{{STYLE_GUIDE}}`.

**`{{STYLE_GUIDE}}` is a placeholder, deliberately left unbound.** This document is style-agnostic: the
skill that invoked it names the print style guide to use, and that is what `{{STYLE_GUIDE}}` means
wherever it appears below. Use the skill's unbranded default unless the commission specifies another
guide; a style guide does not determine the study's viewpoint or the report's author.

These are general rules. They are written to outlast any particular document.

---

## Before you draft — the entry condition

This document assumes a study folder (`research-method.md` §2) that has reached its hand-off condition.
For a distinct second commission with a named area under `study/`, apply the checks to that area's notes,
sources, assets and fetch list, as identified in the root README and HANDOFF.
Verify the entry condition by reading the folder, not by asking:

- [ ] `README.md` names the purpose, reader, viewpoint and sub-questions — these become the report's
      sections; for a decision study, it also names the decision and who makes it (§1);
- [ ] every sub-question has a `study/notes-*.md` file, or an explicit line recording that it was dropped and why;
- [ ] every finding you intend to promote into the report carries a label (`research-method.md` §7) and a
      citation that resolves;
- [ ] the primary material is in `study/sources/`, not merely linked (`research-method.md` §6);
- [ ] every computed quantity used to answer a sub-question has a script in `study/assets/` that still
      runs, and the questions research could not settle are written down.

If the study's `fetch-list.html` exists, read its current status before drafting. Carry outstanding source gaps
into the report with evidence codes no stronger than the material actually read; the fetch list itself is
not a citation or a substitute for a captured primary source.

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

### 1. Shape the report around its purpose and viewpoint

Use the purpose, reader, viewpoint and sub-questions recorded before the research started
(`research-method.md` §1). Confirm them before drafting if the study folder leaves them ambiguous.
For a decision study, answer in the order the decision-maker needs, with a verdict. For an impartial
survey, lead with the main findings and give a bounded synthesis; do not invent a recommendation.

For a new report, use author information supplied for this report; if missing, ask for name(s),
affiliation(s) if any, or an explicit choice to omit the byline before drafting. Do not infer it from
the folder name or style guide. For a revision, retain the existing byline unless the user requests a
change or it is unclear. Put the agreed byline in the Markdown YAML `author` field, or omit that field
if there is none.

- **Lead with the answer.** A reader who stops after the first page must still have the central finding
  or verdict and its basis. Evidence before conclusions *within* a section; conclusions before evidence
  *across* the document.
- **Give each sub-question its own section and its own answer.** Do not weld one verdict over sub-questions
  whose answers diverge; state the differences plainly.
- For decision studies, **cover the risks that nobody prices** — management attention, staff diverted
  from the core product, single points of failure — alongside the technical and financial ones.
- When recommendations are requested, **order them cheapest-and-most-decisive first**, and say explicitly
  which steps commit money and which do not.
- **Close with what desk research cannot settle**: a table of question → why it matters → who can answer it,
  and where possible a named call list with the question phrased so the answer is a number.
- **A multi-part report writes the part number into the part title.** The shared build renders top-level
  `#` part dividers unnumbered (`\part*`), so a part has a number only if its title carries one: write
  `# Part I: …`, `# Part II: …` (in a mirror: `# 第一部分：…`) literally, and keep the numbering in both
  the text and the TOC. This is the one hand-written number the standard allows — sections, figures and
  equations stay labelled and `\cref`-referenced (§5).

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

**Author equations in LaTeX**, in the markdown source, delimited `$…$` and `$$…$$`. Because the final
output is LaTeX (§7), they pass through untouched: no rendering step, no image round-trip, and the maths in
the delivered PDF stays **selectable, searchable and accessible** rather than becoming a picture of itself.

Use a Unicode-capable engine — `lualatex` or `xelatex` — wherever CJK appears in an equation.

Every displayed equation is followed by a definition of its symbols and units, and — where it drives a
conclusion — by the worked number.

### 4. Figures

**Include a figure whenever it explains a concept, or illustrates a calculation or model result, better than
prose does.** Architecture comparisons, process cross-sections, scaling relationships, parameter sweeps and
trade-off curves usually qualify. Decoration does not: a figure earns its place by carrying information the
text cannot carry as compactly.

**Format — choose by content, not by dogma.** The test that matters is whether the smallest text in the
figure is crisp at final print size, not whether the file is vector. For the build (§7): prefer **PDF**
for generated plots and diagrams — vector, embeds cleanly, no conversion shim; **TikZ / PGFPlots** where
the figure is worth styling with the document; **PNG at ≥300 dpi** for dense raster content. Avoid
**SVG** as a placed format (LaTeX cannot place it without `--shell-escape` + Inkscape — fragile) and
**EPS** (legacy).

**Emit both formats from the generating script.** SVG is the editable master — a colleague can open it and
change a label — while PDF is what the LaTeX build places. One extra line in the script keeps them in step;
converting by hand later does not.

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
  here from cited inputs (naming the inputs by reference number). The generating script is named in the
  study's handoff notes, not in the caption — the report carries no local paths (§5).
- Legible at print size: check the rendered PDF, not the screen. Don't encode meaning in colour alone.
- Match the house visual style for branded deliverables — the same palette, type and line weights across
  every figure in the report, so the set reads as one document rather than a collage.

**Reproducing figures from reference works.** Where a reference is load-bearing — the device photograph,
the measured curve, the architecture diagram that the argument actually stands on — reproduce its key
figure rather than describing it. A reader weighing the claim should see what the source shows.

- **Extract from the captured primary in `study/sources/`**, not from a web thumbnail: render the page and
  crop (`pymupdf` does both), at a scale that satisfies the pixel rule above. Keep the extraction script in
  `study/assets/` with the source file, page number and crop box recorded, so the figure re-runs like any
  other. **Name the extracted file `repro-*.png`** — the shared build recognises the prefix and places
  such figures at 75 % of the text width.
- **Reproduce exactly, or recompute — never redraw.** A figure traced or re-plotted by eye from a source
  is neither the source's evidence nor yours. Either place the extracted image unaltered (cropping and
  annotation overlays are fine when disclosed), or recompute the curve from the paper's published numbers
  and label it as computed here.
- **The caption credits the source at the point of use**: "Reproduced from [n], Fig. X" — or "Adapted
  from [n]" when cropped, recoloured or annotated — alongside the caption's normal explanatory line. The
  content keeps the evidence code it would carry as a claim ([D] for a research device's measurement, [S]
  for a simulation), because reproducing a figure does not upgrade its evidence.
- **Rights.** Quoting a figure with full citation in an internal decision document is normal scholarly
  practice. Public or commercial distribution is a different act: check the source's licence first (CC-BY
  preprints are safe; publisher-owned figures may need permission) and flag close calls per §10 rather
  than resolving them from recall.
- In a bilingual pair (§6), the same extracted image appears in both documents; only the caption is
  translated, and the "[n], Fig. X" credit is identical.

### 5. Citations

- **IEEE style, numbered, cited as `[n]` at the point of use**, alongside naming the source inline where
  that helps. Organisation/author, title, venue, date, URL, accessed date. One reference per line, single
  continuous numbering.
- Vendor pages, patents, filings and tender notices are primary sources here and are cited as such.
- **Every reference points at the original source, never at a local note or capture** *(rule added
  2026-09-14)*. A report is shared with readers who do not have the study folder, so an entry that reads
  "see `study/notes-x.md` §4" or "Captured: `study/sources/…`" is, to them, no source at all. Resolve the
  entry to what the note itself rested on — the paper (authors, title, venue, year, DOI), the datasheet
  (vendor, part, document number/revision, URL), the standard (body, document, clause), the filing
  (registry, document, date) — with its accessed date. If a note cannot be resolved to an original, the
  claim it supports is `[U]`, not a citation. The **body text carries no local paths either**: no
  `study/…` file names, no "the inventory is `study/parts.csv`" — what a reader needs from a working file
  goes into the report as a table or an appendix, and what does not is left out. The mapping from each
  reference to its captured copy, and the names of the scripts behind each computed figure, live in the
  study's notes and handoff (`research-method.md` §6), which is where a later session looks for them.
- An internal document may support a report only when the reader can actually obtain the cited original,
  for example from a stable shared location or a copy included with the delivery. Otherwise put the
  relevant evidence in the report itself and describe its provenance, or mark the claim `[U]`; a private
  note on one computer is never a reference.
- **Once a document has been circulated, append new references rather than renumbering.** Renumbering
  invalidates every note a reader has taken and breaks any translated mirror. Say in the reference preamble
  that later entries are appended.

**Cross-references — never hand-write a section or figure number.**

A number typed into prose is correct only until the document moves, and a long report always moves: a
section gets inserted, two figures swap order, an appendix arrives. The failure is silent and survives
proofreading, because "see §5" reads perfectly well while pointing at the wrong section.

So label the target and reference the label, and let the toolchain compute the number:

- give every numbered heading and every figure a stable, semantic label — `{#sec:mesh-scaling}`,
  `{#fig:voltage-loss-wall}` — derived from what it *is*, not from where it currently sits;
- cite it symbolically at the point of use, and let the LaTeX build resolve it (`\cref`), so section and
  figure numbers, and the table of contents, are all generated from one source of truth;
- **number figures in document-appearance order** — with labels this is automatic, which is the point;
- keep the labels identical across a bilingual pair (§6), so a reference resolves to the same target in
  both documents and the two can be diffed against each other.

Two consequences worth stating plainly. Numbering belongs to the *build*, not the *source*: markdown that
carries `## 5. Programmable meshes` has already lost the property this section is protecting. And an
unresolved reference must fail loudly — a build that emits `??` and exits zero is worse than one that
stops, so check the output for unresolved references before delivery (§8).

**Citations are live links in the produced PDF.** In the markdown, the `[n]` markers and the reference
list stay literal text — append-only numbering (above) is what keeps them stable enough to hand-write. In
the *build*, they become real citations: the LaTeX pass converts each marker to `\cite` against a
`thebibliography` generated from the reference list, so with `hyperref` loaded every `[n]` in the PDF
jumps to its entry, and the printed entry numbers are computed from list order rather than trusted from
the source. That gives the same guarantee cross-references already have: the build must **verify that the
computed numbering and the hand-written numbering agree** — entries contiguous from [1], every cited
number backed by an entry — and fail loudly on mismatch, not paper over it. An undefined citation in the
LaTeX log is a `??` by another name (§7, §8). One structural cost: the reference section must be a
contiguous list of entries, with any prose preamble placed before the entries, not between them.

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

**One pipeline for long-form reports: Markdown → `pandoc` → LaTeX → PDF.** Three roles, and keeping them
distinct is the whole point:

- **Markdown is the source of truth.** It is what you draft, edit, review and translate. It stays diffable,
  so a revision shows as a readable diff, and it carries no numbering of its own (see *Cross-references*
  in §5).
- **LaTeX is the final output format.** The `.tex` is a **build artefact** — generated, not hand-edited.
  Edit the markdown and rebuild. Keep the `.tex` beside the PDF so the typesetting can be inspected, and so
  a publisher or co-author who wants LaTeX has it.
- **The PDF is compiled from the LaTeX source**, with a Unicode engine (`lualatex` or `xelatex`), run
  **repeatedly until the references settle** — twice is the usual answer, not always enough. A single pass
  leaves unresolved references as `??` and will happily overwrite a good PDF with a broken one. After the
  second pass, check the log for `LaTeX Warning: Citation` and `undefined references` — an undefined
  citation renders as `[?]` and, like `??`, must fail the build rather than ship (§5).

Why LaTeX rather than a CSS print path: **automatic cross-referencing** (§5), equations that stay real text
rather than becoming images (§3), and a generated table of contents with page numbers. There is no second
route: a deliverable that is genuinely a web page is a different medium, outside this standard.

**A shared implementation ships with the standard**, in `pipeline/` beside this file: `build_tex.py`
(pandoc → `lualatex`, re-run until the `.aux` settles — twice is not always enough — then failing the build
on undefined citations, unresolved references and missing glyphs), `report.tex` (the pandoc template
carrying the house style) and `xref.py` (§5's symbolic cross-references). Run it from the report folder:
`python3 <method folder>/pipeline/build_tex.py "<report>.md" en|zh`. **Do not copy it into a report** —
that is how three reports ended up with three diverged pipelines. A report that needs extra preamble puts
it in `study/assets/preamble-local.tex`, which the shared template inputs at the end of its own preamble.

**Deliver the cited PDFs with the report.** Keep a `references/` folder beside the report PDF, shared by
an English/Chinese pair and updated with each revision. Copy, rather than move, each cited paper, patent,
datasheet or other document available as a PDF from `study/sources/` (or obtain it from its original source)
into that folder. Use readable filenames beginning with the report's reference number, followed by author
or issuing body, year and a short title, such as `03_Smith_2024_Mesh_Scaling.pdf`; the number makes the
file easy to match to `[3]`. Check that each file opens and is the cited version. For a cited item with no
obtainable or shareable PDF, keep its original URL or identifier in the bibliography and list the missing
copy and reason when handing over the report. Check redistribution terms before sharing restricted PDFs.

The page geometry, type scale, colour tokens and authoring conventions are specified in `{{STYLE_GUIDE}}`;
what follows is only what has to be true of the machine.

**Tools a report assumes.** These guidelines don't install anything — whoever runs the study is responsible
for having them present, and for checking rather than assuming:

| Need | Tool |
|---|---|
| Markdown → LaTeX | `pandoc`, with a template carrying the house style |
| LaTeX → PDF | `lualatex` (or `xelatex`), run until the `.aux` settles; `latexmk` if you prefer it to manage the passes |
| CJK in LaTeX | `luatexja-fontspec` with `lualatex`, or `xeCJK` with `xelatex` |
| Inspecting the produced PDF — page count, fonts, figures, glyph coverage | `pymupdf` |
| Figures | whatever generates them, emitting **PDF** for the build and **SVG** as the editable master (§4) |
| Reading source material — Office documents, layout-heavy PDFs | a Markdown converter and page-level PDF extraction |
| Fonts, installed locally | the report's body, heading, mono and CJK families |

Anything that shells out to a converter you have not confirmed is installed will fail at the worst possible
moment. Check first.

**Always inspect the generated PDF before calling it done** — page count, figure count, unresolved
references (`??`), and for Chinese output the CJK glyph count. Two failures are invisible unless looked
for: font fallback renders missing glyphs as blank boxes, and a LaTeX run that resolved nothing still
produces a plausible-looking PDF. Check the engine's log for missing characters as well as the page —
Unicode sub/superscripts and arrows are routinely absent from otherwise complete text faces, and a
formula like Si₃N₄ becomes tofu without a mapping.

Record the resulting baseline in the study's handoff notes so later drift is detectable.

Use the matching document skill for `pptx` / `docx` / `xlsx` deliverables rather than hand-rolling the file
— except where a companion document specifies its own build (a disclosure's `.docx` is built with pandoc,
`disclosure-writing.md` §11, so its markdown stays the source of truth) — and the applicable design system
or house style for anything branded. Convert source material rather than
guessing at it: markdown converters for text, page-level extraction for layout-heavy PDFs, and read scanned
or vector-outlined pages as images.

---

## Part V — Before and after delivery

### 8. Self-review before delivery

The characteristic failure here is not a missing source. It is **a claim in one section contradicted by a
fact already stated in another** — or by a correction the study itself made weeks earlier and the drafter
did not recall.

**Draft from the notes, not from memory of the notes.** A long study's notes accumulate corrections
*after* a fact is first learned, and the correction usually lands in a dated addendum near the end of the
file rather than beside the original claim. Working memory holds the first version. Before writing any
sentence that carries a number, a convention or a comparison, grep the notes for it and read the *latest*
section that mentions it. This is not hypothetical: one report reintroduced a convention error its own
notes had closed eight days before, which would have halved every aperture in its application section.

**Run the self-review as a fan-out, not as a read-through.** The checklist below is long, the document is
longer, and the drafter is the worst-placed reader of their own draft — they will re-read what they meant
rather than what they wrote. Give each Part (or group of Parts) to its own sub-agent, briefed to check the
draft *against the notes files and the deciding-quantity scripts* and to **report only discrepancies**,
quoting the draft's sentence against what the source actually says. Launch them concurrently; the work is
genuinely independent, which drafting is not.

- **Do not fan out the drafting itself.** A report is one cross-linked argument, and splitting it across
  writers causes the contradiction failure above rather than preventing it. The main thread drafts; the
  agents check.
- **Verify every finding yourself before acting on it.** Sub-agents mis-measure. Re-run the arithmetic,
  re-read the cited notes section, and only then edit — several reported "defects" have turned out to be
  the reporter's own error, and a few have turned out to be the checker's grep being wrong where the
  agent's reading was right.
- **A confirmed contradiction propagates.** Fixing the body and leaving the executive summary saying the
  old thing is a half-fix; §8's first checkbox exists for exactly that.

On one 42-page report this pass returned 44 real defects that the drafter had read past, including two
overstatements built by comparing extremes, an evidence-code inflation on the document's most load-bearing
number, and a figure caption contradicted by that figure's own computed output.

Before delivering, check that:

- [ ] no claim contradicts something the document already establishes elsewhere — read the summary against
      the body, and any claimed advantage against the competitive analysis;
- [ ] every strong claim is as narrow as its evidence;
- [ ] every substantive claim and hard figure carries an evidence code (`research-method.md` §7), none left
      bare and none inflated — check `[C]` posing as `[P]`, and `[D]` or `[S]` posing as `[M]`;
- [ ] the legend for those codes is reproduced near the top of the document, in both language versions;
- [ ] the words *only*, *nobody*, *every*, *first*, *the one thing* have each been re-read against what the
      evidence actually supports (`research-method.md` §8);
- [ ] every internal cross-reference still resolves after editing — no `??` in the built PDF, and no
      section or figure number hand-written into the source (§5);
- [ ] citations in the built PDF are live links — the build reported no undefined citations, and a
      spot-check of `[n]` markers jumps to the right reference entries (§5);
- [ ] every figure reproduced from a reference work credits it in the caption — "Reproduced from [n],
      Fig. X" — and its licence has been checked before any public distribution (§4);
- [ ] every price carries a currency and a sourced/estimate label, and every cost figure reconciles against
      the governing budget or funding model — or says that it does not;
- [ ] every figure has a caption, a source line, and is legible in the rendered PDF;
- [ ] every computed number, table and figure is traceable to the script that produced it — the script is
      in the study folder and named in the handoff notes, and the report's caption says what was computed
      from which cited inputs, **without a local path**;
- [ ] no reference entry and no body sentence points at a local file — no `study/…`, no "see notes" — and
      every entry that once did has been resolved to its original source (§5);
- [ ] `references/` beside the report contains readable, clearly named copies of every cited PDF that can
      be shared; each matches its bibliography number and version, and any missing copies are disclosed (§7);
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
