# smoke/ — minimal examples for the install-time toolchain test

Deliberately tiny fixtures, one per toolchain a skill needs. `install.md` says how to run
them; the point is that an install is proven by a **built artefact inspected**, not by
binaries found on PATH.

| Fixture | Proves the toolchain for | Build |
|---|---|---|
| `report (EN).md`, `report (ZH).md` | `/report` — pandoc → lualatex → PDF, fonts, CJK, figures, citations, cross-references | `pipeline/build_tex.py` |
| `disclosure (EN).md`, `disclosure (ZH).md` | `/disclosure` — pandoc → `.docx`, embedded PNG, CJK | `pandoc <file>.md -o <file>.docx` |

`figure.pdf` / `figure.png` are committed outputs of `make-figure.py`, so running the
smoke test needs no plotting stack. **Copy this folder to a temporary directory before
building** — build artefacts must not land in the repo.
