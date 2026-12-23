---
title: VC dimension and uniform laws
---

The share of a sample in one fixed set is near the probability of the set. A program that learns from data needs this for all sets of a class at the same time, because it chooses a set after it has seen the sample. For some classes the largest error tends to $0$, with one rate for all laws. For others no such rate exists, and the error can stay at $1$. @fig:vcu-opening shows one class of each kind.

::: figure fig:vcu-opening {fig=p8-vcu-opening width=1.0 panels=2}
Points with the uniform law on $[0, 1]$. (a) The share $F_N(t)$ of $N = 20$ points (marks on the axis) in the half-line $(-\infty, t]$, and its probability $t$ (thin line). The error is largest at the thick vertical line. (b) The largest error over all half-lines for the first $N$ points of one long sample (dots), the line $1/\sqrt N$ (dashed), and the largest error over all finite sets (solid line at $1$). Both axes are logarithmic.
:::

One whole number separates the two cases. The VC dimension of a class is the size of the largest finite set out of which the class can cut every subset. For half-planes it is $3$, for all polygons it is infinite. The proof has two steps: random signs remove the unknown law, and then only the number of different patterns on the sample counts.

## Goals

After this chapter you can:

- replace the error of a sample by a sum with random signs;
- find the VC dimension of a class of sets, with a proof;
- bound the number of subsets that a class cuts out of $N$ points;
- decide if a class of sets has a uniform law of large numbers, and bound the error;
- cover a class of finite dimension by few sets;
- bound the error for linear functions in a dimension that can be larger than the sample;
- judge a rule that was chosen as the best one on a sample;
- compute the growth function of a finite class and a Rademacher average.

## Prerequisites

Chapter 1: @prop:sgv-maximum. Chapter 6: @def:rmn-covering, @prop:rmn-packing. P1: @thm:hoeffding, @thm:union-bound, @thm:chebyshev-inequality, @thm:borel-cantelli-first. P3: @prop:slaw-glivenko-cantelli, @prop:mart-azuma, @thm:mart-doob-lp. N6: @thm:lsp-holder. D1: @thm:choose-counts-subsets. Section 5.6 is used only for a comparison of constants.

In this chapter $N$ is the size of a sample, and $N(T, d, \varepsilon)$ with three entries is a covering number. The indicator of $A$ is $\mathbf{1}_A$, and $A \mathbin{\triangle} A'$ is the set of the points in exactly one of $A$ and $A'$. A random sign has an index, as in $\varepsilon_1$, and $\varepsilon$ without an index is a small number. All logarithms are natural.

The programs are in `examples/P8/vc/`.
