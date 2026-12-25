---
title: The isoperimetric inequality
---

Among all plane figures with a boundary of the same length, the disc has the largest area. Among all bodies of the same volume, the ball has the least surface. @fig:isop-opening shows five figures with one length. This chapter proves the theorem for all measurable sets in $\mathbb{R}^n$, and it shows that only balls are best.

::: figure fig:isop-opening {fig=n20-isop-opening width=0.95}
Four regular polygons and a disc. Each boundary has the length $2\pi$. The numbers are the areas, and they grow to the area $\pi = 3.142$ of the disc.
:::

There are several proofs, and each has other uses. Symmetrization makes a set more regular step by step. A map between two sets reduces the inequality to the one between the arithmetic and the geometric mean. Sums of sets give it as a derivative. From the theorem we get the best constant in an inequality of Sobolev and the best shape of a drum.

## Goals

After this chapter you can:

- symmetrize a set in a direction, and compare the two perimeters;
- compute the Knothe map between two densities;
- prove the isoperimetric inequality with the best constant, and find all sets with equality;
- prove the inequalities of Brunn and Minkowski and of Prékopa and Leindler;
- go from an inequality for sets to one for functions with the coarea formula;
- compare a function with its symmetric rearrangement, and prove the inequality of Faber and Krahn;
- compute the first variation of the perimeter, with and without a constraint on the volume;
- find the best shape for a perimeter that depends on the direction;
- compute symmetrizations of polygons and the first eigenvalue of a polygon.

## Prerequisites

From N6: Tonelli's theorem and the layer-cake formula (@thm:fub-tonelli, @prop:fub-layer-cake), the convergence theorems (@thm:mct-monotone, @thm:mct-dominated, @thm:mct-fatou), Hölder's inequality (@thm:lsp-holder), and polar coordinates (@thm:cvar-polar). From N2: the inequality of the means (@prop:lag-am-gm). From N3: the inverse and the implicit function theorem (@thm:bder-inverse-function, @thm:bder-implicit-function). From N11: Sobolev spaces (@def:esb-sobolev-space, @prop:esb-local-approximation, @thm:esb-complete) and eigenvalues (@thm:eei-spectrum). From N7: weak limits (@thm:wtop-reflexive-ball, @cor:wtop-lower-semicontinuous).

From Chapter 1: the total variation of a vector measure (@thm:hcov-vector-riesz). From Chapter 3: level sets and tubes (@prop:arco-level-sets, @prop:arco-tubes). From Chapter 6: the perimeter and its semicontinuity (@def:fper-perimeter, @prop:fper-semicontinuous), smooth sets near a set (@cor:fper-smooth-sets), the coarea formula (@thm:fper-coarea), and the structure theorem (@thm:fper-degiorgi).

The notation is that of Chapter 6. In particular $|E|$ is the volume, $P(E)$ the perimeter, $\nu_E$ the outer normal on the reduced boundary $\partial^*E$, and $\rho_\varepsilon$ a mollifier. In this chapter $n \ge 2$, except where the text says otherwise. The boundary of the unit ball has the area $n \omega_n$, so $P(B(x, r)) = n \omega_n r^{n-1}$.
