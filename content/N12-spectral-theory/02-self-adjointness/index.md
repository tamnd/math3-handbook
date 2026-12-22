---
title: "Adjoints, self-adjointness and deficiency indices"
---

In quantum mechanics the momentum of a particle on the interval $[0, 1]$ is the operator $-i \frac{d}{dx}$ on $L^2(0, 1)$. The formula does not fix the operator: Chapter 1 showed that the domain is part of an operator. For every angle $\theta$ the condition $u(1) = e^{i\theta} u(0)$ gives a domain on which $-i \frac{d}{dx}$ has the eigenvalues $\theta + 2\pi k$, $k \in \mathbb{Z}$, and an orthonormal basis of eigenfunctions (@fig:sadj-opening). Each of these operators is a good candidate for the momentum, and they have different spectra. This chapter explains why there are so many, and why on the half-line $[0, \infty)$ there is none and on the whole line exactly one.

::: figure fig:sadj-opening {fig=n12-sadj-opening width=0.85}
The eigenvalues $\theta + 2\pi k$ of $-i \frac{d}{dx}$ with the condition $u(1) = e^{i\theta} u(0)$, for $k = -2, \dots, 1$, as $\theta$ runs over $[0, 2\pi]$. At $\theta = 2\pi$ the set of eigenvalues is again the set at $\theta = 0$. The dots mark the periodic case $\theta = 0$ and the antiperiodic case $\theta = \pi$.
:::

The tool is the adjoint of an operator with a dense domain. Only operators that equal their adjoint, domains included, have the spectral theorem of Chapter 4. A symmetric operator may have one self-adjoint extension, many, or none. Von Neumann counted them by the deficiency indices, and Weyl found a test for Sturm-Liouville operators on a half-line.

## Goals

After this chapter you can:

- compute the adjoint of an operator given by a formula and a domain, and use its graph to decide whether the operator is closable;
<!-- mhb:allow W002 the standard name of the property, not a hedge -->
- decide whether a symmetric operator is self-adjoint or essentially self-adjoint by the ranges of $A \pm i$;
- prove self-adjointness for multiplication operators, $-i \frac{d}{dx}$ and $-\Delta$ on the whole space, and the oscillator;
- find the deficiency indices of a differential operator from the square integrable solutions of $A^* u = \pm i u$;
- describe all self-adjoint extensions by von Neumann's theorem, as boundary conditions;
- decide by Weyl's alternative whether $-\frac{d^2}{dx^2} + q$ on a half-line needs a condition at infinity.

## Prerequisites

- Chapter 1: operators with a domain (@def:ubd-operator), closures and cores (@def:ubd-closable, @def:ubd-closure, @prop:ubd-closable-criterion, @def:ubd-core, @prop:ubd-laplacian-core), spectra (@def:ubd-spectrum) and multiplication operators (@prop:ubd-multiplication-dense, @thm:ubd-multiplication-spectrum).
- N7: closed operators (@def:omap-closed-operator), @thm:omap-hellinger-toeplitz, @thm:hilb-riesz-frechet, bounded adjoints (@def:sptr-hilbert-adjoint, @prop:sptr-kernel-range), and, by @thm:hilb-decomposition, that $M^{\perp\perp}$ is the closure of a subspace $M$.
- N8: @thm:plch-plancherel, Sobolev spaces (@def:tdis-sobolev, @prop:tdis-sobolev-integer), @prop:fpde-laplacian-multiplier, @prop:uncp-oscillator and @thm:plch-hermite-basis.
- N3: the theorem of Picard and Lindelöf (@thm:cmap-picard-lindelof), in Section 2.8.

The Hilbert space $\mathcal{H}$ is complex, and its inner product $\langle x, y \rangle$ is linear in $y$ and conjugate linear in $x$, as in N7. On $L^2$ it is $\langle f, g \rangle = \int \overline{f} g$. An operator $A$ has the domain $D(A)$, the range $\operatorname{ran} A$ and the kernel $\ker A$. We write $A \subset B$ when $B$ is an extension of $A$, and $\bar A$ for the closure. For a closed $A$ and $z \in \rho(A)$, $R(z) = (z - A)^{-1}$. The Fourier transform is $\hat f(\xi) = \int f(x) e^{-2\pi i x \cdot \xi} \, dx$. As in Chapter 1, $H^1(a, b)$ for a bounded interval is the space of the functions $u(x) = c + \int_a^x v$ with $v \in L^2(a, b)$, and $u' = v$; $H^2(a, b)$ is the space of the $u \in H^1(a, b)$ with $u' \in H^1(a, b)$.
