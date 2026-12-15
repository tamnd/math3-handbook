---
title: "Link: arc length as variation"
---

This section compares the total variation with the arc length of curves in N2. The later chapters do not depend on it.

## Arc length and variation {#sec:bv-arc-length link=N2}

N2 defines the [[arc-length]] of a curve $\boldsymbol{\gamma} \colon [a, b] \to \mathbb{R}^n$ as the supremum of the lengths $\ell(\boldsymbol{\gamma}, P) = \sum_i \lVert \boldsymbol{\gamma}(x_i) - \boldsymbol{\gamma}(x_{i-1}) \rVert$ of inscribed polygons, and calls the curve a [[rectifiable-curve]] if this supremum is finite (@def:arc-length, @eq:cur-polygon-length, @fig:cur-inscribed-polygons). For $n = 1$ the length of a polygon is the sum @eq:bv-variation-sum, so the arc length of a real function is its total variation. In $\mathbb{R}^n$ the length of one side lies between the largest change of a coordinate and the sum of the changes of the coordinates (@fig:bv-arc-length):
$$ \max_j |\Delta \gamma_{j, i}| \le \lVert \Delta \boldsymbol{\gamma}_i \rVert \le \sum_{j = 1}^{n} |\Delta \gamma_{j, i}| . $$
Sum over $i$ and take the supremum over $P$. This gives
$$ \max_j V_a^b(\gamma_j) \le L(\boldsymbol{\gamma}) \le \sum_{j = 1}^{n} V_a^b(\gamma_j) . $$ {#eq:bv-arc-length}
So a curve is rectifiable if and only if each of its coordinates has bounded variation.

::: figure fig:bv-arc-length {fig=n3-bv-arc-length width=0.8}
A curve in the plane with an inscribed polygon. One side of the polygon is drawn with its horizontal change $|\Delta \gamma_1|$ and its vertical change $|\Delta \gamma_2|$. The side is at least as long as each of the two changes and at most as long as their sum.
:::

The results of N2 on arc length are the results of this chapter for curves. The additivity of length (@prop:cur-length-additive) is @prop:bv-additive. The integral of the speed for a $C^1$ curve (@thm:arc-length-integral) is @eq:bv-variation-integral, which is its case $n = 1$. The arc length function $t \mapsto L(\boldsymbol{\gamma}|_{[a, t]})$ is the variation function of @def:bv-variation-function, and it is continuous where $\boldsymbol{\gamma}$ is continuous, as in @prop:bv-variation-continuous.

The graph of a function $f$ is the curve $t \mapsto (t, f(t))$. Its first coordinate is increasing, so by @eq:bv-arc-length the graph has finite length if and only if $f$ has bounded variation. The graph of $x \sin(1/x)$ on $[0, 1]$ of @ex:bv-xsin is a continuous curve of infinite length.
