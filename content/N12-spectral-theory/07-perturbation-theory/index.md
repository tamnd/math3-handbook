---
title: "Perturbation theory: the Kato-Rellich theorem and analytic families"
---

The Hamiltonian of hydrogen is $-\Delta - 1/|x|$ in $L^2(\mathbb{R}^3)$. The potential is not bounded, so Chapter 2 on bounded perturbations does not apply. But near the singularity the kinetic energy is larger still (@fig:krel-opening).

::: figure fig:krel-opening {fig=n12-krel-opening width=0.95}
(a) The potential $V(x) = -1/|x|$, the ground state energy $-\frac14$ and the density $4\pi r^2 |\psi|^2 / \lVert \psi \rVert^2$ of the ground state $\psi = e^{-r/2}$, with $r = |x|$. (b) The kinetic energy $\lVert \nabla u \rVert^2$ and the potential energy $\langle u, V u \rangle$ of the Gaussian $u = e^{-r^2/2s^2}$ with $\lVert u \rVert = 1$, against the width $s$. As $s \to 0$ the first grows like $s^{-2}$ and the second only like $s^{-1}$.
:::

This chapter makes that comparison exact. A perturbation small relative to $A$ keeps self-adjointness, the domain and the lower bound; forms allow more singular potentials. An isolated eigenvalue of $A + \beta B$ moves analytically with $\beta$, but for the anharmonic oscillator its series diverges. Two kinds of convergence of resolvents control how spectra move in a limit.

## Goals

After this chapter you can:

- compute relative bounds, and prove the Kato-Rellich theorem and Kato's theorem on $-\Delta + V$;
- define operators $-\Delta + V$ as form sums by the KLMN theorem, with Hardy's inequality and the delta potential;
- use Riesz projections to prove that isolated eigenvalues are stable and that a simple eigenvalue of an analytic family of type (A) is analytic;
- compute the first terms of the Rayleigh-Schrödinger series, and explain why the series of the anharmonic oscillator diverges;
- relate norm and strong resolvent convergence to the convergence of spectra, and compute eigenvalues in the Hermite basis.

## Prerequisites

From Chapters 1 to 6: cores, the criterion for self-adjointness, the resolvent and the oscillator (@def:ubd-core, @thm:sadj-basic-criterion, @thm:ubd-resolvent-analytic, @ex:sadj-oscillator), the spectral theorem with compact resolvents (@thm:spub-spectral, @thm:spub-compact-resolvent), and closed forms (@thm:qfrm-representation). From N8: Sobolev spaces and the Fourier inversion theorem (@thm:tdis-sobolev-embedding, @thm:ftr-inversion). From N7 and N5: the Banach-Steinhaus theorem and Cauchy's theorem (@thm:omap-banach-steinhaus, @thm:cint-general).

The inner product $\langle x, y \rangle$ of $\mathcal{H}$ is linear in $y$. The resolvent of a closed operator $A$ is $R(z) = (z - A)^{-1}$ for $z \in \rho(A)$, and a self-adjoint $A$ has the projection-valued measure $E$ and the spectral measures $\mu_x$. $H_0 = -\Delta$ on $H^2(\mathbb{R}^n)$. The Fourier transform is $\hat u(\xi) = \int u(x) e^{-2\pi i x \xi} \, dx$, so $H_0$ is the multiplier $4\pi^2 |\xi|^2$. The oscillator is $-\frac{d^2}{dx^2} + x^2$, with the Hermite functions $g_n$ and the eigenvalues $2n + 1$ (@ex:sadj-oscillator).
