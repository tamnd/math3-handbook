---
title: "Radon measures and the Riesz representation theorem"
---

A measure $\mu$ on $\mathbb{R}$ that is finite on bounded sets turns each continuous function $f$ that vanishes outside a bounded set into a number $\int f \, d\mu$. This map is linear, and it is $\ge 0$ on functions $f \ge 0$. This chapter proves the converse: each such map comes from exactly one measure of a regular kind. The proof finds the measure of a set from the values of the map on functions near the indicator of the set. @fig:rmk-opening does this for the interval $[1, 2]$.

::: figure fig:rmk-opening {fig=n6-rmk-opening width=0.95}
The map $\Lambda f = \int_0^3 f(x) \, dx + \frac12 f(2)$, which is Lebesgue measure on $[0, 3]$ plus a point mass $\frac12$ at $2$ (the stem). Left: tents $T_h$ that are $1$ on $[1, 2]$ and $0$ outside $(1 - h, 2 + h)$, for $h = \frac12, \frac14, \frac18$, and tents $t_h$ (dashed) that are $0$ outside $[1 + h, 2 - h]$ and $1$ on $[1 + 2h, 2 - 2h]$, for $h = \frac18, \frac1{16}$. Right: $\Lambda T_h = \frac32 + h$ and $\Lambda t_h = 1 - 3h$ for $h = 2^{-k}$, $k = 2, \dots, 10$. They tend to $\mu([1, 2]) = \frac32$ from above and to $\mu((1, 2)) = 1$ from below.
:::

The sets live in a locally compact Hausdorff space, and the measures are the Radon measures (@sec:rmk-radon). The test functions are the continuous functions with compact support, which exist by a form of Urysohn's lemma (@sec:rmk-cc). The maps are the positive linear functionals (@sec:rmk-functionals), and @sec:rmk-theorem proves the theorem. On $\mathbb{R}^n$ every measure that is finite on compact sets is a Radon measure, and continuous functions are dense in $L^p$ (@sec:rmk-regularity). The last two sections find the dual of the space of continuous functions that vanish at infinity, with weak convergence of measures (@sec:rmk-dual), and the invariant measures on groups (@sec:rmk-haar).

## Goals

After this chapter you can:

- say when a Borel measure is a Radon measure, and test the definition on examples;
- build continuous functions with compact support between a compact set and an open set, and partitions of unity;
- prove the Riesz representation theorem for positive linear functionals, and find the measure of a functional;
- show that a measure on $\mathbb{R}^n$ that is finite on compact sets is regular, and approximate $L^p$ functions by continuous ones;
- state the dual of $C_0(X)$, test weak convergence of measures, and find invariant measures on groups.

## Prerequisites

From G1 you need locally compact spaces, the one-point compactification, normal spaces, the Urysohn lemma and partitions of unity (@def:tcpt-locally-compact, @thm:tcpt-one-point, @thm:sax-compact-normal, @thm:ury-urysohn, @thm:ury-partition). From N3 you need the Riesz representation theorem on $C[a, b]$ (@thm:bv-riesz). From this volume you need Carathéodory's theorem, the regularity of Lebesgue measure, the convergence theorems, $L^p$ spaces and signed measures (@thm:omeas-caratheodory, @thm:omeas-regularity, @thm:mct-monotone, @thm:mct-dominated, @thm:lsp-dense, @def:radn-signed).
