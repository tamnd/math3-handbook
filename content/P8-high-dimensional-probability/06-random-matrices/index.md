---
title: Random matrices and epsilon-nets
---

A matrix is a map of a whole space, and its norm is a maximum over a sphere. The inequalities of Chapters 1 to 4 bound one random number at a time. In this chapter they bound the maximum over all directions, for matrices with random entries, random rows or random edges. The first tool is a finite set of points that comes close to every point of the sphere. @fig:rmn-net shows such a set for the disc.

@fig:rmn-opening compares fixed directions with all directions for a random $m \times n$ matrix $A$.

::: figure fig:rmn-opening {fig=p8-rmn-opening width=1.0 panels=2}
One matrix $A$ of $1{,}000 \times 250$ random signs. (a) A histogram of the lengths $\lvert Ax \rvert$ for $250$ independent random unit vectors $x$. (b) A histogram of the $250$ singular values. The dashed lines are at $\sqrt m - \sqrt n$ and $\sqrt m + \sqrt n$, the solid line in each panel is at $\sqrt m$.
:::

The results are of the same form. A large random $m \times n$ matrix with independent light-tailed entries of variance $1$ and $m \ge n$ has, with a probability near $1$, all its singular values in or near the interval from $\sqrt m - \sqrt n$ to $\sqrt m + \sqrt n$. This makes tall random matrices good coordinates for a space of low dimension. It also makes noise in a table small against a signal, so that the eigenvectors of the table show the signal.

## Goals

After this chapter you can:

- bound the covering and packing numbers of a set, by volumes and by counting;
- bound the norm of a random matrix with a net, and say what the union bound costs;
- prove that a tall matrix with independent isotropic sub-Gaussian rows is nearly an isometry;
- treat a quadratic form in independent variables by decoupling, and use the Hanson-Wright inequality;
- bound the change of an eigenvector by the gap, and find two groups in a random network;
- bound the inverse of a square Gaussian matrix;
- compute the largest and the smallest singular value with matrix products and one factorization.

## Prerequisites

Chapter 1: @thm:sgv-equivalence, @prop:sgv-norm, @thm:sgv-hoeffding, @lem:sgv-product, @thm:sgv-bernstein. Chapter 2: @thm:rvd-norm, @def:rvd-isotropic, @def:rvd-sub-gaussian, @lem:rvd-direction. P1: @thm:union-bound, @thm:markov-inequality, @thm:hoeffding. P3: @prop:lind-gaussian-linear, @prop:cexp-independent. A1 and A2: @thm:svd, @thm:norm-sigma, @thm:spectral-real, @cor:man-weyl. N3: @def:cpt-epsilon-net, @thm:cpt-heine-borel. N6: @thm:fub-tonelli, @prop:lsp-jensen.

In this chapter $\lvert x \rvert$ is the Euclidean length, $\lVert A \rVert$ is the largest singular value of $A$, and $\lVert A \rVert_F$ is the Frobenius norm. The singular values of an $m \times n$ matrix are $s_1(A) \ge \cdots \ge s_n(A)$. The letters $C$ and $c$ are positive universal constants, which can change from one statement to the next. A random sign has an index, as in $\varepsilon_1$, and $\varepsilon$ without an index is a small number.

The programs are in `examples/P8/matrices/`.
