---
title: "Separation of variables and eigenfunction expansions"
---

A thin rod is warm, and both its ends are put into melting ice. How does it cool? @fig:psv-opening shows the answer of this chapter. The temperature at the start is a sum of sine waves. Each wave keeps its shape and only becomes smaller, the short ones much faster than the long ones. After a short time only the longest wave is left.

::: figure fig:psv-opening {fig=n9-psv-opening width=0.95}
A rod $0 < x < 1$ with the ends at $0$ and the start $g = \sin \pi x + \frac35 \sin 2\pi x + \frac25 \sin 3\pi x$. (a) The solution of $u_t = u_{xx}$ at the times $t = 0$, $0.01$, $0.03$ and $0.1$. (b) The three waves of $g$. (c) Their sizes $e^{-\pi^2 t}$, $\frac35 e^{-4\pi^2 t}$ and $\frac25 e^{-9\pi^2 t}$ against the time.
:::

The same idea works for a drum, for a ball, and in the end for every bounded open set. The waves of the set are the eigenfunctions of the Laplacian that vanish on the boundary. They are given by formulas only for a few shapes, but they always exist, and their numbers obey a simple law: the eigenvalues show the volume of the set.

## Goals

After this chapter you can:

- solve the heat equation and the wave equation on an interval by series, and say in which sense the data are taken;
- solve problems on rectangles, discs and balls with sines, Bessel functions and spherical harmonics, and prove that these systems are complete;
- prove that the Laplacian on a bounded open set has a complete orthonormal system of eigenfunctions, which are smooth inside;
- solve the heat equation on such a set, with the rate of decay;
- compare the eigenvalues of different sets, and bound them from above with trial functions;
- prove Weyl's law for the number of eigenvalues, and compute the first eigenvalues on a grid.

## Prerequisites

From N9: harmonic functions, the mean value property, the maximum principle and Weyl's lemma (Chapter 3), Poisson's formula for the ball (Chapter 4), and the maximum principle for the heat equation (Chapter 5). From N4: the eigenvalue problem on an interval, and the functions of Bessel and Legendre. From N7: complete orthonormal systems and the spectral theorem for compact self-adjoint operators. From N3 and N6: the Stone-Weierstrass and Kolmogorov-Riesz theorems, and dense classes in $L^2$. From N8: Fejér's theorem.

Functions are real unless the text says otherwise. We write $\langle u, v \rangle = \int_U u v \, dx$ and $\lVert u \rVert$ for the inner product and the norm of $L^2(U)$. Eigenvalues are listed in increasing order, each one as many times as the dimension of its eigenspace.
