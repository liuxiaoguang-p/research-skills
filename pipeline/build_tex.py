#!/usr/bin/env python3
"""
LaTeX build path: Markdown -> pandoc -> .tex -> lualatex -> PDF.

**This is the report build.** Per report-writing.md §7: markdown is the source of
truth, LaTeX is the final output format, and the PDF is compiled from the LaTeX.
The .tex is a build artefact -- kept beside the PDF so the typesetting can be
inspected, never hand-edited. What this path buys:

  * real cross-references — \\cref resolves \\S, figure and equation numbers, so
    renumbering is automatic (this is the whole reason the path exists);
  * native math, so no lualatex->SVG round-trip for display equations and no
    Unicode rewriting for inline ones;
  * a generated table of contents with page numbers;
  * live citation links — [n] markers become \\cite against a generated
    thebibliography, verified against the hand numbering.

Costs: figures must be PDF not SVG, and the .tex is a build artefact — the
markdown remains the editable source.

This is the canonical copy, shared by every report folder — do not copy it into
a report. A report that needs extra preamble (font ranges, glyph handling) puts
it in its own study/assets/preamble-local.tex, which the shared template inputs
at the end of the preamble when it exists.

Usage:  python3 <method folder>/pipeline/build_tex.py "…(EN).md" en
        run from the report folder; the .md path is resolved against the
        current directory and the outputs land beside it.
"""

import os
import re
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import xref

HERE = os.path.dirname(os.path.abspath(__file__))    # the shared pipeline dir


def preprocess(md):
    # EN and ZH need no separate handling here: the headings are matched
    # bilingually (Table of contents|目录, Appendix|附录) throughout.
    md = xref.resolve_for_latex(md)

    # figures: the SVGs are the editable masters; LaTeX takes the PDF beside them
    md = md.replace(".svg)", ".pdf)")

    # drop the hand-maintained TOC; LaTeX generates its own with page numbers
    md = re.sub(r"^## (?:Table of contents|目录).*?\n(?=^# )", "", md,
                flags=re.M | re.S)

    lines = md.split("\n")
    out, in_app, seen_app = [], False, False
    for ln in lines:
        m = re.match(r"^(#{1,3})\s+(.*)$", ln)
        if not m:
            out.append(ln)
            continue
        hashes, rest = m.group(1), m.group(2)
        has_label = bool(re.search(r"\{#(?:sec|app):", rest))

        if hashes == "#":
            # {.newpage} is a legacy attribute from an earlier build; parts
            # break the page anyway (the \clearpage below), and left in place
            # it makes the part numbered
            rest = re.sub(r"\s*\{\.newpage\}\s*$", "", rest)
            if re.match(r"\s*(Appendix|附录)", rest):
                # \appendix switches numbering to A, B, …; the appendix heading
                # itself becomes a numbered section and its children demote.
                if not seen_app:
                    out.append("\n```{=latex}\n\\appendix\n```\n")
                    seen_app = True
                in_app = True
                # Start it on a fresh page, as the part dividers do. Without
                # this the appendix title can end up orphaned at the foot of the
                # last reference page, and its TOC entry then disagrees with its
                # bookmark by one page.
                out.append("\n```{=latex}\n\\clearpage\n```\n")
                out.append(f"## {rest}")
                continue
            in_app = False
            # Part dividers are unnumbered and start a page
            out.append("\n```{=latex}\n\\clearpage\n```\n")
            out.append(f"# {rest} {{-}}" if "{" not in rest else f"# {rest}")
            continue

        if in_app:
            hashes = "#" * (len(hashes) + 1)      # demote inside the appendix
        if not has_label:
            rest = rest.rstrip()
            rest = rest + " {-}" if "{" not in rest else rest.replace("}", " -}", 1)
        out.append(f"{hashes} {rest}")
    return "\n".join(out)


# the references heading may sit at any level (part, chapter or section,
# starred or not) and may carry both languages in one title. pandoc may wrap
# it as \hypertarget{...}{%\n\section*{...}...} — match from the wrapper so the
# split lands before it, not inside its second argument.
BIB_HEAD_RE = re.compile(
    r"(?:\\hypertarget\{[^{}]*\}\{%\s*\n)?"
    r"\\(?:part|chapter|section)\*?"
    r"\{\s*(?:References|参考文献)(?:\s+(?:References|参考文献))?\s*\}")


def make_citations(tex):
    """[n] markers -> \\cite{refn}; the hand-written reference list -> thebibliography.

    Per report-writing.md §5: markers and entries stay literal text in the markdown
    (append-only numbering keeps them stable); the *build* turns them into real
    citations so hyperref makes every [n] in the PDF jump to its entry. The build
    verifies the hand numbering against list order — entries contiguous from [1],
    every cited number backed by an entry — and fails loudly on mismatch.
    """
    # pandoc may wrap the heading as \hypertarget{...}{%\n\section*{...}...} —
    # split before the wrapper, not inside its second argument
    m = BIB_HEAD_RE.search(tex)
    if not m:
        sys.exit("CITATIONS: references heading not found")

    # pandoc escapes [ ] as {[} {]}; an entry is a paragraph starting {[}n{]}
    entry_re = re.compile(r"^\{\[\}(\d+)\{\]\}\s*", re.S)
    paras = tex[m.start():].split("\n\n")
    prose, items, tail = [], [], []
    for p in paras:
        em = entry_re.match(p.strip())
        if em:
            if tail:
                sys.exit("CITATIONS: entry [%s] appears after non-entry text — "
                         "the reference list must be contiguous (report-writing.md §5)"
                         % em.group(1))
            items.append((int(em.group(1)), entry_re.sub("", p.strip(), count=1)))
        elif items:
            tail.append(p)
        else:
            prose.append(p)
    nums = [n for n, _ in items]
    if nums != list(range(1, len(nums) + 1)):
        sys.exit("CITATIONS: entries not contiguous from [1]: %s" % nums[:60])

    bib = ["\\begingroup",
           # report-class thebibliography opens with \chapter*{\bibname}; swallow
           # it -- the pandoc-generated References heading above is the real one
           "\\makeatletter",
           "\\renewcommand{\\chapter}{\\@ifstar{\\@gobble}{\\@gobble}}",
           "\\makeatother",
           "\\begin{thebibliography}{%d}" % len(nums)]
    for n, body in items:
        bib.append("\\bibitem{ref%d}\n%s" % (n, body))
    bib.append("\\end{thebibliography}\n\\endgroup")

    tex = "\n\n".join([tex[:m.start()]] + prose + ["\n".join(bib)] + tail)

    # every remaining {[}n{]} — body text, prose preamble, entry bodies — becomes
    # \cite. Inline code spans are masked first: pandoc renders `arr[0]` as
    # \texttt{arr{[}0{]}}, which is not a citation.
    masked = []

    def mask_texttt(t):
        out, i = [], 0
        while True:
            j = t.find(r"\texttt{", i)
            if j < 0:
                out.append(t[i:])
                return "".join(out)
            k = j + len(r"\texttt{")
            depth = 1
            while k < len(t) and depth:
                depth += (t[k] == "{") - (t[k] == "}")
                k += 1
            out.append(t[i:j])
            out.append("\x00TT%d\x00" % len(masked))
            masked.append(t[j:k])
            i = k

    tex = mask_texttt(tex)
    cited = set()

    def cite(mm):
        cited.add(int(mm.group(1)))
        return "\\cite{ref%s}" % mm.group(1)

    tex = re.sub(r"\{\[\}(\d+)\{\]\}", cite, tex)
    tex = re.sub(r"\x00TT(\d+)\x00", lambda mm: masked[int(mm.group(1))], tex)
    orphans = cited - set(nums)
    if orphans:
        sys.exit("CITATIONS: markers cite missing entries: %s" % sorted(orphans))
    return tex


def main():
    md_path, lang = sys.argv[1], sys.argv[2]
    md_path = os.path.abspath(md_path)
    root = os.path.dirname(md_path)                  # the report folder
    name = os.path.basename(md_path)[:-3]
    src = open(md_path, encoding="utf-8").read()
    processed = preprocess(src)

    tmp = os.path.join(tempfile.mkdtemp(prefix="report-tex-"), "src.md")
    open(tmp, "w", encoding="utf-8").write(processed)

    tex = os.path.join(root, name + ".tex")
    cmd = ["pandoc", tmp, "-s",
           "-f", "markdown+raw_attribute+pipe_tables+implicit_figures+raw_tex",
           "-t", "latex",
           "--template", os.path.join(HERE, "report.tex"),
           "--top-level-division=part",
           "--toc", "--toc-depth=1",
           "-V", "toc-title=" + ("Table of contents" if lang == "en" else "目录"),
           "-M", "lang=" + ("en-US" if lang == "en" else "zh-CN"),
           "--resource-path", root, "-o", tex]
    if lang == "zh":
        cmd += ["-V", "cjk=true"]
    if os.path.exists(os.path.join(root, "study/assets/preamble-local.tex")):
        cmd += ["-V", "preamble-local=study/assets/preamble-local.tex"]
    subprocess.run(cmd, check=True)

    t = open(tex, encoding="utf-8").read()
    t = make_citations(t)
    # reproduced extracts (repro-*.png/.jpg/.jpeg) sit at 75 % of the text width; the
    # authored vector-PDF figures keep their pre-set size via the Gin cap
    t = re.sub(r"\\includegraphics\{([^}]*repro-[^}]*\.(?:png|jpg|jpeg))\}",
               r"\\includegraphics[width=0.75\\linewidth]{\1}", t)
    # Part dividers are \part* (starred, so unnumbered) with the TOC entry added
    # by hand. hyperref anchors \addcontentsline to \@currentHref, and
    # \hypertarget does NOT set it -- so without \phantomsection the part's
    # bookmark and TOC entry both point at the LAST anchor of the previous part,
    # landing the reader one to three pages early and nesting the part under the
    # preceding section in the navigation pane.
    t = re.sub(r"(?m)^\\addcontentsline\{toc\}\{part\}",
               r"\\phantomsection\n\\addcontentsline{toc}{part}", t)
    open(tex, "w", encoding="utf-8").write(t)
    print("wrote", os.path.basename(tex))

    # Re-run until the .aux stops changing, so the TOC, \cref numbers and
    # \pageref{LastPage} all settle. Two passes is the usual answer but not
    # always: a later pass can move a float and leave the "n / total" footer
    # citing a page count one short of the truth.
    aux = os.path.join(root, name + ".aux")
    previous = None
    for i in range(4):
        r = subprocess.run(["lualatex", "-interaction=nonstopmode",
                            "-halt-on-error", "-output-directory", root,
                            tex], cwd=root, capture_output=True, text=True)
        if r.returncode != 0:
            tail = [l for l in r.stdout.split("\n") if l.startswith("!")][:6]
            print("LATEX FAILED:\n" + ("\n".join(tail) or r.stdout[-1500:]))
            sys.exit(1)
        current = open(aux, encoding="utf-8", errors="replace").read()
        if i and current == previous:
            break
        previous = current
    else:
        print("warning: cross-references had not settled after 4 passes")

    log = open(os.path.join(root, name + ".log"),
               encoding="utf-8", errors="replace").read()

    # an undefined citation renders as [?] and must fail the build, like ??
    # (report-writing.md §5/§7) — checked once the references have settled
    bad = [l for l in log.split("\n")
           if "Warning: Citation" in l or "undefined references" in l
           or "Warning: Reference" in l]
    if bad:
        print("UNRESOLVED REFERENCES:\n" + "\n".join(bad[:10]))
        sys.exit(1)

    # A character the font does not have is dropped from the page, and it leaves
    # no trace in the PDF or in pdftotext -- the build still exits 0. The engine
    # does say so in the log, though, so read it before deleting it. Fix these by
    # changing the source to a character the fonts carry, not by bolting on a
    # fallback font: IBM Plex has no geometric shapes or dingbats at all.
    lost = sorted(set(re.findall(r"Missing character: There is no (.+?) in font", log)))
    if lost:
        print("MISSING GLYPHS -- these are absent from the PDF:")
        for l in lost:
            print("   ", l)
        sys.exit(1)

    for ext in (".aux", ".log", ".out", ".toc"):
        f = os.path.join(root, name + ext)
        if os.path.exists(f):
            os.remove(f)
    shutil.rmtree(os.path.dirname(tmp), ignore_errors=True)
    print("wrote", name + ".pdf")


if __name__ == "__main__":
    main()
