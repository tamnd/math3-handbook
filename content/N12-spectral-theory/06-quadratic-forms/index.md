---
title: "Quadratic forms and the Friedrichs extension"
---

A drum is a membrane fixed along its edge. Its modes of vibration are the eigenfunctions of $-\Delta$ with $u = 0$ on the boundary, and the squares of its frequencies are the eigenvalues. On an interval Chapter 2 found the self-adjoint operator by its boundary condition. On a region of the plane with a corner this is no longer easy: the domain of the operator is not $H^2$, and it is hard to say which functions it contains. The energy $\int |\nabla u|^2$ of the membrane, however, is easy to write down for every region (@fig:qfrm-opening).

::: figure fig:qfrm-opening {fig=n12-qfrm-opening width=0.95}
The L-shaped region made of three unit squares, with the level lines of its first Dirichlet eigenfunction. The eigenfunction is positive inside and $0$ on the edge. Near the inner corner the level lines bend around the corner, and the eigenfunction grows like $r^{2/3}$ there. The first eigenvalue is about $9.6397$.
:::

This chapter builds self-adjoint operators from energies. An energy is a quadratic form $q(u)$, defined on a dense subspace and bounded below. If the form is closed, it is the form $\langle u, A u \rangle$ of exactly one self-adjoint operator $A$. Every symmetric operator that is bounded below therefore has a self-adjoint extension with the same bound, the Friedrichs extension. For $-\Delta$ on smooth functions with compact support in an open set $U$ this extension is the Dirichlet Laplacian, defined for every open set at once. The chapter then proves that it has compact resolvent when $U$ is bounded, that its heat semigroup preserves positive functions, and that its eigenvalues can be computed from the energy by finite elements.

## Goals

After this chapter you can:

- decide whether a form is closed or closable, and find the closure of the form of a symmetric operator;
- construct the self-adjoint operator of a closed form that is bounded below, and its domain;
- construct the Friedrichs extension of a semibounded symmetric operator, and identify it for $-\frac{d^2}{dx^2}$ and $-\Delta$;
- prove that the Dirichlet Laplacian of a bounded open set has an orthonormal basis of eigenfunctions, and compute the eigenvalues of a box;
- test a heat semigroup for positivity with the criterion of Beurling and Deny, and compare the heat kernels of two regions;
- set up Dirichlet, Neumann and Robin conditions by forms, and compute eigenvalues by finite elements with error bounds from above.

## Prerequisites

From Chapters 1 and 2 you need the Sobolev space of an interval (@ex:ubd-sobolev-interval), closed operators, adjoints and symmetric operators (@def:sadj-adjoint, @def:sadj-self-adjoint). You also need the test for self-adjointness (@prop:sadj-real-point), maximality (@prop:sadj-maximal) and the self-adjoint extensions of $-\frac{d^2}{dx^2}$ (@sec:sadj-extensions). From Chapter 4 you need the spectral theorem and the functional calculus (@thm:spub-spectral, @prop:spub-integral, @prop:spub-spectrum-support) and compact resolvents (@thm:spub-compact-resolvent). From Chapter 5 you need the Euler formula (@prop:ston-euler). From N8 you need Sobolev spaces on $\mathbb{R}^n$ (@def:tdis-sobolev, @thm:tdis-sobolev-embedding) and the heat kernel (@def:fpde-heat-kernel). From N7 you need the Riesz-Fréchet theorem (@thm:hilb-riesz-frechet), and from N6 the Kolmogorov-Riesz theorem (@thm:lsp-kolmogorov-riesz).

$\mathcal{H}$ is a complex Hilbert space with the inner product $\langle x, y \rangle$, linear in $y$. For an operator $A$, $R(z) = (z - A)^{-1}$, and $\hat u(\xi) = \int u(x) e^{-2\pi i x \cdot \xi} \, dx$ is the Fourier transform. A form is written $q(u, v)$, and $q(u) = q(u, u)$.
