---
title: Summary
---

- $-\frac{d^2}{dx^2}$ on $H^2(\mathbb{R})$ is the multiplier $4\pi^2 \xi^2$ of the transform. It is unbounded, with spectrum $[0, \infty)$ and no eigenvalues, and its spectral projections are the multipliers $\chi_\Omega(4\pi^2 \xi^2)$ (@eq:spub-laplacian-projections).
- An unbounded Borel function $f$ can be integrated against a projection-valued measure on the dense domain $D_f$ of the vectors with $\int |f|^2 \, d\mu_x < \infty$. The integral is closed and normal, with adjoint $\int \bar f \, dE$, and it is self-adjoint for real $f$ (@prop:spub-integral). Sums and products give only extensions in general.
- The spectral theorem: every self-adjoint $A$ is $\int \lambda \, dE(\lambda)$ for exactly one projection-valued measure $E$ on $\mathbb{R}$ (@thm:spub-spectral). The proof moves the measure of the unitary Cayley transform from the circle to the line, and the point $1$ carries no mass (@lem:spub-image).
- The functional calculus $f(A) = \int f \, dE$ is defined for every Borel $f$ (@def:spub-functional-calculus). On a separable space, $A$ is unitarily equivalent to a multiplication by a real function (@thm:spub-multiplication-form). The spectrum is the support of $E$ and the essential range of the function, and the eigenvalues are the atoms of $E$ (@prop:spub-spectrum-support). For the momentum, $|P|$ and $\chi_{(-\infty, 0)}(P)$ are Fourier multipliers (@ex:spub-momentum).
- Self-adjoint operators commute strongly when their spectral projections commute, equivalently when their resolvents commute (@def:spub-strongly-commuting, @prop:spub-commuting-resolvents). A finite family of them has a joint projection-valued measure on $\mathbb{R}^n$ and a joint multiplication form (@thm:spub-joint). Commutation on a common invariant core is not enough (@exr:spub-nelson).
- $-\Delta$ on $\mathbb{R}^n$ has the purely absolutely continuous spectrum $[0, \infty)$, and $f(-\Delta)$ is the multiplier $f(4\pi^2 |\xi|^2)$ (@prop:spub-laplacian). The spectral measure of $e^{-\pi x^2}$ has the density $e^{-\lambda/2\pi}/(2\pi\sqrt\lambda)$ and mass $\frac{1}{\sqrt 2}$ (@ex:spub-gaussian). The Dirichlet operator on the half-line is diagonalized by the sine transform, and the oscillator has the Hermite basis and the eigenvalues $2\pi(2n + 1)$ (@prop:spub-oscillator).
- A self-adjoint operator has compact resolvent if and only if it has an orthonormal basis of eigenvectors with eigenvalues of finite multiplicity that tend to infinity (@def:spub-compact-resolvent, @thm:spub-compact-resolvent). The Dirichlet and periodic operators on an interval are examples (@ex:spub-dirichlet-interval, @ex:spub-periodic), and the heat kernel of the Dirichlet operator on $[0, \pi]$ is a sine series (@ex:spub-heat-interval).
- On a periodic box, $f(-\frac{d^2}{dx^2})$ is computed by the fast Fourier transform (@alg:spub-fft-calculus), and the box computes the periodization of the answer on the line (@eq:spub-periodization). The Dirichlet operator on an interval is computed from the odd extension (@alg:spub-sine-calculus).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $D_f$ | the domain of the integral of a Borel function f against a projection-valued measure | @sec:spub-integrals |
| $E(\Omega)$ | the spectral projection of a self-adjoint operator for the Borel set Omega | @sec:spub-theorem |
| $f(A)$ | the functional calculus of a self-adjoint operator A applied to a Borel function f | @sec:spub-multiplication |
| $A_D$ | the Dirichlet operator -d^2/dx^2 on the half-line, with u(0) = 0 | @sec:spub-examples |
| $A_{\mathrm{per}}$ | the periodic operator -d^2/dx^2 on [0, 1] | @sec:spub-compact-resolvent |
| $A_L$ | the operator -d^2/dx^2 on a periodic box of length L | @sec:spub-computing |
