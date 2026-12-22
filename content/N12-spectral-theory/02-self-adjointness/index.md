---
title: "Adjoints, self-adjointness and deficiency indices"
---

In quantum mechanics the momentum of a particle on the interval $[0, 1]$ is the operator $-i \frac{d}{dx}$ on $L^2(0, 1)$. The formula does not fix the operator: Chapter 1 showed that the domain is part of an operator. For every angle $\theta$ the condition $u(1) = e^{i\theta} u(0)$ gives a domain on which $-i \frac{d}{dx}$ has the eigenvalues $\theta + 2\pi k$, $k \in \mathbb{Z}$, and an orthonormal basis of eigenfunctions (@fig:sadj-opening). Each of these operators is a good candidate for the momentum, and they have different spectra. This chapter explains why there are so many, and why on the half-line $[0, \infty)$ there is none and on the whole line exactly one.

::: figure fig:sadj-opening {fig=n12-sadj-opening width=0.85}
The eigenvalues $\theta + 2\pi k$ of $-i \frac{d}{dx}$ with the condition $u(1) = e^{i\theta} u(0)$, for $k = -2, \dots, 1$, as $\theta$ runs over $[0, 2\pi]$. At $\theta = 2\pi$ the set of eigenvalues is again the set at $\theta = 0$. The dots mark the periodic case $\theta = 0$ and the antiperiodic case $\theta = \pi$.
:::

The tool is the adjoint of an operator with a dense domain. An operator is self-adjoint when it equals its adjoint, domains included, and only self-adjoint operators have the spectral theorem of Chapter 4 and the unitary groups of Chapter 5. A symmetric operator, such as $-i \frac{d}{dx}$ on smooth functions with compact support, may have one self-adjoint extension, many, or none. Von Neumann counted them with two numbers, the deficiency indices, and Weyl found a test for the operators of Sturm and Liouville on a half-line.

## Goals

After this chapter you can:

- compute the adjoint of an operator given by a formula and a domain, and use its graph to decide whether the operator is closable;
<!-- mhb:allow W002 the standard name of the property, not a hedge -->
- decide whether a symmetric operator is self-adjoint or essentially self-adjoint by the ranges of $A \pm i$;
<!-- mhb:allow W002 the standard name of the property, not a hedge -->
- prove that multiplication by a real function, $-i \frac{d}{dx}$ on $H^1(\mathbb{R})$, $-\Delta$ on $H^2(\mathbb{R}^n)$ and the oscillator on $C_c^\infty(\mathbb{R})$ are self-adjoint or essentially self-adjoint;
- find the deficiency indices of a differential operator from the square integrable solutions of $A^* u = \pm i u$;
- describe all self-adjoint extensions of a symmetric operator by von Neumann's theorem, as boundary conditions for differential operators;
- decide by Weyl's alternative whether $-\frac{d^2}{dx^2} + q$ on a half-line needs a condition at infinity.

## Prerequisites

From Chapter 1 you need operators with a domain (@def:ubd-operator), multiplication operators (@prop:ubd-multiplication-dense), closable operators and the closure (@def:ubd-closable, @def:ubd-closure, @prop:ubd-closable-criterion). You also need cores (@def:ubd-core, @prop:ubd-laplacian-core), the spectrum of a closed operator (@def:ubd-spectrum) and the spectrum of a multiplication operator (@thm:ubd-multiplication-spectrum). From N7 you need closed operators (@def:omap-closed-operator), the theorem of Hellinger and Toeplitz (@thm:omap-hellinger-toeplitz), the theorem of Riesz and Fréchet (@thm:hilb-riesz-frechet). You also need orthogonal decomposition (@thm:hilb-decomposition), the adjoint of a bounded operator (@def:sptr-hilbert-adjoint) and its kernel and range (@prop:sptr-kernel-range). From N8 you need Plancherel's theorem (@thm:plch-plancherel), the Sobolev spaces $H^s(\mathbb{R}^n)$ (@def:tdis-sobolev, @prop:tdis-sobolev-integer), $-\Delta$ as a multiplier (@prop:fpde-laplacian-multiplier), the oscillator (@prop:uncp-oscillator) and the Hermite basis (@thm:plch-hermite-basis). Section 2.8 solves linear differential equations with the theorem of Picard and Lindelöf from N3 (@thm:cmap-picard-lindelof).

The Hilbert space $\mathcal{H}$ is complex, and its inner product $\langle x, y \rangle$ is linear in $y$ and conjugate linear in $x$, as in N7. On $L^2$ it is $\langle f, g \rangle = \int \overline{f} g$. An operator $A$ has the domain $D(A)$, the range $\operatorname{ran} A$ and the kernel $\ker A$. We write $A \subset B$ when $B$ is an extension of $A$, and $\bar A$ for the closure. For a closed $A$ and $z \in \rho(A)$, $R(z) = (z - A)^{-1}$. The Fourier transform is $\hat f(\xi) = \int f(x) e^{-2\pi i x \cdot \xi} \, dx$, so $-\Delta$ is the multiplier $4\pi^2 |\xi|^2$. As in Chapter 1, $H^1(a, b)$ for a bounded interval is the space of the functions $u(x) = c + \int_a^x v$ with $v \in L^2(a, b)$, and $u' = v$; $H^2(a, b)$ is the space of the $u \in H^1(a, b)$ with $u' \in H^1(a, b)$.
