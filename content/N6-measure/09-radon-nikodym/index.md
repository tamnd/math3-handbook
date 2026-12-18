---
title: "Signed measures and the Radon-Nikodym theorem"
---

A density $f \ge 0$ gives a measure $A \mapsto \int_A f \, d\mu$ (@prop:mct-density-measure). What if $f$ changes sign? Take $f(x) = \pi \cos \pi x + \frac12$ on $[0, 3]$, drawn in @fig:radn-opening. The set function $\nu(A) = \int_A f \, dx$ is still countably additive, but it can be negative. Its distribution function $F(x) = \sin \pi x + \frac{x}{2}$ rises and falls. This chapter studies such signed measures, and then asks the converse question: which measures have a density?

::: figure fig:radn-opening {fig=n6-radn-opening width=0.95}
Left: the density $f(x) = \pi \cos \pi x + \frac12$ on $[0, 3]$. The region between $f$ and the axis is shaded in colour where $f > 0$ and in grey where $f < 0$, Right: $F(x) = \nu([0, x]) = \sin \pi x + \frac{x}{2}$. It rises where $f > 0$ and falls where $f < 0$. Dashed lines on the right mark the zeros $x_0 \approx 0.551$, $2 - x_0$ and $2 + x_0$ of $f$.
:::

First we define signed measures and their positive and negative sets (@sec:radn-signed). Each signed measure splits the space into a positive part and a negative part (@sec:radn-hahn), and so it is a difference of two measures that live on disjoint sets (@sec:radn-jordan). A measure $\nu$ is absolutely continuous with respect to $\mu$ when it gives no mass to the null sets of $\mu$ (@sec:radn-absolute). The Radon-Nikodym theorem says that then $\nu$ has a density $d\nu / d\mu$ (@sec:radn-theorem). In general $\nu$ splits into a part with a density and a singular part (@sec:radn-lebesgue-decomposition). The same theorem gives conditional expectations (@sec:radn-conditional), and it gives P1 its densities and its general conditional expectation (@sec:radn-link-p1).

## Goals

After this chapter you can:

- find the positive and negative sets, the Jordan decomposition and the total variation of a signed measure;
- prove the theorems of Hahn and Jordan, and match them with the Jordan decomposition of a function of bounded variation;
- test two measures for absolute continuity and for mutual singularity;
- prove the Radon-Nikodym theorem with a functional on $L^2$, and use the chain rule for derivatives of measures;
- split a measure on $\mathbb{R}$ into its absolutely continuous, singular continuous and atomic parts;
- build the conditional expectation given a σ-algebra, and prove that it exists and is unique.

## Prerequisites

From Chapter 2 you need measures, σ-finite measures, the uniqueness of measures and the Borel sets of the line (@def:salg-measure, @thm:salg-continuity, @thm:salg-uniqueness, @cor:salg-line). From Chapter 3 you need Lebesgue-Stieltjes measures, the Cantor measure and regularity (@thm:omeas-stieltjes, @prop:omeas-cantor-measure, @thm:omeas-regularity). From Chapter 5 you need integrable functions (@def:lint-integrable, @prop:lint-zero-ae, @prop:lint-translation), the absolute continuity of the integral (@thm:lint-absolute-continuity), and Riemann and improper integrals (@thm:lint-riemann, @thm:lint-improper). From Chapter 6 you need the monotone convergence theorem and its series form (@thm:mct-monotone, @cor:mct-series-signed), measures with density (@prop:mct-density-measure) and the first lemma of Borel and Cantelli (@prop:mct-borel-cantelli). From Chapter 8 you need Hölder's inequality and the bounded functionals on $L^2$ (@thm:lsp-holder, @prop:lsp-l2-functional). From N3 you need functions of bounded variation (@thm:bv-jordan, @prop:bv-variation-continuous). For @sec:radn-link-p1 it helps to know distributions, densities and conditional expectation from P1 (@def:distribution, @def:density, @def:ce-general).
