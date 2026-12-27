---
title: Contiguity and local asymptotic normality
---

A test of a fair coin has the power $0.64$ at $p = 0.6$ for $100$ tosses, and at $p = 0.55$ for $400$ tosses (@fig:cgla-coin). This chapter shows why, and which power is possible near a hypothesis.

::: figure fig:cgla-coin {fig=p7-cgla-coin width=0.98 panels=2}
The power of the best test of the size $0.05$ for a fair coin, for $n = 25$ (dotted), $100$ (dashed) and $400$ (solid) tosses. (a) Against the chance $p$ of heads. (b) Against $h$, with $p = \frac12 + h/\sqrt n$. The wide pale curve is the limit $\Phi(2h - 1.645)$.
:::

## Goals

After this chapter you can:

- decide from the limit law of the likelihood ratio if two sequences of laws are contiguous;
- find the limit law of a statistic under a near alternative from a limit law under the hypothesis;
- show and use that a model has local asymptotic normality;
- compare tests by their slopes, and find sample sizes from them;
- say which limit power no test can pass if it keeps the level near $\theta_0$.

## Prerequisites

Chapters 1 to 6: @lem:smod-regular-vector, @def:unbi-regular, @lem:unbi-interchange, @thm:unbi-u-variance, @def:umpt-hellinger, @prop:umpt-error-sum, @prop:umpt-affinity-bounds, @eq:dlth-pythagoras, @eq:dlth-wilcoxon, @thm:dlth-hajek-projection, @thm:dlth-rank, @thm:dlth-wilks. P2: @thm:hyt-neyman-pearson, @prop:sdist-quantile-asymptotic, @def:perm-are, @prop:perm-are-sign, @eq:perm-are-wilcoxon, @lem:perm-walsh, @thm:perm-hodges-lehmann-bound, @def:nlm-noncentral-chi-squared. P3: @thm:wconv-prokhorov, @thm:wconv-portmanteau, @thm:wconv-mapping, @thm:wconv-slutsky, @prop:wconv-ui-means, @thm:lind-multivariate, @thm:lind-lindeberg-feller, @prop:slaw-iid-truncation, @thm:cexp-disintegration.

In this chapter $\varphi_0$ and $\Phi$ are the density and the distribution function of $N(0, 1)$, and $z_\alpha = \Phi^{-1}(1 - \alpha)$. The letter $h$ is the local parameter. The letter $H$ is a Hellinger distance or a parameter set.

The programs are in `examples/P7/local/`.
