# Example print style — long-form reports (PDF)

The visual form of a report built with the shipped pipeline: palette, type, page geometry, components,
authoring conventions, build and QA. This file is the **default binding** for the `{{STYLE_GUIDE}}` hole
in `report-writing.md` — the install points the `report` skill here unless you name a house guide of your
own (§8). It is deliberately unbranded: no organisation identity, an open Latin family, a generic
palette. (The one non-open dependency is the CJK face — see §3.)

This guide documents what `pipeline/report.tex` implements — the two are one design, and the template is
the authority when they disagree. It governs **form** only; its companions govern the rest:
`research-method.md` (the study) and `report-writing.md` (the write-up).

---

## 1. What this is & when to use it

- **Medium:** printed / PDF, A4, long-form (10–40 pp), footnoted and cited, often bilingual EN + ZH.
- **Use for:** technical dossiers, market and competitive analyses, research reports — anything produced
  by the `report` skill.
- **Toolchain:** Markdown → `pandoc` → LaTeX → `lualatex`, via `pipeline/build_tex.py` (§7). One route,
  no HTML path.

## 2. Palette

Literal hex, defined once in `pipeline/report.tex`:

| Role | Name | Hex |
|---|---|---|
| Primary — section rules, subsection headings, cover top rule | slate | `#3A5C78` |
| Heading ink — part/section text, caption labels, cover title | ink | `#294356` |
| Accent — cover bottom rule | copper | `#C79A6A` |
| Body text | body | `#1C2733` |
| Muted — subtitles, minor labels, captions, footer | muted | `#5B6B7A` |
| Table rules | rule | `#CFD6DF` |
| Fill — defined but currently unused; reserved for `preamble-local.tex` | fill | `#E9EEF3` |

## 3. Typography

**Families (roles):**

- **Headings, tables, footer →** IBM Plex **Sans**
- **Body →** IBM Plex **Serif** — serif for long-form print readability
- **Code, file names, identifiers →** IBM Plex **Mono** (scaled 0.86)
- **CJK →** Microsoft YaHei, loaded via `luatexja-fontspec` for the ZH build only. This is the one
  family here that is not open-licensed — it is hard-named in `pipeline/report.tex` and commonly
  present; a machine without it fails the ZH build loudly, and can substitute an open CJK family
  (e.g. Noto Sans CJK SC) via `preamble-local.tex`.

All are installed locally — IBM Plex is an open family; the font *names* live in this guide and in
`pipeline/report.tex`, which `install.md`'s per-skill requirements table defers to.

**Print type scale**, as `report.tex` sets it:

| Role | Markdown source | Size | Colour |
|---|---|---|---|
| Cover title | YAML `title` | 24 pt | ink |
| Cover subtitle | YAML `subtitle` | 12.5 pt | muted |
| Cover author / date | YAML `author` / `date` | 10 pt | muted |
| Part divider | `#` heading | 19 pt | ink |
| Section (numbered *N.*) | `##` heading | 14 pt | ink, 2 pt slate rule beneath |
| Subsection (*N.M*) | `###` heading | 11.5 pt | slate |
| Minor label (unnumbered) | `####` heading | 10.5 pt | muted |
| **Body** | prose | **11 pt**, line spread 1.10, 6 pt paragraph gap, no indent | body |
| Table | pipe table | 8.1 pt Sans, row stretch 1.18 | body |
| Caption | figure/table caption | footnotesize, label bold ink, text muted |
| Footer | generated | 8 pt Sans, centred `page / total` | muted |

Evidence codes (`[P]`, `[M]`, …) are content, not styling: set them in the body face, never as code
spans. `research-method.md` §7 defines them; this guide deliberately does not restate them.

## 4. Page & layout

- **A4; margins 1.3 in top, 1 in sides and bottom** — the extra headroom carries the headings.
- **Cover** on its own page, generated from the YAML frontmatter: a 6 pt slate rule above the title, a
  2 pt copper rule below the block.
- **Table of contents** on its own page, generated — parts and numbered sections, with page numbers.
- **Each part starts a fresh page**; sections flow within their part.
- **Footer:** centred `n / total` on every page.

## 5. Components

- **Headings.** Parts unnumbered (write the ordinal in the title: `# Part I — …`); sections numbered
  continuously across the document; subsections *N.M*. Numbering belongs to the build — never typed.
- **Tables.** Compact sans at 8.1 pt, hairline rules in the rule colour, generous row stretch. This
  density keeps 4–6-column comparison matrices inside the margins.
- **Figures.** Placed exactly where written (`[H]`), numbered continuously, captions as
  `Fig. N – caption` (ZH: `图 N – …`). Reproduced extracts (`repro-*.png`) are placed at 75 % of the
  text width by the build.
- **Equations** numbered continuously; selectable text, never images (`report-writing.md` §3).
- **Cross-reference wording** is generated: `\cref` renders `§N` for sections, `Fig. N` / `图 N`,
  `Eq. N` / `式 N`.
- **Code / mono** for file names, part numbers, patent numbers, process names.

## 6. Authoring conventions (markdown source)

- **Cover ← YAML frontmatter**, with the revision stamp in `date` (`report-writing.md` §9):

  ```yaml
  ---
  title: "…"
  subtitle: "…"
  author: "…"
  date: "Rev n · YYYY-MM-DD"
  ---
  ```

- **No hand-written numbers, anywhere.** Sections, figures and equations are numbered by the build;
  label targets (`{#sec:cost-model}`, `{#fig:breakeven}`) and cite them (`[@sec:cost-model]`), per
  `report-writing.md` §5.
- **No hand-maintained TOC** — the build generates it and strips any `## Table of contents` it finds.
- **Figure captions carry no `Figure N.` prefix** — the build stamps the label; write the caption text
  and source line only.
- **Citations** stay literal `[n]` markers over a contiguous reference list; the build turns them into
  live links and verifies the numbering (`report-writing.md` §5).
- **Glyph cautions:** common Unicode sub/superscripts are mapped (Si₃N₄ renders), but the Plex faces
  carry no geometric shapes or dingbats — avoid `▲ ★ ◆` rather than importing a font for them. The
  build's missing-glyph check fails on anything absent.
- **Filenames:** `YYYY.MMDD <Title> (EN).md` / `(ZH).md`; a revision keeps its date and increments
  `Rev n` on the cover.

## 7. Build & QA

From the report folder:

```bash
python3 <method folder>/pipeline/build_tex.py "<report> (EN).md" en
python3 <method folder>/pipeline/build_tex.py "<report> (ZH).md" zh
```

The build re-runs `lualatex` until the references settle and **fails loudly** on unresolved references,
undefined citations and missing glyphs. It is never copied into a report folder; a report that needs
extra preamble puts it in `study/assets/preamble-local.tex`, which the template inputs last (luatexja
character-range 21 is reserved for it).

QA the produced PDF with `pymupdf`: page count, fonts (`page.get_fonts()` — the Plex faces, plus YaHei
in ZH), figures present, CJK glyph count for Chinese output. Record the baseline in the study's handoff
notes (`report-writing.md` §7).

## 8. Rebranding

This style is the default, not a requirement. To carry your own house form:

- **Write your own style guide** — this file's structure is a reasonable skeleton — and keep it wherever
  your branded material lives, outside this repository.
- **Implement it** either as `study/assets/preamble-local.tex` overrides for a one-off report, or as a
  forked copy of `pipeline/report.tex` kept with your branded assets as a house-wide layer — never
  inside a report folder; the no-copies rule of `report-writing.md` §7 exists so report builds can't
  drift apart.
- **Bind it at install:** name your guide when `install.md` asks, and the `report` skill will read yours
  instead of this file. The method documents never name a style — that is the point of the
  `{{STYLE_GUIDE}}` hole.
