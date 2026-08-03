---
title: Smoke test — report build
subtitle: A one-page report that exists to prove the toolchain, not to inform anyone
date: Rev 1 · 2026-08-03
---

# Part I — Toolchain checks

## Scope {#sec:scope}

This document exercises every mechanism a real report depends on: a labelled section
([@sec:inspection]), a citation that must become a live link [1], a labelled equation
([@eq:decay]), and a figure placed from a PDF beside the source ([@fig:decay]). If it
builds and the checks in [@sec:inspection] pass, the machine can build reports.

```{=latex}
\begin{equation}\label{eq:decay}
N(t) = N_0\, e^{-\lambda t}
\end{equation}
```

where $N_0$ is the initial count (dimensionless) and $\lambda$ the decay constant
(s⁻¹). The curve in [@fig:decay] is computed from this equation by `make-figure.py`,
which sits beside this file.

![Exponential decay computed from [@eq:decay] by `make-figure.py` — placed to prove figure embedding.](figure.svg){#fig:decay}

## Inspection {#sec:inspection}

The build itself fails on unresolved references, undefined citations and missing
glyphs [2]. What it cannot check, the installer inspects in the produced PDF: the page
count, the presence of [@fig:decay], and — in the Chinese mirror — that the CJK text
survived into the output.

# References

[1] This repository, `report-writing.md` §7 — the toolchain this document exercises.

[2] This repository, `pipeline/build_tex.py` — the build whose failure modes define these checks.
