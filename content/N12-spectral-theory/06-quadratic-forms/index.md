---
title: "Quadratic forms and the Friedrichs extension"
---

The modes of a drum are the eigenfunctions of $-\Delta$ with $u = 0$ on the boundary. On a region with an inner corner the domain of the operator is not contained in $H^2$, but the energy $\int |\nabla u|^2$ is easy to write down (@fig:qfrm-opening).

::: figure fig:qfrm-opening {fig=n12-qfrm-opening width=0.95}
The L-shaped region made of three unit squares, with the level lines of its first Dirichlet eigenfunction. Near the inner corner the eigenfunction grows like $r^{2/3}$. The first eigenvalue is about $9.6397$.
:::

This chapter builds self-adjoint operators from energies. A closed form bounded below is $\langle u, A u \rangle$ for exactly one self-adjoint $A$, so every semibounded symmetric operator has a Friedrichs extension. For $-\Delta$ on $C_c^\infty(U)$ it is the Dirichlet Laplacian, with compact resolvent for bounded $U$ and a positive heat semigroup, and finite elements compute its eigenvalues.

## Goals

After this chapter you can:

- decide whether a form is closed or closable;
- construct the operator of a closed form and the Friedrichs extension of a semibounded symmetric operator;
- prove that the Dirichlet Laplacian of a bounded open set has an orthonormal basis of eigenfunctions;
- test a heat semigroup for positivity by the criterion of Beurling and Deny;
- set up Dirichlet, Neumann and Robin conditions by forms, and compute eigenvalues by finite elements.

## Prerequisites

Self-adjoint operators and the extensions of $-\frac{d^2}{dx^2}$ (@sec:sadj-extensions), the spectral theorem (@thm:spub-spectral) with compact resolvents, the Euler formula (@prop:ston-euler), Sobolev spaces on $\mathbb{R}^n$ (@def:tdis-sobolev), the Riesz-Fréchet theorem and the Kolmogorov-Riesz theorem.

$\mathcal{H}$ is a complex Hilbert space with the inner product $\langle x, y \rangle$, linear in $y$. For an operator $A$, $R(z) = (z - A)^{-1}$, and $\hat u(\xi) = \int u(x) e^{-2\pi i x \cdot \xi} \, dx$ is the Fourier transform. A form is written $q(u, v)$, and $q(u) = q(u, u)$.
