#!/usr/bin/env python3
"""
Cross-reference resolver for house-standard reports.

Cross-references are written symbolically in the markdown so that no section,
figure or equation number is ever hand-written (report-writing.md §5):

    heading   ## Topology generation {#sec:topology}
    figure    ![caption](path){#fig:architecture}
    equation  a raw-LaTeX equation environment carrying \\label{eq:spec}
    citation  [@sec:topology]  [@fig:architecture]  [@eq:spec]

The LaTeX build emits \\label{} / \\cref{} and lets LaTeX do the numbering.
build_map() is retained because it validates every label and is what the
__main__ block prints, which is the quickest way to audit the numbering.

Numbering rules, matching the house style:
  * `#`   = Part divider (or Appendix); not numbered, not counted as a section.
  * `##`  = numbered section, counting 1..N across the whole document, but
            restarting as A, B, ... once an Appendix part has begun.
  * `###` = numbered subsection N.M under the current section.
  * figures and equations each numbered 1..N in document-appearance order.
"""

import re

H_RE   = re.compile(r"^(#{1,3})\s+(.*?)\s*(?:\{#((?:sec|app):[A-Za-z0-9\-]+)\})?\s*$", re.M)
FIG_RE = re.compile(r"!\[(.*?)\]\((.*?)\)\{#(fig:[A-Za-z0-9\-]+)\}", re.S)
EQ_RE  = re.compile(r"\\label\{(eq:[A-Za-z0-9\-]+)\}")
REF_RE = re.compile(r"\[@((?:sec|app|fig|eq):[A-Za-z0-9\-]+)\]")


def build_map(md):
    """Return {label: display-number} for every labelled heading and figure.

    Only *labelled* headings are numbered — unlabelled front and back matter
    (Executive summary, Evidence codes, Table of contents, References) is
    deliberately outside the scheme, exactly as in the source document.
    """
    numbers = {}
    sec = sub = 0
    in_appendix = False
    app_letter = ord("A") - 1

    for m in H_RE.finditer(md):
        level, title, label = len(m.group(1)), m.group(2), m.group(3)
        if level == 1:
            if re.match(r"\s*(Appendix|附录)", title):
                in_appendix = True
                app_letter += 1
                sub = 0
                if label:
                    numbers[label] = chr(app_letter)
            continue
        if not label:
            continue
        if in_appendix:
            # inside an appendix the h2 headings ARE the subsections: A.1, A.2, …
            sub += 1
            numbers[label] = f"{chr(app_letter)}.{sub}"
            continue
        if level == 2:
            sec += 1
            sub = 0
            numbers[label] = str(sec)
        else:
            sub += 1
            numbers[label] = f"{sec}.{sub}"

    for i, m in enumerate(FIG_RE.finditer(md), start=1):
        numbers[m.group(3)] = str(i)
    for i, m in enumerate(EQ_RE.finditer(md), start=1):
        numbers[m.group(1)] = f"({i})"
    return numbers


def resolve_for_latex(md):
    """Rewrite refs to \\cref and leave numbering to LaTeX. Used by build_tex.py."""
    # every label must parse; note a duplicate label silently overwrites the
    # earlier one here — LaTeX itself warns on the multiply-defined \label
    numbers = build_map(md)
    missing = sorted({m.group(1) for m in REF_RE.finditer(md)} - set(numbers))
    if missing:
        raise SystemExit(f"xref: undefined cross-reference(s): {missing}")

    md = REF_RE.sub(lambda m: f"\\cref{{{m.group(1)}}}", md)

    # pandoc turns {#sec:x} on a heading into \label{sec:x} by itself, and
    # {#fig:x} on an image into a labelled figure environment, so both stay.
    return md


if __name__ == "__main__":
    import sys
    src = open(sys.argv[1], encoding="utf-8").read()
    for k, v in build_map(src).items():
        print(f"{v:>6}  {k}")
