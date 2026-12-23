---
title: Chaining and Dudley's inequality
---

The union bound treats each variable of a family as a new risk. For the $N$ values of a Brownian motion on a grid of $[0, 1]$ it gives a bound that grows with $N$, although all these values come from one continuous path with a finite maximum. @fig:chn-opening shows the gap.

::: figure fig:chn-opening {fig=p8-chn-opening width=1.0 panels=2}
(a) A path of Brownian motion on $[0, 1]$ and its maximum (dot). (b) The mean of the maximum over the grid $\frac1N, \frac2N, \ldots, 1$ (dots), its limit $\sqrt{2/\pi}$ (dashed), and the bound $\sqrt{2 \log N}$ of Section 1.8 (solid). The axis of $N$ is logarithmic.
:::

The union bound forgets that neighbours are almost equal. Chaining uses it. Each point is joined to a point of a coarse net by a chain of short steps through finer and finer nets. There are many steps at the fine scales, but they are short, and the sum of all scales can be finite. The result is a bound for the supremum of a process by the covering numbers of its index set.

## Goals

After this chapter you can:

- find a distance for which a process has sub-Gaussian increments;
- choose a version of a process whose supremum is a random variable;
- bound the mean and the tail of a supremum by the entropy integral;
- show that a process has continuous paths, and bound their oscillation;
- bound the error of a sample for all Lipschitz functions together, and for a VC class without a logarithm;
- show with an example that the entropy integral can be too large;
- compute the entropy sum of a finite set of points.

## Prerequisites

Chapter 1: @thm:sgv-equivalence, @prop:sgv-norm, @prop:sgv-sum, @prop:sgv-maximum. Chapter 6: @def:rmn-covering, @prop:rmn-packing, @prop:rmn-volume. Chapter 8: @def:gcp-canonical-metric, @thm:gcp-sudakov, @lem:gcp-maurey. Chapter 9: @thm:vcu-symmetrization, @thm:vcu-covering. P1: @lem:lln-hoeffding-lemma. P3: @def:brown-brownian, @prop:brown-maximum, @thm:borel-cantelli-first. N3: @thm:cmpl-extension. N6: @thm:mct-monotone, @thm:lsp-riesz-fischer.

In this chapter $T$ is a nonempty index set with a distance $d$, and $\Delta(T)$ is its diameter. As in Chapter 8 we allow $d(s, t) = 0$ for two different points. $N(T, d, \varepsilon)$ is a covering number, and $N$ without a bracket is the size of a sample or of a grid. The function $\sqrt{\log N(T, d, \varepsilon)}$ is $\infty$ if the covering number is. The letters $C$ and $c$ are positive universal constants.

The programs are in `examples/P8/chaining/`.
