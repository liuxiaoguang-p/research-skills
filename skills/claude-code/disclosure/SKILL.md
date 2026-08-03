---
name: disclosure
description: Write up a patent disclosure (技术交底书) from a study — check the invention is worked out, draft the English source, mirror it in Chinese, build the docx pair
argument-hint: [study folder or invention]
disable-model-invocation: true
---

<!-- The path below is set at install time (see install.md in the method repo), or by hand. -->

**Method folder:** `__METHOD_DIR__`

A study has produced an invention worth filing, and I want the technical disclosure written up for the
patent agent.

**First, read `disclosure-writing.md` in the method folder above, in full.** It carries the disclosure
form itself — structure, headings in both languages, and what each section must do — so don't improvise
the form or fetch a template.

Invention or study folder: $ARGUMENTS — if that's empty, ask me which one.

Then:

1. **Run the entry condition** *before drafting*: the study folder, the captured prior art, a concretely
   worked-out solution, and the inventor/contact details — **ask me for the inventors and technical
   contact; never infer or invent them.** Tell me which items hold and which don't. If the solution only
   exists as an intended effect, say so and stop — that's study work, not drafting.
2. **Draft the English source** per Part II — the form's own numbering written literally, prior art
   described so the agent needs no originals, the solution as mechanism not effects, at least one figure
   referenced from the text, effects argued feature by feature. Ask me about any trade-secret carve-outs
   (§3) before finalising form 2.2.
3. **The Chinese mirror** per §10 — the form's own Chinese headings, one term mapping used mechanically
   across the pair, verified by reading it against the English section by section.
4. **§11 — build the `.docx` pair** with pandoc from the idea-folder root, figures embedded as
   print-resolution PNG, then inspect the built files — sections, figures, CJK — before claiming done.
5. **§12 — run the self-review checklist** and report the result to me item by item.
6. **§13 — confidentiality**: the pair stays in the study folder; nothing is published or pasted into
   external tools before filing.
