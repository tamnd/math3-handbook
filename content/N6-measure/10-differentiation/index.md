---
title: "Maximal functions and Lebesgue's differentiation theorem"
---

Average a function $f$ over a small window around $x$. For a continuous $f$ the average tends to $f(x)$ as the window shrinks. Chapter 1 said that for every integrable $f$ this holds at almost every $x$ (@rem:riem-milestone). This chapter proves it. @fig:ldiff-opening shows the averages of a step function, and the largest of them, the maximal function that controls the proof.

::: figure fig:ldiff-opening {fig=n6-ldiff-opening width=0.95}
Left: the step function $f$ with $f = 1$ on $[0, 1)$, $f = 2$ on $[1, 1.5]$ and $f = 0$ elsewhere (ink), and its averages $A_r f$ over the windows $(x - r, x + r)$ for $r = 0.3$ (grey) and $r = 0.05$ (accent). Right: the maximal function $Mf$, the largest of all these averages (accent), with $f$ in ink. Far from the steps $Mf(x)$ falls like $\frac{1}{|x|}$, and it is not integrable.
:::

We average over balls in $\mathbb{R}^n$ (@sec:ldiff-averages). A covering lemma of Vitali picks disjoint balls from a finite family (@sec:ldiff-vitali-lemma). It gives the maximal inequality of Hardy and Littlewood (@sec:ldiff-maximal), and with it Lebesgue's differentiation theorem and the density theorem (@sec:ldiff-theorem). The balls may be replaced by sets that shrink nicely, such as dyadic intervals (@sec:ldiff-nicely). On the line the theorem gives the fundamental theorem of calculus for the Lebesgue integral and absolutely continuous functions (@sec:ldiff-ftc). Last, every increasing function is differentiable almost everywhere (@sec:ldiff-monotone).

## Goals

After this chapter you can:

- compute averages over balls and maximal functions, and explain why $Mf$ is not integrable;
- prove the Vitali covering lemma and the maximal inequality, and use them to prove the differentiation theorem;
- find the Lebesgue points of a function and the points of density of a set;
- average over sets that shrink nicely and over approximate identities;
- prove the fundamental theorem of calculus for absolutely continuous functions;
- prove that increasing functions and functions of bounded variation are differentiable almost everywhere.

## Prerequisites

From Chapter 3 you need the extension of a premeasure, regularity, Lebesgue-Stieltjes measures and Lebesgue measure on $\mathbb{R}^n$ (@thm:omeas-extension, @thm:omeas-regularity, @thm:omeas-stieltjes, @prop:omeas-dilation). From Chapters 5 to 7 you need Markov's inequality, the absolute continuity of the integral, dominated convergence and Tonelli's theorem (@prop:lint-markov, @thm:lint-absolute-continuity, @thm:mct-dominated, @thm:fub-tonelli). From Chapter 8 you need dense classes and mollifiers (@thm:lsp-dense, @def:lsp-mollifier), and from Chapter 9 the Radon-Nikodym theorem and the Lebesgue decomposition (@thm:radn-radon-nikodym, @thm:radn-lebesgue-decomposition). From N3 you need functions of bounded variation and the Cantor function (@thm:bv-jordan, @prop:bv-cantor-function).
