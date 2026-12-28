---
title: Influences and the Poincaré inequality
---

A vote of $n$ people is a Boolean function of $n$ bits. This chapter measures how often one bit decides the value. This number, the influence of the bit, is a sum of squares of Fourier coefficients, and its sum over all bits bounds the variance from above.

::: figure fig:infl-edges {fig=d9-infl-edges width=0.5}
The majority of three votes on the cube $\{-1, 1\}^3$. A filled corner has the value $-1$. The six thick edges join corners with different values, two in each direction. So each voter has the influence $\frac{2}{4} = \frac{1}{2}$, and the total influence is $\frac{3}{2}$.
:::

## Goals

After this chapter you can:

- compute the influence of a coordinate and the total influence by counting edges and from the Fourier coefficients, and use the derivative $D_i f$;
- prove the inequality of Poincaré $\operatorname{Var}(f) \le \mathbf{I}[f]$ in two ways, and say when it is an equality;
- prove that the majority has the largest total influence among increasing Boolean functions, and estimate it by $\sqrt{2n/\pi}$;
- prove the edge isoperimetric inequality of the cube by induction, and compare it with the inequality of Poincaré for small sets;
- choose the parameters of the tribes function so that it is nearly balanced and every influence is about $\ln n / n$;
- define influences for functions of independent random variables, and prove $\operatorname{Var}(f) \le \sum_i \operatorname{Inf}_i[f]$ there.

## Prerequisites

You need Chapter 1: the expansion of @thm:wcub-expansion, the identities of Plancherel and Parseval (@thm:wcub-parseval, @prop:wcub-mean-variance), the means over some coordinates (@prop:wcub-averaging) and the coefficients of the majority (@prop:wcub-majority). You need the [[hypercube-graph|hypercube]] $Q_n$ (@def:graph-hypercube), [[up-set|up-sets]] (@def:corr-up-set), and the [[variance|variance]] (@def:variance) with the inequality of Cauchy and Schwarz (@thm:cauchy-schwarz-expectation). @sec:infl-majority uses Stirling's formula (@thm:stirling). @sec:infl-product uses the [[product-measure|product measure]] and the theorem of Fubini (@thm:fub-fubini).
