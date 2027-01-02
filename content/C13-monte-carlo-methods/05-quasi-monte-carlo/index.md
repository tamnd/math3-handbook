---
title: Quasi-Monte Carlo and discrepancy
---

Random points form clumps and leave holes, and their error falls only like $n^{-1/2}$. This chapter replaces them by points that fill the unit cube evenly, and bounds the error by the discrepancy of the points times a variation of the integrand. It builds Halton points, Sobol' nets and lattice rules, proves Roth's lower bound, and randomizes the points so that a confidence interval comes back.

::: figure fig:qmcd-opening {fig=c13-qmcd-opening width=0.95}
Three sets of 256 points in the unit square. Left: independent uniform points, with clumps and holes. Middle: the $16 \times 16$ grid of centres, which has only 16 distinct values in each coordinate. Right: the first 256 Halton points in the bases 2 and 3.
:::

## Goals

After this chapter you can:

- compute the star discrepancy in one variable and the $L^2$ discrepancy by Warnock's formula;
- prove the inequalities of Koksma and of Koksma and Hlawka, and say when the bound is useless;
- compute radical inverses and Sobol' direction numbers, and prove the discrepancy bounds of Halton points and of $(t, m, d)$-nets;
- prove Roth's lower bound $D_2 \ge c \sqrt{\log n}/n$ in the square;
- write the error of a rank-1 lattice rule as a sum over the dual lattice, and prove the error bound of the component-by-component construction;
- randomize a lattice rule or a net to get a confidence interval, and decide with the effective dimension when quasi-Monte Carlo helps.

## Prerequisites

From Chapter 1 you need the crude [[monte-carlo-estimator|Monte Carlo estimator]], the test integrand of @eq:mcin-exp-product, the interval of @thm:mcin-clt-interval and the random rules of @def:mcin-randomized-rule. From N3 you need [[bounded-variation|bounded variation]] in one variable (@def:bv-bounded-variation) and Jordan's decomposition (@thm:bv-jordan). From N6 you need the theorems of Tonelli and Fubini (@thm:fub-tonelli, @thm:fub-fubini), to write a mean as an integral over the levels of a function. You also need sums of the roots of unity, complex exponentials and the Chinese remainder theorem. @sec:qmcd-randomized compares a scrambled net with Latin hypercube sampling from Chapter 3.
