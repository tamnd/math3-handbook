---
title: "Functional calculus and Stone's theorem"
---

N8 solves the heat equation and the free Schrödinger equation with the multipliers $e^{-4\pi^2 t |\xi|^2}$ and $e^{-4\pi^2 i t |\xi|^2}$. By Chapter 4 these are $e^{-tH}$ and $e^{-itH}$ for $H = -\Delta$. The second form a unitary group, under which a Gaussian spreads while its norm stays the same (@fig:ston-opening).

::: figure fig:ston-opening {fig=n12-ston-opening width=0.95}
(a) The density $|e^{-itH} u|^2$ for $u = e^{-\pi x^2}$ and $H = -\frac{d^2}{dx^2}$ at $t = 0$, $0.1$, $0.2$ and $0.4$. (b) The area $\lVert e^{-itH} u \rVert^2 = 1/\sqrt 2$ stays fixed, while the width grows almost linearly.
:::

This chapter first works out the functional calculus for unbounded functions. Then it turns the question around: Stone's theorem says that every strongly continuous unitary group, the form of a reversible time evolution, is $e^{itA}$ for exactly one self-adjoint $A$. So self-adjoint operators, projection-valued measures and unitary groups determine one another. The later sections find cores, relate the long time behavior of $e^{-itA} x$ to the spectral type of $x$, and approximate $e^{it(A + B)}$ by products, which gives the split step method.

## Goals

After this chapter you can:

- use the functional calculus of an unbounded self-adjoint operator: compose functions, pass to limits, find spectra by spectral mapping, and form $A^s$ and $e^{-tA}$;
- recognize a strongly continuous unitary group, find its generator, and prove Stone's theorem;
- prove that a dense invariant subspace of the domain is a core, and apply this to translations, dilations and $-\Delta$;
- relate the long time behavior of $e^{-itA} x$ to the spectral measure of $x$, by Wiener's theorem and the RAGE theorem;
- prove the Trotter product formula and compute solutions of the Schrödinger equation with the Lie and Strang split steps.

## Prerequisites

From Chapter 4: the spectral theorem and the functional calculus (@thm:spub-spectral, @prop:spub-integral, @lem:spub-image), with the Laplacian, the momentum and the oscillator (@prop:spub-laplacian, @ex:spub-momentum, @prop:spub-oscillator). From Chapters 1 to 3: cores, the criterion for self-adjointness and the spectral subspaces (@def:ubd-core, @thm:sadj-basic-criterion, @thm:spbd-spectral-subspaces). From N8: the heat and Schrödinger equations (@thm:fpde-heat, @thm:fpde-schrodinger). From N7: the Banach-Steinhaus theorem (@thm:omap-banach-steinhaus) and compact operators (@prop:fred-finite-rank-limit).

$\mathcal{H}$ is a complex Hilbert space with the inner product $\langle x, y \rangle$, linear in $y$. $A$ is a self-adjoint operator with the projection-valued measure $E$, the spectral measures $\mu_x$ and the resolvent $R(z) = (z - A)^{-1}$. A unitary group is written $U(t) = e^{itA}$ with the generator $A$, and the quantum time evolution of a Hamiltonian $H$ is $e^{-itH}$. The Fourier transform is $\hat u(\xi) = \int u(x) e^{-2\pi i x \xi} \, dx$.
