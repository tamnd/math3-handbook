---
title: "Multiple testing and the Benjamini-Hochberg procedure"
---

A trial reports fifteen p-values. If each is compared with $0.05$, nine differences are "significant", but fifteen tests also give fifteen chances of an error. @fig:mltp-fifteen shows three stricter rules, and they do not agree. This chapter proves what each of them promises, and under which dependence of the tests.

::: figure fig:mltp-fifteen {fig=p7-mltp-fifteen width=0.8}
The nine smallest p-values of @eq:mltp-fifteen against their rank $k$, with the bounds of three rules: $\frac{0.05 k}{15}$ of Benjamini and Hochberg (solid), $\frac{0.05}{16 - k}$ of Holm and Hochberg (dashed) and $\frac{0.05}{15}$ of Bonferroni (gray). The fourth point is below the solid line only.
:::

## Goals

After this chapter you can:

- build a rule for many hypotheses from tests of their intersections;
- apply the rules of Holm, Hochberg, Benjamini-Hochberg, Benjamini-Yekutieli and Storey, and say what each one needs;
- prove that the Benjamini-Hochberg procedure controls the false discovery rate, and say what this rate does not promise;
- tell the tail rate from the local rate;
- find how large one effect among $m$ must be before a test can see it;
- give intervals for parameters that were chosen by the data;
- compute adjusted p-values.

## Prerequisites

Chapter 4: @thm:umpt-generalized. P1: @thm:union-bound, @thm:chebyshev-inequality. P2: @thm:desc-glivenko-cantelli, @def:hyt-fwer, @thm:hyt-p-uniform, @alg:hyt-holm, @prop:hyt-holm, @thm:hyt-duality, @pit:cint-selected, @prop:cint-bonferroni. P3: @prop:pspace-quantile-sample, @thm:wconv-slutsky, @thm:chf-clt, @prop:lind-gaussian-linear, @prop:lind-uncorrelated-independent, @thm:cexp-disintegration, @thm:mart-optional-stopping, @thm:mart-doob-maximal, @prop:brown-gaussian-tail.

In this chapter $\varphi_0$ and $\Phi$ are the density and the distribution function of $N(0, 1)$, $\phi$ is a test with values in $[0, 1]$, and $z_\alpha$ has the chance $\alpha$ to its right. The level of a test is $\alpha$, and the level of a rate is $q$.

The programs are in `examples/P7/manytests/`.
