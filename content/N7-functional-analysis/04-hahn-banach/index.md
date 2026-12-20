---
title: "The Hahn-Banach theorem"
---

On the plane, let $M$ be the first axis and let $f(t, 0) = t$. For each of the norms $\lVert \cdot \rVert_1$, $\lVert \cdot \rVert_2$ and $\lVert \cdot \rVert_\infty$ we have $\lVert (t, 0) \rVert = |t|$, so $f$ has the norm $1$ on $M$. Which functionals $F(x, y) = x + c y$ on the whole plane extend $f$ with the same norm $1$? The answer depends on the norm. @fig:hahn-opening shows it.

::: figure fig:hahn-opening {fig=n7-hahn-opening width=0.95}
The unit balls of $\lVert \cdot \rVert_1$, $\lVert \cdot \rVert_2$ and $\lVert \cdot \rVert_\infty$, and the lines $x + c y = 1$ through $(1, 0)$ that leave the ball on one side. For $\lVert \cdot \rVert_1$ each $c \in [-1, 1]$ gives such a line. For the other two norms only $c = 0$ does.
:::

The functional $F$ has the norm $1$ exactly when the line $F = 1$ touches the unit ball at $(1, 0)$ and does not cut through it. The ball of $\lVert \cdot \rVert_1$ has a corner at $(1, 0)$, so a whole segment of values $c$ is allowed. The other two balls are smooth at $(1, 0)$, or flat around it, and only $c = 0$ is allowed. In each case at least one extension exists.

This chapter proves that an extension with the same norm always exists, on each subspace of each normed space. This is the Hahn-Banach theorem. It has an analytic form, which extends a functional below a sublinear functional, and a geometric form, which separates two convex sets by a closed hyperplane. The two forms give most of the duality of the later chapters. They show that a normed space has enough functionals to separate its points, that a space sits isometrically in its bidual, and that $\ell^\infty$ has a functional that $\ell^1$ does not give.

## Goals

After this chapter you can:

- find all the extensions of a functional with the same norm in a space of finite dimension, by the interval of the one-step extension;
- prove the Hahn-Banach theorem by Zorn's lemma, and without it in a separable space;
- find a functional that attains the norm of a vector, and compute the distance to a closed subspace from its annihilator;
- embed a normed space isometrically in its bidual, and get its completion as a closure there;
- compute the Minkowski functional of a convex set, and separate two convex sets by a closed hyperplane;
- build a Banach limit, and use it to show that the dual of $\ell^\infty$ is larger than $\ell^1$.

## Prerequisites

From A2 you need Zorn's lemma (@thm:fld-zorn), dual spaces and the evaluation map into the double dual (@def:dual-space, @def:dual-evaluation-map), and annihilators (@def:dual-annihilator). From N3 you need normed spaces, bounded linear maps and the operator norm (@def:nsp-normed-space, @def:nsp-bounded-operator, @def:nsp-operator-norm), and the facts about finite dimension in @cor:nsp-finite-dim. From Chapter 1 you need the spaces $\ell^p$, $c$ and $c_0$, the completion (@thm:bsp-completion) and complemented subspaces (@def:bsp-complemented). From Chapter 3 you need the dual $X^*$ of a normed space (@def:bop-dual) and the duals of $\ell^1$, $\ell^p$ and $c_0$.

The scalars are real, as in the earlier chapters, except in the part of Section 4.2 on complex spaces. A functional on a normed space means a linear functional; we say bounded when it is bounded.
