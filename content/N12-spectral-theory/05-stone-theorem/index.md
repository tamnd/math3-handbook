---
title: "Functional calculus and Stone's theorem"
---

N8 solves the heat equation and the free Schrödinger equation with the multipliers $e^{-4\pi^2 t |\xi|^2}$ and $e^{-4\pi^2 i t |\xi|^2}$. By Chapter 4 these are the operators $e^{-tH}$ and $e^{-itH}$ for $H = -\Delta$, functions of one self-adjoint operator. The Schrödinger operators form a group of unitary operators, and a Gaussian spreads under them while its norm stays the same (@fig:ston-opening).

::: figure fig:ston-opening {fig=n12-ston-opening width=0.95}
The free Schrödinger group on the Gaussian $u = e^{-\pi x^2}$. (a) The density $|e^{-itH} u|^2$ with $H = -\frac{d^2}{dx^2}$ at the times $t = 0$, $0.1$, $0.2$ and $0.4$. The peak falls and the width grows like $(1 + 16\pi^2 t^2)^{1/2}$. (b) The area under each curve, $\lVert e^{-itH} u \rVert^2 = 1/\sqrt 2$, does not change, while the width grows almost linearly in $t$.
:::

This chapter first works out the rules of the functional calculus for unbounded functions: spectral mapping, limits, the implicit Euler scheme for $e^{-tA}$, multipliers and fractional powers. Then it turns the question around. A strongly continuous group of unitary operators is the mathematical form of a reversible time evolution in quantum mechanics, and Stone's theorem says that every such group is $e^{itA}$ for exactly one self-adjoint operator $A$, its generator. The theorem completes the correspondence that the spectral theorem began: self-adjoint operators, projection-valued measures and unitary groups determine one another. The later sections find cores from invariant subspaces, study the behavior of $e^{-itA} x$ as $t \to \infty$ through the spectral type of $x$ (Wiener's theorem and the RAGE theorem), approximate $e^{it(A + B)}$ by products of $e^{itA/n}$ and $e^{itB/n}$, and turn this product formula into the split step method for the Schrödinger equation.

## Goals

After this chapter you can:

- use the functional calculus of an unbounded self-adjoint operator: compose functions, pass to limits, find spectra by spectral mapping, and form $A^s$ and $e^{-tA}$;
- recognize a strongly continuous unitary group, find its generator, and prove Stone's theorem;
- prove that a dense invariant subspace of the domain is a core, and apply this to translations, dilations and $-\Delta$;
- relate the long time behavior of $e^{-itA} x$ to the spectral measure of $x$, by Wiener's theorem and the RAGE theorem;
- prove the Trotter product formula and compute solutions of the Schrödinger equation with the Lie and Strang split steps.

## Prerequisites

From Chapter 4 you need the integral of an unbounded function (@prop:spub-integral), the spectral theorem and the change of variables (@thm:spub-spectral, @lem:spub-image), the functional calculus (@def:spub-functional-calculus), the spectrum as the support of $E$ (@prop:spub-spectrum-support), and the examples of the Laplacian, the momentum and the oscillator (@prop:spub-laplacian, @ex:spub-momentum, @prop:spub-oscillator). From Chapters 1 to 3 you need cores (@def:ubd-core), the basic criterion for self-adjointness (@thm:sadj-basic-criterion, @cor:sadj-essential-criterion) and the spectral subspaces (@thm:spbd-spectral-subspaces). From N8 you need the heat and Schrödinger equations (@thm:fpde-heat, @thm:fpde-schrodinger), multipliers (@def:fpde-multiplier) and the Riemann-Lebesgue lemma (@thm:ftr-riemann-lebesgue). From N7 you need the Banach-Steinhaus theorem (@thm:omap-banach-steinhaus) and finite rank approximation of compact operators (@prop:fred-finite-rank-limit).

$\mathcal{H}$ is a complex Hilbert space with the inner product $\langle x, y \rangle$, linear in $y$. $A$ is a self-adjoint operator with the projection-valued measure $E$, the spectral measures $\mu_x$ and the resolvent $R(z) = (z - A)^{-1}$. A unitary group is written $U(t) = e^{itA}$ with the generator $A$, and the quantum time evolution of a Hamiltonian $H$ is $e^{-itH}$. The Fourier transform is $\hat u(\xi) = \int u(x) e^{-2\pi i x \xi} \, dx$.
