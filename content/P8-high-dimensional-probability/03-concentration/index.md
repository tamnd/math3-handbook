---
title: Concentration of measure on the sphere and in Gauss space
---

On the Earth, the zone between the heights $-\frac1{10}$ and $\frac1{10}$ of the radius around the equator has $10$ percent of the area. On the unit sphere of $\mathbb{R}^{1000}$ the same zone $\lvert x_1 \rvert \le \frac1{10}$ has $99.8$ percent of the measure. No direction is special, so the same is true for the zone around each other equator. @fig:cms-opening shows random points of the sphere in four dimensions.

::: figure fig:cms-opening {fig=p8-cms-opening width=1.0 panels=4}
The zone $\lvert x_1 \rvert \le \frac1{10}$ of the sphere in $\mathbb{R}^n$ for $n = 3$, $30$, $100$ and $1{,}000$. The vertical axis is $x_1$, the horizontal axis is the length of the other coordinates with a random sign, and each panel shows $200$ random points. The zone has the measures $0.100$, $0.408$, $0.680$ and $0.998$.
:::

The coordinate $x_1$ is one function on the sphere, and Chapter 2 treated it with the length of a Gaussian vector. This chapter proves the same for every function that does not change fast. If $f$ changes by at most $\lvert x - y \rvert$ between the points $x$ and $y$, then $f$ is close to one number on most of the space. The proof does not ask for a formula for $f$ or for the law of its values.

## Goals

After this chapter you can:

- bound the measure of a cap of the sphere, and compute it for each dimension;
- translate between two statements: large sets have large neighborhoods, and Lipschitz functions are almost constant;
- prove the concentration of a Lipschitz function of a Gaussian vector by the rotation of two independent copies;
- carry the concentration to the sphere, to the cube and to the ball by Lipschitz maps;
- project $N$ points to a space whose dimension has the order $\log N$, with small changes of all distances;
- find the scale of the fluctuations of a norm of a Gaussian vector, and see where concentration fails.

## Prerequisites

From Chapter 1 you need the norm $\lVert \cdot \rVert_{\psi_2}$ and its four descriptions (@def:sgv-psi2, @thm:sgv-equivalence). From Chapter 2 you need the length and the direction of a Gaussian vector (@ex:rvd-gaussian-length, @lem:rvd-direction). From P1 you need the median (@sec:rv-quantiles), Chernoff's bound (@thm:chernoff-bound) and the union bound (@thm:union-bound). From P3 you need Gaussian vectors (@def:lind-gaussian-vector, @prop:lind-gaussian-linear, @prop:lind-uncorrelated-independent) and the inequality for bounded differences (@prop:mart-azuma). From N6 you need the surface measure (@def:cvar-surface-measure), polar coordinates (@thm:cvar-polar), Jensen's inequality (@prop:lsp-jensen), Tonelli's theorem (@thm:fub-tonelli), dominated convergence (@thm:mct-dominated) and the derivative of an integral with a parameter (@thm:mct-parameter-derivative). From N3 you need metric spaces and [[lipschitz-map|Lipschitz maps]].

A function $f$ is $L$-Lipschitz if $\lvert f(x) - f(y) \rvert \le L \, d(x, y)$ for all $x$ and $y$. On $\mathbb{R}^n$ and on its subsets, $d$ is the Euclidean distance $\lvert x - y \rvert$ unless the text names another one. As before, $g$ is a standard Gaussian vector, $\theta$ is uniform on $S^{n-1}$ with the law $\sigma_{n-1}$, and $C$ and $c$ are positive universal constants. We write $\gamma^n$ for the law of $g$ and $\Phi$ for the distribution function of $N(0, 1)$.

The programs are in `examples/P8/concentration/`.
