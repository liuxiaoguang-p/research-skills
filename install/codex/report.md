---
description: Write up or revise a research report to the house standard — check the entry condition, draft, produce the PDF, self-review
argument-hint: [study folder or report]
---

<!-- TWO MACHINE-SPECIFIC LINES: the two folder paths below. Edit them, change nothing else. -->

**Method folder:** `~/Coding/research-standard/`
**Style-guide folder:** `~/Nutstore Files/Business/_ZORYX/templates/`

I want a study written up as a report, or an existing report revised.

**First, read `report-writing.md` in the method folder above, in full**, plus `research-method.md` §7 in
the same folder for the evidence codes — don't invent labels. Read `zoryx-report-style-guide.md` from the
style-guide folder before producing any PDF.

Study or report: $ARGUMENTS — if that's empty, ask me which one.

Then:

1. **Run the entry condition** at the top of `report-writing.md` against the study folder *before drafting*.
   Tell me which of the five items hold, which don't, and which branch you're taking. Don't proceed silently.
   If there's no evidence base to write up, say so and stop — that's `/prompts:research`, not this.
2. **§1–§5 — draft.** One section per sub-question, lead with the answer, every figure and number carrying its
   evidence code and citation. Reproduce the code legend near the top.
3. **§6 — the Chinese mirror**, if this deliverable needs one: a direct faithful translation verified by
   reading it against the English section by section, with identical evidence codes.
4. **§7 — produce the PDF** through pandoc → weasyprint, and inspect the result — pages, figures, fonts, CJK
   glyph count — before claiming it's done.
5. **§8 — run the self-review checklist** and report the result to me item by item. Contradictions are
   substantive errors, not wording problems.
6. **§9 — if this is a revision**, keep the original filename date, increment `Rev n` on the cover, append
   references rather than renumbering, and update the folder's handoff notes.
