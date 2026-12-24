---
title: Generic chaining and the majorizing measure theorem
---

Take the points $t_k = e_k/\sqrt{1 + \log k}$, $k \ge 1$, on the coordinate axes of $\ell^2$. The Gaussian process $X_k = \langle g, t_k \rangle$ has a finite supremum: its mean is at most $2.1$. Dudley's inequality gives the bound $\infty$. What is lost, and can we repair it? @fig:gnc-opening shows the answer of Section 12.1. The cost of each single point is bounded, but the levels have their largest costs at different points, and Dudley's bound adds these largest costs.

::: figure fig:gnc-opening {fig=p8-gnc-opening width=1.0 panels=2}
The first $n$ points $t_k$ for a large $n$, against $\log_2 \log_2 k$. (a) The length $a_k$ of $t_k$. The vertical dashed lines are at $k = 2^{2^m}$, and the number $m$ stands at the points that are reached at the level $m$. (b) The sum @eq:gnc-one-point for the point $t_k$ (solid), the number $5.8$ (dashed) and the partial sums of @eq:gnc-sup-inside (dots).
:::

This chapter gives each point its own chain. The number that comes out is $\gamma_2(T, d)$, and it depends only on the distances of the set $T$. The main theorem says that it is the mean of the supremum of a Gaussian process, up to universal constants.

The theorem also bounds processes that are not Gaussian. We use this for a random matrix on a bounded set, and we prove the bound for the sample covariance that Chapter 11 left open.

## Goals

After this chapter you can:

- explain why the entropy integral can be too large;
- bound a sub-Gaussian process by an admissible sequence of your choice;
- prove the majorizing measure theorem with the growth condition and a sequence of partitions;
- compare a sub-Gaussian process with a Gaussian one;
- control the lengths $\lvert Ax \rvert$ for all $x$ in a set at the same time;
- state what is known for sums of random signs and for random subsets.

## Prerequisites

Chapter 1: @prop:sgv-norm, @thm:sgv-equivalence, @prop:sgv-sum, @prop:sgv-maximum, @lem:sgv-product, @eq:sgv-bernstein-weights. Chapter 2: @thm:rvd-norm, @def:rvd-isotropic. Chapter 3: @thm:cms-gauss. Chapter 5: @thm:lsi-herbst. Chapter 6: @def:rmn-covering, @prop:rmn-volume. Chapter 8: @def:gcp-canonical-metric, @thm:gcp-sudakov-fernique, @thm:gcp-sudakov, @thm:gcp-chevet, @prop:gcp-width. Chapter 10: @def:chn-process, @prop:chn-separable, @thm:chn-dudley, @prop:chn-gap. P3: @thm:borel-cantelli-first.

The letters $c$ and $C$ stand for positive universal constants, and their value can change from line to line. A distance $d$ on $T$ may be $0$ for two different points, as for the canonical metric of a process. All logarithms are natural, except $\log_2$. The programs are in `examples/P8/generic/`.
