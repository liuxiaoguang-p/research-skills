# smoke/ — minimal examples for the install-time toolchain test

Deliberately tiny fixtures, one per toolchain a skill needs. `install.md` says how to run
them; the point is that an install is proven by a **built artefact inspected**, not by
binaries found on PATH.

| Fixture | Proves the toolchain for | Build (run in the copied folder) |
|---|---|---|
| `report (EN).md`, `report (ZH).md` | `report` — pandoc → lualatex → PDF, fonts, CJK, figures, citations, cross-references | `python3 <method folder>/pipeline/build_tex.py "report (EN).md" en` (and `"report (ZH).md" zh`) |
| `disclosure (EN).md`, `disclosure (ZH).md` | `disclosure` — pandoc → `.docx`, embedded PNG, CJK | `pandoc "disclosure (EN).md" -o "disclosure (EN).docx"` (and the same for `(ZH)`) |
| — | `research` — nothing to build | — |

`figure.svg` / `figure.pdf` / `figure.png` are committed outputs of `make-figure.py` (SVG is
the editable master the report fixtures reference; the build places the PDF beside it), so
running the smoke test needs no plotting stack. **Copy this folder to a temporary directory
before building** — build artefacts must not land in the repo.
