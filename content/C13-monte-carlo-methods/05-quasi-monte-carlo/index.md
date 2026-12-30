---
title: Quasi-Monte Carlo and discrepancy
---

Random points form clumps and leave holes, and their error falls only like $n^{-1/2}$. This chapter replaces them by points that fill the unit cube evenly. We measure the evenness by the discrepancy, and we prove that the error of the mean is at most the discrepancy times a variation of the integrand. We build the sequences of van der Corput, Halton and Sobol', and the lattice rules, and we prove bounds for their discrepancy or their error. We also prove Roth's lower bound, which shows that no set of points is much better. Last, we add a random shift or a scrambling, so that a confidence interval comes back.

::: figure fig:qmcd-opening {fig=c13-qmcd-opening width=0.95}
Three sets of 256 points in the unit square. Left: independent uniform points, with clumps and holes. Middle: the $16 \times 16$ grid of centres, which has only 16 distinct values in each coordinate. Right: the first 256 Halton points in the bases 2 and 3.
:::

## Goals

After this chapter you can:

- compute the star discrepancy of a set of points in one variable, and the $L^2$ discrepancy in any dimension by Warnock's formula;
- prove the inequality of Koksma in one variable and the inequality of Koksma and Hlawka in $d$ variables, and say when the bound is useless;
- compute the radical inverse, and prove that $n D^*_n$ grows at most like $(\log n)^d$ for the Halton sequence;
- prove Roth's bound, which says that the $L^2$ discrepancy of $n$ points in the square is at least $c \sqrt{\ln n}/n$;
- define $(t, m, d)$-nets and digital nets, compute a few Sobol' direction numbers, and prove that a net has $n D^*_n = O((\log n)^{d-1})$;
- write the error of a rank-1 lattice rule as a sum over the dual lattice, and prove the error bound of the component-by-component construction;
- add a random shift to a lattice rule or to a sequence, give a confidence interval, and say what Owen's scrambling adds;
- decide when quasi-Monte Carlo helps, with the effective dimension of a product function.

## Prerequisites

From Chapter 1 you need the crude [[monte-carlo-estimator|Monte Carlo estimator]], the test integrand of @eq:mcin-exp-product, the interval of @thm:mcin-clt-interval and the random rules of @def:mcin-randomized-rule. From N3 you need [[bounded-variation|bounded variation]] in one variable (@def:bv-bounded-variation) and Jordan's decomposition (@thm:bv-jordan). From N6 you need the theorems of Tonelli and Fubini (@thm:fub-tonelli, @thm:fub-fubini), to write a mean as an integral over the levels of a function. You also need sums of the roots of unity, complex exponentials and the Chinese remainder theorem. @sec:qmcd-randomized compares a scrambled net with Latin hypercube sampling from Chapter 3.
