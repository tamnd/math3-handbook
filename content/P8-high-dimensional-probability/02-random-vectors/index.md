---
title: Random vectors in high dimensions
---

Draw $1{,}000$ independent standard normal numbers and write them as one vector $g$. Its length is the root of a sum of $1{,}000$ random squares, but it is almost constant. It is between $28$ and $36$ with a probability above $0.99999$, and its standard deviation is $0.71$. A second vector, drawn in the same way, is almost orthogonal to the first. @fig:rvd-opening compares the lengths for three values of the dimension.

::: figure fig:rvd-opening {fig=p8-rvd-opening width=1.0 panels=2}
The length $\lvert g \rvert$ of $150$ standard Gaussian vectors in each of the dimensions $n = 2$, $20$ and $1{,}000$. (a) The lengths, with short lines at the means $1.25$, $4.42$ and $31.6$. (b) The same lengths and means, divided by $\sqrt n$. For $n = 1{,}000$ they are all close to $1$.
:::

In the plane most points of a Gaussian cloud are not far from the origin. In dimension $1{,}000$ no point of the sample is near it, and the points are in a thin shell. This chapter measures the shell for many laws, and it finds which laws behave like the Gaussian law in every direction.

## Goals

After this chapter you can:

- bound the distance of $\lvert X \rvert$ from $\sqrt n$ for independent coordinates, with a constant that does not depend on $n$;
- decide whether a random vector is isotropic, and make it isotropic by a linear map;
- compute or bound the sub-Gaussian norm of a random vector, for the sphere, the cube, the Gaussian law and a random vector of a basis;
- derive the law of some coordinates of a random point of the sphere, and prove that it tends to a Gaussian law;
- show that $\mathbb{R}^n$ has exponentially many almost orthogonal directions;
- prove Grothendieck's inequality, and round unit vectors to signs.

## Prerequisites

From Chapter 1 you need the norms $\lVert \cdot \rVert_{\psi_2}$ and $\lVert \cdot \rVert_{\psi_1}$, the norm of a sum (@prop:sgv-sum) and Bernstein's inequality (@thm:sgv-bernstein). From N6 you need the change of variables (@thm:cvar-change-of-variables) with polar coordinates (@thm:cvar-polar), Jensen's inequality (@prop:lsp-jensen), and the theorems of Tonelli (@thm:fub-tonelli) and of monotone and dominated convergence (@thm:mct-monotone, @thm:mct-dominated). From P1 you need Hoeffding's inequality (@thm:hoeffding) and the union bound (@thm:union-bound). From P3 you need Gaussian vectors (@def:lind-gaussian-vector, @prop:lind-gaussian-linear). One solution uses characteristic functions (@prop:chf-vector-uniqueness) and Prokhorov's theorem (@thm:wconv-prokhorov). From A1 and A2 you need symmetric matrices (@thm:spectral-real, @thm:spec-square-root), and one proof uses tensors (@def:tp-tensor-product).

In this chapter $\lvert x \rvert$ is the Euclidean length, and $g$ is a standard Gaussian vector: its $n$ coordinates are independent with the law $N(0, 1)$. The letters $C$ and $c$ are positive universal constants. They do not depend on $n$ or on the law, and they can change from one statement to the next.

The programs are in `examples/P8/vectors/`.
