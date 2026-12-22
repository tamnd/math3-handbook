---
title: "The spectral theorem for unbounded self-adjoint operators"
---

The operators of physics are unbounded. The Laplacian $-\Delta$ on $H^2(\mathbb{R}^n)$, the oscillator $-\frac{d^2}{dx^2} + 4\pi^2 x^2$ and the momentum $-i \frac{d}{dx}$ are self-adjoint, but none of them is bounded, so Chapter 3 does not apply to them. Yet the Fourier transform turns $-\Delta$ into the multiplication by $4\pi^2 |\xi|^2$ (@prop:sadj-laplacian), and a multiplication operator is as diagonal as an operator can be (@fig:spub-opening).

::: figure fig:spub-opening {fig=n12-spub-opening width=0.95}
(a) The symbol $4\pi^2 \xi^2$ of $-\frac{d^2}{dx^2}$. Its range is $[0, \infty)$, and each level is taken at two points only. The interval $\Omega = [20, 60]$ on the vertical axis has the preimage shaded on the $\xi$ axis. (b) The multiplier $\chi_\Omega(4\pi^2 \xi^2)$ of the spectral projection $E(\Omega)$, the indicator of that preimage.
:::

This chapter proves that every self-adjoint operator is of this kind. It integrates unbounded functions against a projection-valued measure, proves the spectral theorem $A = \int \lambda \, dE(\lambda)$ by the Cayley transform of Chapter 2, and makes $A$ unitarily equivalent to a multiplication by a real function. Then $f(A)$ makes sense for every Borel function $f$, and the heat operators $e^{-tA}$ and the unitary groups $e^{-itA}$ are special cases. The later sections treat families of commuting operators, work out the Laplacian, the half-line and the oscillator, characterize the operators with compact resolvent, and compute $f(-\frac{d^2}{dx^2})$ with the fast Fourier transform.

## Goals

After this chapter you can:

- integrate an unbounded Borel function against a projection-valued measure, and find the domain of the integral;
- state and prove the spectral theorem for an unbounded self-adjoint operator, in its projection-valued and its multiplication form;
- define $f(A)$ for a Borel function $f$, and compute the spectral projections, the spectral measures and the heat operator of $-\Delta$, the momentum and the oscillator;
- decide when two unbounded self-adjoint operators commute, and diagonalize a commuting family at once;
- recognize an operator with compact resolvent by its eigenvalues;
- compute $f(-\frac{d^2}{dx^2})$ on a periodic box and on an interval with the fast Fourier and sine transforms.

## Prerequisites

From Chapters 1 to 3 you need the spectrum of a multiplication operator (@thm:ubd-multiplication-spectrum), adjoints and self-adjointness (@def:sadj-adjoint, @def:sadj-self-adjoint), the Cayley transform (@def:sadj-cayley, @prop:sadj-cayley), and the bounded spectral theorem with its multiplication form and its normal case (@thm:spbd-spectral, @thm:spbd-multiplication-form, @thm:spbd-normal). From N8 you need Plancherel's theorem (@thm:plch-plancherel), the Gaussian (@thm:ftr-gaussian), the Laplacian as a multiplier (@prop:fpde-laplacian-multiplier), the heat kernel (@def:fpde-heat-kernel) and the Hermite basis (@thm:plch-hermite-basis, @prop:uncp-oscillator). From N7 you need the spectral theorem for compact self-adjoint operators (@thm:cst-spectral) and Hilbert-Schmidt operators (@prop:cst-hs-compact). From N6 you need monotone and dominated convergence (@thm:mct-monotone, @thm:mct-dominated).

$\mathcal{H}$ is a complex Hilbert space with the inner product $\langle x, y \rangle$, linear in $y$. $A$ is a self-adjoint operator with domain $D(A)$, $R(z) = (z - A)^{-1}$ is its resolvent, and $\mathcal{F}$ is the Fourier transform with $\hat u(\xi) = \int u(x) e^{-2\pi i x \xi} \, dx$.
