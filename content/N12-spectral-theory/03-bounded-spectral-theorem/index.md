---
title: "The spectral theorem for bounded self-adjoint operators"
---

A self-adjoint matrix is diagonal in an orthonormal basis of eigenvectors, and N7 extended this to compact self-adjoint operators (@thm:cst-spectral). The multiplication operator $M_x$ on $L^2[0, 1]$ is self-adjoint and has no eigenvector at all. Still it is as diagonal as an operator can be: it multiplies by the number $x$ at each point $x$. The discrete Laplacian on $\ell^2(\mathbb{Z})$ has no eigenvector either, and a Fourier series turns it into a multiplication (@fig:spbd-opening).

::: figure fig:spbd-opening {fig=n12-spbd-opening width=0.95}
(a) The function $2 - 2 \cos \theta$ on $[-\pi, \pi]$. (b) The histogram of its values at $20000$ equally spaced points $\theta$, against the arcsine density $1 / (\pi \sqrt{\lambda (4 - \lambda)})$. The values pile up at $0$ and $4$, where the graph is flat.
:::

This chapter proves that every bounded self-adjoint operator is of this kind. It extends the continuous functional calculus of N7 to bounded Borel functions, writes $A = \int \lambda \, dE(\lambda)$ with a measure $E$ whose values are orthogonal projections, and makes $A$ unitarily equivalent to a multiplication operator. The spectral measures of vectors then sort the spectrum into a pure point, an absolutely continuous and a singular continuous part. The last sections treat normal and unitary operators and compute spectral measures with the Lanczos process.

## Goals

After this chapter you can:

- compute the spectral measure of a vector, for matrices, multiplication operators and the discrete Laplacian;
- define $f(A)$ for a bounded Borel function $f$ and use its rules, including strong limits;
- state and prove the spectral theorem in its projection-valued and its multiplication form;
- split a Hilbert space into the pure point, absolutely continuous and singular continuous parts of an operator, and find the three spectra;
- extend the theorem to normal and unitary operators, and find the four spectral projections of the Fourier transform;
- compute moments and Gauss rules of a spectral measure with the Lanczos process.

## Prerequisites

From N7 you need the continuous functional calculus and its consequences (@thm:gelf-functional-calculus, @prop:gelf-spectral-mapping, @prop:gelf-square-root), the spectrum of a self-adjoint and of a normal operator (@thm:sptr-self-adjoint, @thm:sptr-normal-radius). You also need the multiplication operator $M$ (@prop:sptr-multiplication) and the Riesz-Fréchet theorem (@thm:hilb-riesz-frechet). From N6 you need the Riesz representation theorem (@thm:rmk-riesz, @thm:rmk-regular), dominated convergence (@thm:mct-dominated) and the Lebesgue decomposition (@thm:radn-lebesgue-decomposition). From N8 you need Herglotz's theorem (@thm:ltwo-herglotz) and the Hermite basis (@thm:plch-hermite-basis, @cor:plch-eigenvalues). From N3 you need the Stone-Weierstrass theorem (@thm:sw-stone-weierstrass), and from Chapter 1 the spectrum of a multiplication operator (@thm:ubd-multiplication-spectrum).

$\mathcal{H}$ is a complex Hilbert space with the inner product $\langle x, y \rangle$, linear in $y$. N7 writes $H$ and $T$; here $A$ is a bounded self-adjoint operator and $T$ a bounded normal one. From @sec:spbd-multiplication on, $\mathcal{H}$ is separable.
