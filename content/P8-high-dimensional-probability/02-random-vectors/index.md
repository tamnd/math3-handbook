---
title: Random vectors in high dimensions
---

Draw $1{,}000$ independent standard normal numbers and write them as one vector $g$. Its length is a sum of $1{,}000$ random squares under a root, so it could be almost anything. It is not. The length is between $28$ and $36$ with a probability above $0.99999$, and its standard deviation is $0.71$. A second vector, drawn in the same way, is almost orthogonal to the first. @fig:rvd-opening compares the lengths in three dimensions.

::: figure fig:rvd-opening {fig=p8-rvd-opening width=1.0 panels=2}
The length $\lvert g \rvert$ of $4{,}000$ standard Gaussian vectors in dimension $n$. (a) Each column of points has the $\lvert g \rvert$ of one sample, for $n = 2$, $20$ and $1{,}000$. The means are $1.25$, $4.42$ and $31.6$. (b) The same lengths, divided by $\sqrt n$. For $n = 1{,}000$ they are all close to $1$.
:::

In the plane a Gaussian cloud is most dense at the origin, and most points are not far from it. In dimension $1{,}000$ the density is still largest at the origin, but no point of the sample is near it. The points are in a thin shell. This chapter measures the thickness of the shell for many laws, and it finds which of them behave like the Gaussian law in every direction. The one-dimensional bounds of Chapter 1 do the work: a length and a projection are each one random variable.

## Goals

After this chapter you can:

- bound the distance of $\lvert X \rvert$ from $\sqrt n$ for independent coordinates, with a constant that does not depend on $n$;
- decide whether a random vector is isotropic, and make it isotropic by a linear map;
- compute or bound the sub-Gaussian norm of a random vector, for the sphere, the cube, the Gaussian law and a random vector of a basis;
- derive the law of some coordinates of a random point of the sphere, and prove that it tends to a Gaussian law;
- show that $\mathbb{R}^n$ has exponentially many directions that are almost orthogonal;
- prove Grothendieck's inequality with Krivine's constant, and round unit vectors to signs;
- draw random points of the sphere and of the ball.

## Prerequisites

From Chapter 1 you need the norms $\lVert \cdot \rVert_{\psi_2}$ and $\lVert \cdot \rVert_{\psi_1}$, the norm of a sum (@prop:sgv-sum) and Bernstein's inequality (@thm:sgv-bernstein). From N6 you need polar coordinates in $\mathbb{R}^n$ (@thm:cvar-polar) and the theorems of Tonelli (@thm:fub-tonelli) and dominated convergence (@thm:mct-dominated). From P3 you need Gaussian vectors (@def:lind-gaussian-vector, @prop:lind-gaussian-linear). From A1 and A2 you need symmetric matrices (@thm:spectral-real, @thm:spec-square-root), and tensors help in one proof (@def:tp-tensor-product).

In this chapter $\lvert x \rvert$ is the Euclidean length of $x \in \mathbb{R}^n$, and $g$ is a standard Gaussian vector: its $n$ coordinates are independent with the law $N(0, 1)$. The letters $C$ and $c$ are positive universal constants, which do not depend on the dimension $n$ or on the law. They can change from one statement to the next.

The programs are in `examples/P8/vectors/`.
