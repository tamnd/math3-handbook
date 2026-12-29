---
title: Fenchel-Rockafellar duality
---

Draw the parabola $f(x) = \frac12 (x - 2)^2$ and the upside down V of $-g(x) = -\lvert x \rvert$. The least vertical distance between the graphs is $\frac32$, at $x = 1$. A line of slope $y$ under $f$ and a parallel line over $-g$ are at most $\frac32$ apart, and for the slope $-1$ exactly $\frac32$ (@fig:frdl-fenchel). In terms of conjugates,
$$ \min_{x \in \mathbb{R}} \big( f(x) + g(x) \big) = \max_{y \in \mathbb{R}} \big( -f^*(y) - g^*(-y) \big) = \frac32 . $$

::: figure fig:frdl-fenchel {fig=c17-frdl-fenchel width=0.95}
The parabola $f(x) = \frac12 (x - 2)^2$ and the V given by $-g(x) = -\lvert x \rvert$. (a) The tangent of slope $-1$ under $f$ and the parallel line over $-g$ are $\frac32$ apart, the least distance between the graphs. (b) For the slope $-\frac12$ the lines are only $\frac78$ apart.
:::

This chapter proves the equality for convex problems in infinite dimension, with a hypothesis that makes the maximum exist. One construction gives all the duals: perturb the problem, and conjugate the value function. It also gives Lagrange multipliers, Sion's minimax theorem, the dual of optimal transport and an error bound for an elliptic equation.

The programs are in `examples/C17/tvdual/`.

## Goals

After this chapter you can:

- build the dual of a convex problem from a perturbation, and prove weak duality;
- decide whether there is a duality gap from the lower semicontinuity of the value function, and read the dual solutions as subgradients of it;
- state and prove the Fenchel-Rockafellar theorem, and use it for distances, sums and compositions;
- prove the Robinson-Ursescu theorem and use it to get the Attouch-Brezis condition;
- get Lagrange multipliers in an ordered space from a Slater point, and see why they can fail without one;
- prove Sion's minimax theorem;
- compute the duals of total variation denoising, optimal transport and the Dirichlet problem, and check a solution by its duality gap;
- state and prove Toland's duality for a difference of convex functions.

## Prerequisites

From Chapter 1: dual pairs (@def:csep-dual-pair), the core (@def:csep-core, @thm:csep-core) and Mazur's theorem (@cor:csep-mazur). From Chapter 2: closures (@prop:lcvf-closure, @prop:lcvf-improper), continuity (@thm:lcvf-lipschitz), conjugates (@def:lcvf-conjugate), the Fenchel-Moreau theorem (@thm:lcvf-fenchel-moreau, @cor:lcvf-closed-hull) and the conjugate of a sum (@cor:lcvf-sum-conjugate). From Chapter 3: subdifferentials (@def:cvsd-subdifferential, @thm:cvsd-max-formula, @prop:cvsd-inverse).

From C4: linear programming duality (@thm:lpsx-duality) and the Lagrange dual (@thm:kkt-convex-slater). From N7: the Hahn-Banach theorem (@thm:hahn-dominated, @thm:hahn-norming), the Riesz-Fréchet theorem (@thm:hilb-riesz-frechet), the space $H^1_0$ (@prop:hilb-h01), the dual of $L^1$ (@thm:refl-l1-dual) and the Banach-Alaoglu theorem (@thm:wtop-alaoglu). From N6 the Riesz representation theorem (@thm:rmk-riesz) and absolute continuity (@thm:ldiff-ftc).
