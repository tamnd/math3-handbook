---
title: Summary
---

- On $\mathcal{S}(\mathbb{R})$, $a = (x + \frac{d}{dx})/\sqrt 2$ and $a^*$ satisfy $[a, a^*] = 1$ and $-\frac{d^2}{dx^2} + x^2 = 2a^*a + 1$ (@prop:schr-ladder). The closure has the spectrum $\{ 2n + 1 \}$, simple eigenvalues with the Hermite functions $\varphi_n$ as eigenvectors (@cor:schr-oscillator-spectrum).
- The heat kernel of the oscillator is given by Mehler's formula (@thm:schr-mehler), and the trace of $e^{-t\bar H}$ is $1/(2 \sinh t)$ (@prop:schr-mehler-trace).
- Weyl's form of the canonical commutation relations (@def:schr-ccr) has one irreducible solution up to unitary equivalence. In $\mathbb{R}^n$ the oscillator has the eigenvalues $2N + n$ with the multiplicities $\binom{N + n - 1}{n - 1}$ (@prop:schr-oscillator-n).
- $L^2(S^2)$ is the orthogonal sum of the spaces $\mathcal{H}_\ell$ of spherical harmonics, of dimension $2\ell + 1$ (@thm:schr-spherical-harmonics). A radial operator acts on $r^{-1} u(r) Y(\omega)$ through $\tau_\ell = -\frac{d^2}{dr^2} + \frac{\ell(\ell + 1)}{r^2} + v(r)$ (@prop:schr-radial-reduction).
- $-\Delta - 1/|x| \ge -\frac14$, with the ground state $e^{-|x|/2}$ (@prop:schr-ground-state). The eigenvalues are $-1/(4n^2)$ with the multiplicities $n^2$, and the essential spectrum is $[0, \infty)$ (@thm:schr-hydrogen).
- An eigenvector satisfies $2\langle \psi, -\Delta\psi \rangle = \langle \psi, (x \cdot \nabla V) \psi \rangle$ (@thm:schr-virial), and a homogeneous potential of degree $-\beta$, $0 < \beta < \frac32$, has no eigenvalue in $[0, \infty)$ (@cor:schr-no-positive).
- $-\Delta - Z/|x| \ge -Z^2/4$; the constants of Kato's theorem give a worse bound for $V \in L^2 + L^\infty$, and the Lieb-Thirring inequality bounds the sum of the negative eigenvalues (@sec:schr-stability).
- Finite differences and Sturm bisection give the levels of hydrogen, for $\ell = 0$ with the error $h^2/(64n^4)$ (@alg:schr-radial-eigen), and a three-term recurrence gives the Hermite functions (@alg:schr-hermite).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $a$ | the annihilation operator | @sec:schr-ladder |
| $a^*$ | the creation operator, the adjoint of $a$ | @sec:schr-ladder |
| $\varphi_n$ | the $n$-th Hermite function | @sec:schr-ladder |
| $g_s$ | the generating function of the Hermite functions | @sec:schr-mehler |
| $K_t(x, y)$ | the kernel of $e^{-t\bar H}$, Mehler's kernel | @sec:schr-mehler |
| $P$, $Q$ | momentum and position, a pair in Weyl's relations | @sec:schr-ccr |
| $P_\ell$ | the homogeneous polynomials of degree $\ell$ on $\mathbb{R}^3$ | @sec:schr-radial |
| $h_\ell$ | the harmonic polynomials in $P_\ell$ | @sec:schr-radial |
| $\mathcal{H}_\ell$ | the spherical harmonics of degree $\ell$ | @sec:schr-radial |
| $Y_{\ell m}$ | an orthonormal basis of $\mathcal{H}_\ell$ | @sec:schr-radial |
| $W$ | the unitary map of the radial reduction | @sec:schr-radial |
| $\tau_\ell$ | the radial operator for the angular momentum $\ell$ | @sec:schr-radial |
| $u_{n\ell}$, $v_{n\ell}$ | the radial eigenfunction and its polynomial factor | @sec:schr-hydrogen |
| $\psi_{n\ell m}$ | an eigenvector of hydrogen | @sec:schr-hydrogen |
| $T$ | the kinetic energy of an eigenvector | @sec:schr-virial |
