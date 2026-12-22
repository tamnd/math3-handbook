---
title: "Nondivergence equations and the Krylov-Safonov theorem"
---

A trader and a dealer play a game. In each second the trader moves a point in the plane by a random step, and the dealer chooses how wide the step is in each direction. He may choose anew at each place, by any rule, as long as no direction gets less than one unit of variance and none more than five. The point starts in the middle of a room. What is the probability that it leaves through the east door?

This probability $u(x)$, as a function of the starting point $x$, solves $\sum_{i,j} a_{ij} \, \partial_{ij} u = 0$. The matrix $A(x)$ is the choice of the dealer. Nothing says that it is continuous. Yet two starting points close to each other have nearly the same chances, and the bound does not depend on the dealer. This is the theorem of Krylov and Safonov, and it is the goal of this chapter.

::: figure fig:eks-opening {fig=n11-eks-opening width=0.95}
A matrix with a jump at one point, in dimension $3$. (a) Two solutions of $A : D^2 u = 0$ in the unit ball with the value $0$ on the boundary, along a diameter: $u = 0$ and $u = |x|^{0.6} - 1$. (b) The matrix $A = I + 4 \, \frac{x \otimes x}{|x|^2}$ in a plane through $0$. The axes of each ellipse are proportional to the roots of the eigenvalues, $\sqrt5$ along the ray and $1$ across it.
:::

The equations of Chapters 3, 4 and 9 have divergence form. There one multiplies by a test function and integrates by parts. Here this is not possible, and we need another way to measure a solution. It is geometric. Lay planes on the graph of $u$ from above and look where they touch. The slopes of these planes fill a ball, and the volume of this ball bounds $u$ by the equation.

From this one idea, found by Alexandrov, we get a maximum principle for functions in $W^{2,n}$, then the solution of the Dirichlet problem, and then, with cubes from Chapter 7, Harnack's inequality. In the last part we see why this matters for equations such as $F(D^2 u) = 0$, and we build a scheme for the computer that keeps the maximum principle.

## Goals

After this chapter you can:

- say in which space a solution of an equation without divergence form is unique, and give an example where it is not;
- bound a function by the $L^n$ norm of $Lu$, with the contact set and its slopes;
- solve $Lu = f$ in $W^{2,p}$ for continuous $a_{ij}$ and $p \ge n$;
- pass from an estimate on one cube to all scales with a covering lemma;
- prove Harnack's inequality and Hölder continuity with constants that depend only on $n$, $a_0$ and $a_1$;
- decide which matrices a stencil of nine points can treat.

## Prerequisites

From Chapters 1 and 2: mollification (@prop:esb-local-approximation), powers of $|x|$ (@prop:esb-powers) and the embedding theorem (@thm:esm-embedding). From Chapter 5: the comparison principle @cor:emx-comparison and its discrete form @prop:emx-discrete. From Chapter 6: the method of continuity (@thm:esc-continuity) and @lem:esc-absorb. From Chapter 7: strong solutions, stopping cubes (@lem:ecz-stopping-cubes) and the estimates @thm:ecz-global and @thm:ecz-solvability. From N6: the change of variables (@thm:cvar-change-of-variables), Sard's theorem (@thm:cvar-sard) and the layer-cake formula (@prop:fub-layer-cake).

We write $A : D^2 u = \sum_{i,j} a_{ij} \, \partial_{ij} u$. Since $D^2 u$ is symmetric, only the symmetric part of $A$ matters, and in this chapter $A$ is always symmetric. The bounds $a_0$ and $a_1$ are those of @eq:ewk-elliptic: all eigenvalues of $A(x)$ are between $a_0 > 0$ and $a_1$. $|E|$ is the measure of $E$, and $\omega_n = |B_1|$. We write $V \Subset U$ if $V$ is open and $\bar V$ is a compact subset of $U$, and $W^{2,p}_{\mathrm{loc}}(U)$ for the functions that are in $W^{2,p}(V)$ for each $V \Subset U$.
