---
title: "Maximum principles for general operators"
---

In a room without a heater the warmest place is at a wall. This is the maximum principle for $-\Delta u = 0$. Now let a material in the room produce heat, and more heat where it is warmer: $-u'' = \mu u + 1$ on a rod $(0, 1)$ with cold ends. For small $\mu$ the temperature is positive inside. For $\mu = 12$ the equation still has a solution, but the solution is negative everywhere, although heat is produced at each point. What was lost between $\mu = 8$ and $\mu = 12$?

::: figure fig:emx-opening {fig=n11-emx-opening width=0.95}
The solution of $-u'' - \mu u = 1$ on $(0, 1)$ with $u(0) = u(1) = 0$. It is $u = \frac1\mu \big( \cos(\sqrt\mu \, (x - \frac12)) / \cos \frac{\sqrt\mu}2 - 1 \big)$ for $\mu > 0$. (a) $\mu = 0$ and $\mu = 8$: positive, with the values $0.125$ and $0.677$ in the middle. (b) $\mu = 12$: negative, with the value $-0.602$ in the middle. In between, at $\mu = \pi^2$, there is no solution.
:::

A maximum principle bounds a solution by its boundary values without a formula for the solution. We prove it for operators with variable coefficients, a drift term and a term $cu$. The sign of $c$ decides. Then we use it for uniqueness, for bounds of $u$ and $\nabla u$, for symmetry, and for the existence of solutions of nonlinear equations.

## Goals

After this chapter you can:

- prove the weak and the strong maximum principle, and say what the sign of $c$ does in each step;
- bound a solution with a comparison function that you construct, and its gradient by Bernstein's method;
- save the principle for $c < 0$ in thin domains, in small domains, and where a positive supersolution exists;
- prove uniqueness of weak solutions with a bounded drift term;
- prove with moving planes that positive solutions in a ball are radial;
- solve a nonlinear equation between a subsolution and a supersolution, on paper and on a grid.

## Prerequisites

From N9: the maximum principle and Hopf's lemma for the Laplacian (@thm:plp-strong-maximum, @thm:plp-hopf), the Newtonian potential (@thm:pgn-newtonian), and the first eigenfunction (@prop:psv-first). From Chapters 1 to 3: truncation (@lem:esb-truncation, @prop:esb-zero-rules), the inequality @thm:esm-sobolev, weak solutions (@def:ewk-weak-solution) and the Fredholm alternative (@thm:ewk-fredholm). A reader who skips @sec:emx-strong and @sec:emx-negative needs from them only @cor:emx-positive, @lem:emx-volume with its proof, and @prop:emx-small-volume with the remark after it. The last two use only Chapters 1 to 3.

$U$ is a nonempty open subset of $\mathbb{R}^n$, and $V \Subset U$ means that $\bar V$ is a compact subset of $U$. The norm of $L^2(U)$ is $\lVert \cdot \rVert$, and $|E|$ is the measure of a set $E$. We write $u_+ = \max(u, 0)$ and $u_- = \max(-u, 0)$, so $u = u_+ - u_-$. For a bounded drift $b$ we write $\lVert b \rVert_\infty$ for the supremum of $|b|$ in $U$. The numbers $a_0$ and $a_1$ are the bounds of ellipticity in @eq:ewk-elliptic, and $\lambda_1$ is the first Dirichlet eigenvalue of $-\Delta$ in $U$.
