---
title: Summary
---

- The operators $V$, $S$ and $M$ have no eigenvalues, but $z - T$ has no bounded inverse for some $z$ (@sec:sptr-examples).
- The Hilbert space adjoint satisfies $\langle T^* y, x \rangle = \langle y, T x \rangle$ (@def:sptr-hilbert-adjoint), with $\lVert T^* \rVert = \lVert T \rVert$ and $\lVert T^* T \rVert = \lVert T \rVert^2$ (@thm:sptr-adjoint). The kernel of $T^*$ is the orthogonal complement of the range of $T$ (@prop:sptr-kernel-range). On a Banach space the dual map $T'$ is the adjoint (@def:sptr-banach-adjoint).
- The spectrum is closed and lies in the disc of radius $\lVert T \rVert$ (@thm:sptr-closed-bounded). It splits into the point, continuous and residual spectrum (@def:sptr-parts), and its boundary consists of approximate eigenvalues (@prop:sptr-boundary). The shifts have the closed disc as spectrum, and $M$ has $[0, 1]$ (@prop:sptr-shift, @prop:sptr-left-shift, @prop:sptr-multiplication).
- By the resolvent identity and the Cauchy-Riemann equations, the means of $f(R(z) x)$ on circles do not depend on the radius (@lem:sptr-cauchy-riemann). So the spectrum of an operator on a complex Banach space $X \ne \{0\}$ is not empty (@thm:sptr-nonempty).
- The spectral radius is $r(T) = \lim_n \lVert T^n \rVert^{1/n}$ (@thm:sptr-gelfand), and $\sigma(p(T)) = p(\sigma(T))$ for polynomials $p$ (@prop:sptr-polynomial-mapping). The Volterra operator has $\sigma(V) = \{ 0 \}$ (@prop:sptr-volterra).
- The spectrum of a self-adjoint operator lies between the infimum and the supremum of $\langle x, T x \rangle$ on unit vectors and contains both (@thm:sptr-self-adjoint). For a self-adjoint $T$, the supremum of $|\langle x, T x \rangle|$ on unit vectors is $\lVert T \rVert$ (@prop:sptr-numerical-norm). A normal operator has no residual spectrum, and $r(T) = \lVert T \rVert$ (@thm:sptr-normal-radius).
- On the Hardy space $H^2$ the shift is the multiplication by $z$, and the eigenvectors of the left shift are $1/(1 - w z)$. A bounded holomorphic function on the disc that is not identically $0$ is a Blaschke product times a bounded function with no zeros (@prop:sptr-blaschke-factorization).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $T^{*}$ | the Hilbert space adjoint of $T$ | @sec:sptr-adjoint |
| $T'$ | the Banach space adjoint, the dual map of $T$ | @sec:sptr-adjoint |
| $\sigma(T)$ | the spectrum of $T$ | @sec:sptr-spectrum |
| $R(z)$ | the resolvent $(z - T)^{-1}$ | @sec:sptr-spectrum |
| $\sigma_p(T)$ | the point spectrum of $T$ | @sec:sptr-spectrum |
| $\sigma_c(T)$ | the continuous spectrum of $T$ | @sec:sptr-spectrum |
| $\sigma_r(T)$ | the residual spectrum of $T$ | @sec:sptr-spectrum |
| $r(T)$ | the spectral radius of $T$ | @sec:sptr-radius |
| $W(T)$ | the numerical range of $T$ | @sec:sptr-self-adjoint |
