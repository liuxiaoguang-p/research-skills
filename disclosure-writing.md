# Disclosure writing — how to turn an invention into a patent disclosure

How an idea that came out of a study becomes a technical disclosure (技术交底书) a patent agent can draft
from: what the document must do, its fixed structure, the bilingual pair, production as `.docx`, and what to
check before handing it over. Written for technical disclosures generally — not for one organisation's
house practice.

Its companions cover the work that precedes this: `research-method.md` for running the study that surfaced
the invention, `report-writing.md` for writing the study up as a report. A disclosure is neither — it is a
brief to a patent agent, whose structure follows the standard Chinese disclosure form, and this document
carries that form so you never need the original template to hand.

These are general rules. They are written to outlast any particular filing.

---

## Before you draft — the entry condition

A disclosure is written when a study has produced an invention worth filing, not to find out whether it
has. Verify before drafting:

- [ ] the invention is named, and lives in an identifiable study folder (`research-method.md` §2) — the
      disclosure is a deliverable of that folder and stays in it;
- [ ] the prior art the invention improves on is captured in `study/sources/` with citations that resolve —
      the disclosure must describe it well enough that the agent never needs the originals (§5);
- [ ] the technical solution is worked out concretely — mechanism, structure or flow, not just the effect it
      achieves. If the deciding quantities exist only as intentions, that is `research-method.md` §9 work,
      not drafting;
- [ ] the inventor list and the technical contact's name, phone and e-mail have been supplied by the person
      commissioning the disclosure. **Never infer or invent these** — inventorship is a legal determination,
      and a wrong name on a filing is not a typo.

A failed check is a reason to go back to the study, not to smooth over the gap in prose.

---

## Part I — What a disclosure is

### 1. Write for the patent agent, not a peer

The reader is a patent agent: skilled at drafting claims, **not a domain expert**. The document fails if the
agent cannot follow it unaided.

- **The background and the detailed solution must be complete and self-contained** — full sentences, no
  leaps that assume the reader has watched the field. These two sections carry the whole burden of
  understanding; write them the most carefully.
- **One thing, one name.** Call the same component, signal or step by the same term throughout. Two names
  for one thing reads to the agent as two things.
- **Every abbreviation gets its full English expansion, and — in the Chinese version — a Chinese
  translation.** Collect them, with the key terms of the invention, in a definitions list in the front
  matter (§4).
- When the agent comes back with questions, answer them properly and supply requested material promptly —
  the filing quality is set by this loop, not just by the first draft.

### 2. A patent is a technical solution

A patent protects *how*, not *what for*. The single most common defect in a disclosure is describing
functions and effects where the solution should be.

- **State how the purpose is achieved**: the mechanism, the structure, the sequence of operations, and the
  technical principle behind them. "The system reduces latency" is an effect; the solution is whatever
  arrangement produces it.
- **Disclose sufficiently**: the test is that a person skilled in the art can implement the invention from
  the disclosure **without inventive effort of their own**. What you withhold, the patent does not protect.
- **Software, business-process and communication-method inventions need the hardware platform described**,
  not only flowcharts — what runs where, on what, talking to what.

### 3. Trade secrets — what to hold back, and how

Full disclosure and competitive secrecy pull against each other, and the resolution is explicit, never
silent:

- Where a detail should stay a trade secret, **tell the agent so** — the agent drafts around it
  deliberately.
- Acceptable techniques: omit the detail and flag the omission, or give an alternative implementation that
  achieves the same result. Silent vagueness is not acceptable — it reads as insufficient disclosure and
  weakens the filing.

---

## Part II — The form, section by section

The disclosure follows the standard form. Its numbering is part of the form, so — unlike a report
(`report-writing.md` §5) — **the section numbers below are written literally into the document**; the
structure is fixed and does not move. Headings in the English version translate the form; the Chinese
version uses the form's own headings:

| English version | Chinese version |
|---|---|
| Technical Disclosure | 技术交底书 |
| Title of invention | 交底书名称（发明名称） |
| Inventors | 发明人 |
| Technical contact / phone / e-mail | 技术联系人 / 电话 / E-mail |
| Abbreviations and key terms | 缩略语和关键术语定义 |
| 1 Background and prior art | 1 相关技术背景与现有技术 |
| 1.1 Background | 1.1 背景技术 |
| 1.2 Prior art 1 — 1.2.1 Technical solution, 1.2.2 Drawbacks | 1.2 现有技术一 — 1.2.1 技术方案，1.2.2 缺点 |
| 2 The invention in detail | 2 本发明技术方案的详细阐述 |
| 2.1 Technical problems to be solved | 2.1 所要解决的技术问题 |
| 2.2 Complete technical solution — 2.2.1 Text, 2.2.2 Figures | 2.2 完整技术方案 — 2.2.1 技术方案文字部分，2.2.2 附图部分 |
| 2.3 Beneficial effects | 2.3 有益效果 |
| 3 Alternative implementations | 3 替代方案 |
| 4 Key technical points and what to protect | 4 技术关键点和欲保护点 |
| Attachment: references | 附件：参考文献 |

### 4. Front matter

Title of the invention; the inventor list; the technical contact with phone and e-mail — all supplied per
the entry condition, none invented. Then the abbreviations-and-key-terms list (§1). Keep the title a
technical name for the solution, not a slogan for its benefit.

### 5. Background and prior art (form §1)

- **1.1 Background** introduces the technical field and whatever context the agent needs to understand the
  invention — no more.
- **One subsection per piece of prior art** (1.2, 1.3, …), and only prior art **whose drawbacks the
  invention actually solves** — this section is the set-up for form 2.1, not a literature review.
- Each prior-art *technical solution* is described **fully enough that the agent need not read the
  original** — with figures where the original turns on one, reproduced per `report-writing.md` §4. Cite
  the source — patent number, paper, book — with the relevant locus, and list it in the attachment (§9).
- Each *drawbacks* subsection states the specific technical shortcomings — these become, one for one, the
  problems of form 2.1.

Evidence codes (`research-method.md` §7) stay in the study notes: the disclosure is an outward-facing form
and carries citations, not codes. The discipline behind them still applies — a prior-art characterisation
the source does not support is a defect the examiner will find.

### 6. The invention in detail (form §2)

**This is the most important part of the filing. Detail is not optional.**

- **2.1 Technical problems** — one per prior-art drawback from §5, stated positively ("how to achieve X
  under constraint Y"), covering all of them. Problems are **objective technical shortcomings**, not
  subjective preferences — "the operator finds it tedious" is not a technical problem; "the procedure
  requires n manual alignment steps, each introducing error ε" is.
- **2.2.1 The complete solution, in text** — how the purpose is achieved and by what principle (§2), walked
  through against the figures: every figure referenced from the text, every step of a flow and every block
  of a diagram explained. Number figures Fig. 1, Fig. 2, … in order of first reference.
- **2.2.2 Figures** — **at least one**: flowchart, block diagram, circuit, timing diagram or structural
  drawing, whichever carries the solution. Formal patent drawings are black-ink line art; colour is
  acceptable in the disclosure only as an aid to the agent's understanding, so prefer line-art figures that
  can survive the conversion. Generate them by script kept in `study/assets/` (`report-writing.md` §4), and
  emit PNG at print-resolution for embedding (§11).
- **2.3 Beneficial effects** — **argued from the technical features, not asserted**: feature → mechanism →
  effect, each effect answering a problem in 2.1. A measured or computed number with its basis is worth a
  paragraph of adjectives; take the numbers from the study's scripts, not from memory.

### 7. Alternative implementations (form §3)

Other ways of achieving the same inventive purpose — a different topology, a software realisation of a
hardware step, a substitute material or algorithm. **Each alternative widens the claims and blocks a
design-around**, so list every variant the study actually considered, even briefly. If there are genuinely
none, say so rather than leaving the section empty.

### 8. Key points to protect (form §4)

The short list of technical features that produce the beneficial effects — **ranked, most important
first**. This is the agent's guide to claim structure; a buried key point becomes a dependent claim or no
claim at all.

### 9. Attachment: references

The sources cited in §5 and anywhere else — patents, papers, standards — one per line, numbered, in the
IEEE style of `report-writing.md` §5. Every source listed here is captured in `study/sources/`.

---

## Part III — Languages and production

### 10. The bilingual pair

The disclosure is produced as **an English source and a Chinese mirror**. English is where it is drafted,
reviewed and kept consistent with the study; the Chinese version is what the agent receives, in the form's
own headings (§ table above).

The mirror discipline of `report-writing.md` §6 applies whole: same structure, same figures, same numbers,
same reference sequence, verified by reading the two against each other section by section. Two additions
specific to this genre:

- **terminology is the load-bearing translation** — build the EN↔ZH term mapping once, in the front-matter
  definitions list, and use it mechanically everywhere (§1's one-thing-one-name rule applies across the
  pair, not just within each document);
- figure callouts and labels match across the pair; only captions and annotation text are translated.

### 11. Production — markdown → `.docx`

**Markdown is the source of truth; the deliverable is a `.docx` pair**, because that is what patent agents
work in — they comment, edit and return the file.

- One markdown file per language at the idea-folder root, named like the other deliverables
  (`research-method.md` §2): `YYYY.MMDD <Title> disclosure (EN).md` / `(ZH).md`, with the `.docx` built
  beside each.
- Build with pandoc, run from the folder root so relative figure paths resolve:
  `pandoc "<file>.md" -o "<file>.docx"`. No office suite is needed for the build.
- Figures embed as **PNG sized by the pixel rule** of `report-writing.md` §4 — required width in pixels =
  300 × final placed width in inches. The SVG master stays in `study/assets/` with the generating script.
- **Inspect the built `.docx` before calling it done**: every section of the form present, every figure
  actually embedded and legible, CJK text intact in the Chinese file, no markdown syntax leaking through.
  Open it or extract its text — do not trust a clean pandoc exit.
- The `.docx` is a build artefact until the agent touches it. **Once the agent returns an edited copy, that
  copy is the live document** — merge their changes back into the markdown before regenerating, or stop
  regenerating and edit the `.docx` directly; never overwrite their edits from a stale source.

---

## Part IV — Before and after hand-over

### 12. Self-review before hand-over

- [ ] the sufficiency test (§2): could a person skilled in the art implement the solution from
      form 2.2 alone, without inventive effort and without reading anything in `study/sources/`?
      And could the patent agent — not a domain expert — follow it unaided (§1)?
- [ ] the solution is stated as mechanism and structure, not as functions and effects (§2);
- [ ] one name per thing, throughout, in both languages (§1, §10);
- [ ] every abbreviation expanded in the definitions list — full English, plus Chinese in the ZH version;
- [ ] drawbacks (1.2.2 …), problems (2.1) and effects (2.3) form a closed loop — every drawback answered,
      every effect traceable to a feature;
- [ ] at least one figure, every figure referenced and fully described in the text, numbered in reference
      order;
- [ ] alternatives listed, or their absence stated (§7); key points ranked (§8);
- [ ] every prior-art source cited, listed in the attachment, and captured in `study/sources/`;
- [ ] inventors and contact details are exactly what the commissioning person supplied;
- [ ] trade-secret carve-outs are flagged to the agent, not silently omitted (§3);
- [ ] the Chinese mirror has been read against the English section by section — same structure, same
      figures, same numbers, same references.

### 13. Cautions

- **Confidentiality is absolute until filing.** Any public disclosure — a paper, a talk, a product page, a
  synced folder with the wrong sharing setting — can destroy novelty. The disclosure pair stays inside the
  study folder; it is not published, not circulated beyond the inventors and the agent, and not pasted into
  external tools.
- **This process does not judge patentability.** Novelty, inventive step and freedom-to-operate are the
  agent's and counsel's call; the disclosure's job is to give them everything they need to make it.
- The study's evidence discipline still stands behind every claim made here: if the disclosure asserts a
  number, the study folder holds the script or source that produced it.
