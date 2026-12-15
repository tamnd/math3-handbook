---
title: Pell's equation
---

Which squares are one more than twice a square? Trying small numbers gives $3^2 = 2 \cdot 2^2 + 1$ and $17^2 = 2 \cdot 12^2 + 1$, and between them $7^2 = 2 \cdot 5^2 - 1$ misses by one in the other direction. The pairs $(x, y)$ are lattice points on the hyperbolas $x^2 - 2y^2 = \pm 1$ in @fig:pell-opening. The fractions $1/1$, $3/2$, $7/5$, $17/12$ are the convergents of $\sqrt 2$.

::: figure fig:pell-opening {fig=t1-pell-opening width=0.8}
The hyperbolas $x^2 - 2y^2 = 1$ (blue) and $x^2 - 2y^2 = -1$ (orange) with their first lattice points. Both approach the dashed line $y = x/\sqrt 2$, and the points alternate between them: $(1, 1)$, $(3, 2)$, $(7, 5)$, then $(17, 12)$ beyond the picture.
:::

The equation $x^2 - d y^2 = 1$ is Pell's equation. It has a history of more than a thousand years, from Brahmagupta and Bhaskara II in India to Fermat, Euler and Lagrange. Its least solution can be enormous: for $d = 61$ it is $x = 1766319049$. This chapter shows that the equation always has a solution, finds the least one from the continued fraction of $\sqrt d$, and builds all others from it.

## Goals

After this chapter you can:

- compose two solutions of $x^2 - d y^2 = 1$ into a third, and read solutions as numbers $x + y\sqrt d$ of norm 1;
- find the fundamental solution from the period of $\sqrt d$, and prove that it exists;
- write every solution as a power of the fundamental one, and compute the solutions by a recurrence;
- run Bhaskara's chakravala method by hand;
- decide when $x^2 - d y^2 = -1$ has a solution, and describe the solutions of $x^2 - d y^2 = N$.

## Prerequisites

Chapter 7 is the main prerequisite: [[cf-convergent|convergents]] and their recurrence (@thm:cfr-recurrence), Legendre's criterion (@thm:cfr-legendre-criterion), and the integer expansion of $\sqrt d$ with its period (@prop:cfr-sqrt-algorithm, @prop:cfr-galois). From F1 you need [[bezout-identity|Bézout's identity]] and [[proof-by-induction|induction]]. @sec:pell-general uses the supplementary law for $-1$ from Chapter 3 (@thm:qres-supplements).
