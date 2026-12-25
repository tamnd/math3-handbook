---
title: Summary
---

- $M_x$ on $L^2[0, 1]$ and $-\Delta$ on $\ell^2(\mathbb{Z})$ have no eigenvectors, but $\langle \delta_0, p(-\Delta) \delta_0 \rangle$ is the integral of $p$ against the arcsine law. Measures replace the eigenvalue weights.
- Each vector $x$ has a spectral measure $\mu_x$ on $\sigma(A)$ with $\langle x, f(A) x \rangle = \int f \, d\mu_x$ for continuous $f$, from the Riesz representation theorem (@def:spbd-spectral-measure, @ex:spbd-matrix-measure).
- The Borel calculus extends $f \mapsto f(A)$ to bounded Borel functions. It is a multiplicative $*$-map with $\lVert f(A) x \rVert^2 = \int |f|^2 \, d\mu_x$, and it turns bounded pointwise convergence into strong convergence (@thm:spbd-borel-calculus).
- A projection-valued measure assigns orthogonal projections to Borel sets, countably additive in the strong sense, and bounded Borel functions can be integrated against it (@def:spbd-pvm, @prop:spbd-pvm-integral).
- The spectral theorem: $A = \int \lambda \, dE(\lambda)$ for exactly one projection-valued measure $E$ with bounded support, $E(\Omega) = \chi_\Omega(A)$ (@thm:spbd-spectral). Its support is $\sigma(A)$, and $E(\{\lambda\})$ is the projection onto $\ker(A - \lambda)$ (@prop:spbd-support). For $M_x$, $E(\Omega)$ is the multiplication by $\chi_\Omega$ (@ex:spbd-position).
- On a separable space, $\mathcal{H}$ is an orthogonal sum of cyclic subspaces (@def:spbd-cyclic, @lem:spbd-cyclic-decomposition), and $A$ is unitarily equivalent to a multiplication by a real function on an $L^2$ space of a finite measure (@thm:spbd-multiplication-form). For $-\Delta$ the even and odd vectors give two cyclic subspaces (@ex:spbd-laplacian-form).
- The Lebesgue decomposition of the spectral measures splits $\mathcal{H}$ into the reducing subspaces $\mathcal{H}_{pp} \oplus \mathcal{H}_{ac} \oplus \mathcal{H}_{sc}$, which give the pure point, absolutely continuous and singular continuous spectra (@thm:spbd-spectral-subspaces, @def:spbd-spectral-types). The Cantor measure is singular continuous (@ex:spbd-cantor), and a rank one perturbation can create an eigenvalue (@ex:spbd-rank-one).
- A bounded normal operator is $\int z \, dE(z)$ for a projection-valued measure on $\sigma(T) \subseteq \mathbb{C}$ (@thm:spbd-normal). For the Fourier transform the four spectral projections are polynomials in $\mathcal{F}$ (@ex:spbd-fourier).
- The moments of $\mu_x$ can be computed from powers of $A$, but they determine the measure badly (@alg:spbd-moments). The Lanczos process gives a Jacobi matrix $J_N$ whose eigenvalues and squared first eigenvector components are the nodes and weights of the Gauss rule for $\mu_x$ (@alg:spbd-lanczos, @prop:spbd-gauss-quadrature, @ex:spbd-lanczos-laplacian).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mu_x$ | the spectral measure of the vector $x$ | @sec:spbd-borel |
| $\mu_{x, y}$ | the complex spectral measure of $x$ and $y$, by polarization | @sec:spbd-borel |
| $B_b(K)$ | the bounded Borel functions on $K$ | @sec:spbd-borel |
| $f(A)$ | the Borel functional calculus of $A$ | @sec:spbd-borel |
| $\chi_\Omega$ | the indicator function of the set $\Omega$ | @sec:spbd-borel |
| $E(\Omega)$ | the spectral projection of the Borel set $\Omega$ | @sec:spbd-pvm |
| $\int f \, dE$ | the integral of $f$ against a projection-valued measure | @sec:spbd-pvm |
| $\mathcal{H}_x$ | the cyclic subspace of $x$ | @sec:spbd-multiplication |
| $\mathcal{H}_{pp}, \mathcal{H}_{ac}, \mathcal{H}_{sc}$ | the pure point, absolutely continuous and singular continuous subspaces | @sec:spbd-types |
| $\sigma_{pp}, \sigma_{ac}, \sigma_{sc}$ | the pure point, absolutely continuous and singular continuous spectra | @sec:spbd-types |
| $J_N$ | the Jacobi matrix of $N$ Lanczos steps | @sec:spbd-computing |
