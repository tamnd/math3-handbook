---
title: "The monotone and dominated convergence theorems"
---

Chapter 5 built the integral. This chapter asks when the integral of a limit is the limit of the integrals. Look at three sequences of functions on $[0, \infty)$, drawn in @fig:mct-opening. The bump $\mathbf{1}_{[n, n + 1]}$ slides to the right. The spike $n \mathbf{1}_{(0, 1/n)}$ gets taller and thinner. The plateau $\frac1n \mathbf{1}_{[0, n]}$ gets wider and lower. At each point each sequence tends to $0$, but each function has integral $1$. So in the limit all the mass is lost.

::: figure fig:mct-opening {fig=n6-mct-opening width=0.95}
Three ways to lose mass, each drawn for $n = 1, 2, 4$. Left: the sliding bumps $\mathbf{1}_{[n, n + 1]}$. Middle: the spikes $n \mathbf{1}_{(0, 1/n)}$. Right: the spreading plateaus $\frac1n \mathbf{1}_{[0, n]}$. Each function has area $1$, and each sequence tends to $0$ at every point.
:::

The theorems of this chapter say when this cannot happen. If the functions increase, no mass is lost (@sec:mct-monotone). For functions $f_n \ge 0$, mass can only be lost, never gained (@sec:mct-fatou). If all the functions lie under one integrable function, no mass is lost (@sec:mct-dominated). These three theorems let us differentiate under the integral sign (@sec:mct-parameter), replace domination by a weaker condition on a finite measure space (@sec:mct-uniform-integrability), and integrate series term by term (@sec:mct-series). The last section uses them on the expectations of P1 (@sec:mct-link-p1).

## Goals

After this chapter you can:

- say which of the three ways to lose mass each theorem rules out, and find the smallest envelope of a sequence;
- prove the monotone convergence theorem, Fatou's lemma and the dominated convergence theorem, and use them with conditions that hold almost everywhere;
- integrate a series of functions term by term, and build a measure from a density;
- differentiate an integral with respect to a parameter, with a dominating function for the derivative;
- test a family of functions for uniform integrability, and use Vitali's convergence theorem;
- prove the first lemma of Borel and Cantelli by integrating a sum of indicators.

## Prerequisites

From Chapter 2 you need measures (@def:salg-measure). From Chapter 4 you need measurable functions, their limits and their staircases (@def:mfn-measurable, @thm:mfn-limits, @thm:mfn-simple-approx). From Chapter 5 you need the integral of a function $f \ge 0$, its main lemma and its additivity (@def:lint-nonnegative, @thm:lint-simple-increasing, @thm:lint-additive). You need integrable functions (@def:lint-integrable, @def:lint-integral) and the facts that a null set does not change an integral and that an integrable function is finite almost everywhere (@prop:lint-zero-ae, @prop:lint-finite-ae). The chapter also uses Markov's inequality, absolute continuity, the counting measure, improper integrals and the sine integral of Chapter 5 (@prop:lint-markov, @thm:lint-absolute-continuity, @prop:lint-counting, @thm:lint-improper, @prop:lint-sinc). From N1 you need the gamma function (@def:gamma-function) and the mean value theorem (@thm:mean-value).
