---
title: "Continued fractions and the Gauss map"
---

The number $\pi$ is $3$ plus a fraction with the numerator $1$. Its denominator is $7$ plus such a fraction, and the next one is $15$ plus such a fraction. This goes on with the whole numbers $1, 292, 1, 1, 1, 2, 1, 3, \dots$ Among the first $1000$ of all these numbers, from the $7$ on, the number $1$ has the share $0.413$, and the number $2$ has the share $0.178$. @fig:gkm-opening compares the shares with a law that Gauss found. Where does this law come from, and which numbers follow it?

::: figure fig:gkm-opening {fig=n16-gkm-opening width=0.8}
Bars: the shares of the digits $1$ to $10$ among the first $1000$ digits of the continued fraction of $\pi$ after the $3$. Dots: the law of Gauss.
:::

The digits come from a map $G$ of the unit interval. The map $G$ does not keep the length. It keeps a measure with the density $\frac{1}{(1 + x) \log 2}$, and it is ergodic. So the ergodic theorem gives the share of each digit, the growth of the denominators, and the number of digits that $n$ decimals fix, for almost every number. About one given number such as $\pi$ it says nothing.

## Goals

After this chapter you can:

- find the interval of all numbers that start with given digits;
- prove that the Gauss measure is invariant and ergodic, and see it as the shadow of a measure on a square;
- compute the frequencies and means of the digits of almost every number;
- prove that the law of $G^n x$ converges at an exponential rate, for a start with a smooth density;
- decide how large the digits of almost every number get, and how well fractions approximate it.

## Prerequisites

From Chapter 1 you need the transfer operator (@prop:mps-transfer), the example of the Gauss map (@ex:mps-gauss), the natural extension (@thm:mps-natural-extension) and the definition of an ergodic system (@def:mps-ergodic). From Chapter 3 you need the pointwise ergodic theorem (@thm:bkh-birkhoff, @cor:bkh-time-space), and from Chapter 4 the test for mixing on a dense family (@prop:wmx-dense-family). N6 gives the regularity of Lebesgue measure (@thm:omeas-regularity) and the first lemma of Borel and Cantelli (@prop:mct-borel-cantelli). Section 6.2 proves what we need about continued fractions.

In this chapter $m$ is Lebesgue measure on $[0, 1)$, $\mu$ is the Gauss measure of @sec:gkm-gauss-measure, and $\log$ is the natural logarithm. The Fibonacci numbers are $F_1 = F_2 = 1$ and $F_{n+2} = F_{n+1} + F_n$.
