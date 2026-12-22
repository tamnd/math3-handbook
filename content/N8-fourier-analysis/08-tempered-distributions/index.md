---
title: "Tempered distributions and their Fourier transforms"
---

The Gaussian $G_\delta(x) = \delta^{-1/2} e^{-\pi x^2/\delta}$ has area $1$ for each $\delta > 0$. As $\delta \to 0$ it gathers all its area at the point $0$. Its transform $e^{-\pi \delta \xi^2}$ spreads out at the same time, and it tends to $1$ at every $\xi$ (@fig:tdis-opening). So a unit mass at $0$ should have the constant $1$ as its transform. A unit mass is not a function, and the constant $1$ is not integrable or square integrable. None of the transforms of Chapters 5 and 6 applies to them.

::: figure fig:tdis-opening {fig=n8-tdis-opening width=0.95}
Left: the Gaussians $G_\delta$ for $\delta = 1, \frac14, \frac1{16}$, with the heights $1, 2, 4$ and area $1$. Right: their transforms $e^{-\pi \delta \xi^2}$, which widen and tend to the constant $1$.
:::

This chapter gives a transform to both. The objects are the tempered distributions, the continuous linear functionals on the Schwartz space. They include $L^p$ for every $p$, the finite measures, the functions of polynomial growth, and all derivatives of these. The milestone of the volume, @thm:tdis-isomorphism, says that the Fourier transform is a bijection of this space onto itself, continuous in both directions. On $L^2$ it is the unitary operator of Plancherel's theorem.

## Goals

After this chapter you can:

- decide whether a function, a measure or a distribution is tempered, with a bound by finitely many Schwartz seminorms;
- differentiate, multiply, translate and convolve tempered distributions by moving each operation to the test function;
- compute the transforms of deltas, polynomials, waves, the sign function and the principal value of $\frac1x$;
- prove that the transform is a weak-star homeomorphism of the space of tempered distributions, and say which theorem gives each step;
- expand a periodic distribution in a Fourier series, and prove that the Dirac comb is its own transform;
- measure smoothness with the Sobolev spaces $H^s(\mathbb{R}^n)$, and solve $u - \Delta u = f$ by a division.

## Prerequisites

From Chapter 5 you need the Schwartz space (@def:ftr-schwartz) with its seminorms, the invariance theorem (@thm:ftr-schwartz-invariant), the multiplication formula (@thm:ftr-multiplication) and inversion (@thm:ftr-inversion). From Chapter 6 you need Plancherel's theorem (@thm:plch-plancherel) and the Hilbert transform (@def:plch-hilbert). Section 8.6 uses Poisson summation (@thm:psum-poisson, @thm:psum-lattice), and Section 8.7 compares with the Sobolev spaces on the circle (@def:ltwo-sobolev). From N6 you need dominated convergence (@thm:mct-dominated), Fubini's theorem (@thm:fub-fubini), Hölder's inequality (@thm:lsp-holder), mollification (@prop:lsp-mollify) and polar coordinates (@thm:cvar-polar). From N7 you need the weak-star topology (@def:wtop-weak-star) and distributions (@def:lcvx-distribution).

Some exercises also use the theorems of Riesz-Fréchet (@thm:hilb-riesz-frechet) and Hahn-Banach (@thm:hahn-complex), the dual of $L^1$ (@thm:refl-l1-dual), the identity theorem (@thm:cif-identity) and the Dirichlet integral (@prop:res-dirichlet-integral).

Chapter 12 of N7 defines distributions on an open set. We recall from it what we use, with its notation $\delta_a$ for the delta at $a$ and $\operatorname{pv} \frac1x$ for the principal value (@prop:lcvx-principal-value). We write $T(\varphi)$ for the pairing that N7 writes $\langle T, \varphi \rangle$, since $\langle \cdot , \cdot \rangle$ is an inner product in this volume. As before, $\hat \varphi(\xi) = \int \varphi(x) e^{-2\pi i x \cdot \xi} \, dx$ and $\check \varphi(x) = \hat \varphi(-x)$.
