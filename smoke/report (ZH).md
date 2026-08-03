---
title: 冒烟测试 — 报告构建
subtitle: 一页纸的报告，仅用于验证工具链，不承载任何结论
date: Rev 1 · 2026-08-03
---

# 第一部分 — 工具链检查

## 范围 {#sec:scope}

本文档逐一触发真实报告依赖的全部机制：带标签的小节（[@sec:inspection]）、必须成为
可点击链接的引用 [1]、带标签的公式（[@eq:decay]），以及从源文件旁的 PDF 置入的附图
（[@fig:decay]）。若本文档能够构建且 [@sec:inspection] 中的检查全部通过，则该机器
可以构建中文报告。

```{=latex}
\begin{equation}\label{eq:decay}
N(t) = N_0\, e^{-\lambda t}
\end{equation}
```

其中 $N_0$ 为初始计数（无量纲），$\lambda$ 为衰减常数（s⁻¹）。[@fig:decay] 中的
曲线由旁边的 `make-figure.py` 依 [@eq:decay] 计算生成。

![由 `make-figure.py` 依 [@eq:decay] 计算生成的指数衰减曲线 — 用于验证附图置入。](figure.svg){#fig:decay}

## 检查 {#sec:inspection}

构建本身会在交叉引用未解析、引用未定义或字形缺失时失败 [2]。构建无法覆盖的部分由
安装者在产出的 PDF 中检查：页数、[@fig:decay] 是否在页面上，以及中文文本是否完整
进入了输出。

# 参考文献

[1] 本仓库 `report-writing.md` §7 — 本文档所验证的工具链。

[2] 本仓库 `pipeline/build_tex.py` — 其失败模式定义了上述检查的构建脚本。
