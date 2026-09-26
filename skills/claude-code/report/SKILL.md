---
name: report
description: Write or revise a research report — establish viewpoint and byline, check evidence, draft in Markdown, build and review the PDF
argument-hint: [study folder or report]
disable-model-invocation: true
---

<!-- The two paths below are set at install time (see install.md in the method repo), or by hand. The `{{STYLE_GUIDE}}` token further
     down is NOT a path — it is the name of a hole in report-writing.md. Leave it as it is. -->

**Method folder:** `__METHOD_DIR__`
**Default style guide:** `__STYLE_GUIDE__`

I want a study written up as a report, or an existing report revised.

**First, read `report-writing.md` in the method folder above, in full**, plus `research-method.md` §7 in
the same folder for the evidence codes — don't invent labels. That document leaves `{{STYLE_GUIDE}}`
unbound: use the default guide above unless this report calls for another. Read the selected guide
before drafting or producing any PDF. Do not infer viewpoint or authorship from the guide.

Study or report: $ARGUMENTS — if that's empty, ask me which one.

Then:

1. **Run the entry condition** at the top of `report-writing.md` against the study folder *before drafting*.
   Working material lives under `study/`; the root holds the README, HANDOFF, project guidance and deliverables.
   Tell me which of the five items hold, which don't, and which branch you're taking. Don't proceed silently.
   If there's no evidence base to write up, say so and stop — that's `/research`, not this.
2. **§1–§5 — draft in markdown, which is the source of truth.** Confirm the report viewpoint and
   intended reader from the commission or study README; ask if either is unclear and affects the report.
   For a new report, use author information supplied for this report; if missing, ask for
   name(s), affiliation(s) if any, or an explicit choice of no byline before drafting. For a
   revision, preserve the existing byline unless changed or unclear. One section per sub-question; lead
   with the answer, and give every figure and number its evidence code and citation. Reproduce the code
   legend near the top. **Never hand-write a section or figure number** — label the target and reference
   the label, per
   §5 *Cross-references*. One exception: the build renders `#` part dividers unnumbered, so a multi-part
   report writes `Part I:`, `Part II:` into the part titles themselves — in the text and therefore the TOC (§1).
   **Every reference points at the original source** — paper, datasheet, standard, filing — never at a
   study note or a captured file, and the body carries no `study/…` paths: readers of the PDF do not have
   the folder (§5). Resolve notes-backed citations before the build, not after.
3. **§6 — the Chinese mirror**, if this deliverable needs one: a direct faithful translation verified by
   reading it against the English section by section, with identical evidence codes and identical labels.
4. **§7 — produce the PDF via LaTeX**: run the shared build — from the report folder,
   `python3 <method folder>/pipeline/build_tex.py "<report>.md" <en|zh>`. Do NOT copy the pipeline into
   the report folder; report-specific preamble, if any, goes in `study/assets/preamble-local.tex`. The
   `.tex` is a build artefact, kept beside the PDF but never hand-edited — fix the markdown and rebuild. Then inspect
   the result — pages, figures, fonts, CJK glyph count, and **no unresolved `??` references** — before
   claiming it's done. Beside the report, compile cited, shareable PDFs into `references/`; name copies by
   reference number, author or issuer, year and short title, and check each against its citation (§7).
5. **§8 — run the self-review as a fan-out**, one sub-agent per Part group, each briefed to check the
   draft against the notes and the relevant calculation scripts and to report only discrepancies. Launch them
   concurrently; don't fan out the drafting itself. Verify each finding yourself before acting on it. Then
   report the checklist to me item by item. Contradictions are substantive errors, not wording problems.
6. **§9 — if this is a revision**, keep the original filename date, increment `Rev n` on the cover, append
   references rather than renumbering, and update the folder's handoff notes.
7. **§10 — cautions**: flag genuinely close freedom-to-operate, compliance or investment calls for the
   qualified professional rather than answering them from recall, and date every fact that can go stale.
