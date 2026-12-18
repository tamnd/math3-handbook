---
title: "Product measures and the Fubini-Tonelli theorem"
---

How do you find the area of a region in the plane? Cut it by vertical lines, measure the length of each cut, and add up the lengths. @fig:fub-opening does this for a crescent. The length $m(E_x)$ of the cut at $x$ is a function of $x$, and the area of $E$ is the integral of this function. You can also cut by horizontal lines, and you must get the same area. N2 proved this for Riemann integrals over a box (@thm:fubini-box). This chapter proves it for any two σ-finite measures, and it shows when the order of two integrals can be changed.

::: figure fig:fub-opening {fig=n6-fub-opening width=0.95}
Left: the crescent $E$, the unit disc minus the open disc of radius $0.7$ about $(0.25, 0)$. Its vertical cut at $x = -0.7$ is one interval, and its cut at $x = 0.4$ is two intervals, above and below the hole. Right: the length $m(E_x)$ of the cut at $x$, for $-1 \le x \le 1$. The area under this graph is the area of $E$, $\pi (1 - 0.49) = 0.51 \pi \approx 1.602$.
:::

First we say which sets of a product $X \times Y$ we can measure, and we show that their cuts can be measured (@sec:fub-rectangles). Then the lengths of the cuts give a measure on $X \times Y$, the product measure (@sec:fub-product-measure). Tonelli's theorem changes the order of two integrals of a function $f \ge 0$ (@sec:fub-tonelli), and Fubini's theorem does the same for an integrable $f$ (@sec:fub-fubini). Three examples show that the conditions are needed (@sec:fub-counterexamples). The uses include the layer-cake formula, convolution and the integral of $e^{-x^2}$ (@sec:fub-uses). The last two sections give P1 its infinite sequences of independent variables and the strong law of large numbers (@sec:fub-link-p1, @sec:fub-strong-law).

## Goals

After this chapter you can:

- find the sections of a set and of a function, and show that they are measurable;
- build the product of two σ-finite measures, and say why it is unique;
- change the order of integration with Tonelli's theorem for $f \ge 0$ and with Fubini's theorem for integrable $f$, and check the conditions first;
- give examples where the two iterated integrals differ, and say which condition fails;
- use the layer-cake formula and convolution;
- build independent random variables from the binary digits of one uniform number, and prove the strong law of large numbers.

## Prerequisites

From Chapter 2 you need σ-finite measures, the π-λ theorem and the uniqueness of measures (@def:salg-measure, @thm:salg-pi-lambda, @prop:salg-sigma-finite-uniqueness). From Chapter 3 you need Lebesgue measure on $\mathbb{R}^n$ and quantiles (@thm:omeas-translation-unique, @prop:omeas-quantile). From Chapters 4 to 6 you need measurable functions and their staircases (@thm:mfn-simple-approx), the integral (@def:lint-nonnegative, @def:lint-integral), the monotone convergence theorem (@thm:mct-monotone) and the first lemma of Borel and Cantelli (@prop:mct-borel-cantelli). From P1 you need independent random variables and Chebyshev's inequality (@def:independent-random-variables, @thm:chebyshev-inequality).
