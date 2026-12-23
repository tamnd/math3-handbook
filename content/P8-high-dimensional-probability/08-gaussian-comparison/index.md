---
title: "Gaussian comparison: Slepian, Sudakov-Fernique and Gordon"
---

A finite set $T$ of points in $\mathbb{R}^n$ and one Gaussian vector $g$ give the random variables $\langle g, t \rangle$, $t \in T$. How large is the largest of them in the mean? For most sets this number has no formula. But we can compare two sets.

@fig:gcp-opening shows two sets of three points with the same vector $g$.

::: figure fig:gcp-opening {fig=p8-gcp-opening width=0.95 panels=2}
Two triangles with equal sides and one Gaussian vector $g$, an arrow that starts at the centre $0$ of the triangle. The number $\langle g, t_i \rangle$ is $\lvert g \rvert$ times the position of the foot of $t_i$ on the line of $g$. The mean of the largest number is $0.48$ for the triangle in (a) and $1.20$ for the one in (b).
:::

If the points move apart, then the mean of the largest variable grows. The proof joins the two families of variables by a path of Gaussian vectors and finds the sign of a derivative. The result bounds random matrices with the constant $1$. It also leads to a size of a set, the Gaussian width, and a random subspace of a small dimension misses a set of small width with high probability.

## Goals

After this chapter you can:

- write a finite Gaussian family as a set of points with its canonical metric;
- compare Gaussian vectors by interpolation and integration by parts;
- use the inequalities of Slepian, of Sudakov and Fernique, and of Gordon;
- bound the extreme singular values of a Gaussian matrix with the constant $1$;
- bound a supremum from below by a covering number;
- show with the Gaussian width that a random subspace misses a set;
- estimate the width of a finite set with an error bar.

## Prerequisites

Chapter 1: @prop:sgv-maximum, @prop:sgv-gaussian-maximum. Chapter 2: @eq:rvd-mean-length. Chapter 5: @thm:lsi-herbst, @thm:lsi-poincare. Chapter 6: @eq:rmn-extreme, @def:rmn-covering, @prop:rmn-packing, @prop:rmn-volume. P3: @def:lind-gaussian-vector, @prop:lind-gaussian-linear, @def:brown-gaussian-process. A1 and A2: @lem:weyl-singular, @thm:spec-square-root. N1: @thm:mean-value. N6: @thm:mct-dominated, @thm:mct-monotone, @thm:mct-parameter-derivative, @thm:fub-fubini, @prop:fub-layer-cake, @thm:lsp-riesz-fischer. N7: @thm:hahn-norming.

In this chapter $T$ is a set and $t$ a point of it. The parameter of a path is $u$, and $\tau$ is a level for a random variable. The vectors $g$ and $h$ are standard Gaussian, and $\lVert X \rVert_{L^2} = (\mathbb{E} X^2)^{1/2}$. We write $a_k$ for the mean length of a standard Gaussian vector in $\mathbb{R}^k$. The letters $C$ and $c$ are positive universal constants.

The programs are in `examples/P8/comparison/`.
