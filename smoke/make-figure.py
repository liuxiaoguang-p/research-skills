#!/usr/bin/env python3
"""Regenerate the smoke-test figure — a computed curve, per the house rule that
figures come from real calculations, not illustrative shapes. Emits all three
formats of report-writing.md §4: SVG (the editable master, and what the report
fixtures reference — the build swaps .svg for the .pdf beside it), PDF (what
the LaTeX build places) and PNG (what the docx build embeds, sized by the pixel
rule: ~3 in placed width x 300 dpi). Run from smoke/. Committed outputs are
checked in so running the smoke test itself needs no plotting stack."""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

t = np.linspace(0, 5, 400)
lam = 1.0
fig, ax = plt.subplots(figsize=(3.2, 2.0))
ax.plot(t, np.exp(-lam * t), color="#3A5C78", lw=1.5)
ax.set_xlabel("t")
ax.set_ylabel("N(t) / N$_0$")
ax.set_title("Exponential decay, $\\lambda = 1$", fontsize=9)
fig.tight_layout()
fig.savefig("figure.svg")
fig.savefig("figure.pdf")
fig.savefig("figure.png", dpi=300)
print("wrote figure.svg, figure.pdf, figure.png")
