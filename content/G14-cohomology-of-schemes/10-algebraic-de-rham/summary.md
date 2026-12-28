---
title: Summary
---

- The algebraic de Rham cohomology of a smooth scheme is the hypercohomology of the complex $\Omega^\bullet_X$ (@def:adrc-de-rham). The total Čech complex of a finite affine cover computes it, and for affine $X$ the global forms are enough (@prop:adrc-cech).
- In characteristic $0$ a product with $\mathbb{A}^1$ changes nothing (@prop:adrc-homotopy). In characteristic $\ell > 0$ affine schemes can have groups of infinite dimension.
- Over every field $H^m_{\mathrm{dR}}(\mathbb{P}^n/k)$ is $k$ for even $m$ with $0 \leq m \leq 2n$, and $0$ otherwise (@thm:adrc-projective-space). The powers of $c_1(\mathcal{O}(1))$ are a basis (@prop:adrc-chern-powers).
- The spectral sequence $E_1^{p,q} = H^q(X, \Omega^p_X)$ converges to $H^{p+q}_{\mathrm{dR}}(X/k)$. For proper $X$ it bounds the dimensions, and equality in all degrees means that it degenerates at $E_1$ (@thm:adrc-spectral).
- It degenerates for smooth projective curves (@prop:adrc-curves) and for smooth surfaces in $\mathbb{P}^3$ (@ex:adrc-surfaces), in every characteristic.
- The cohomology of a product is the tensor product, for $H_{\mathrm{dR}}$ and for Hodge cohomology (@prop:adrc-kunneth).
- Exact classes in $H^n(X, \omega_X)$ are $0$ for smooth projective $X$ of dimension $n$ (@lem:adrc-trace-exact). This gives the trace on $H^{2n}_{\mathrm{dR}}$ and Poincaré duality over every field (@thm:adrc-poincare).
- Over $\mathbb{C}$ the groups agree with the topological cohomology (@thm:adrc-grothendieck, stated). For projective $X$ this follows from Serre's theorem (@thm:adrc-gaga, stated).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\Omega^\bullet_X$, $\Omega^{\geq p}_X$ | the de Rham complex, and its part in the degrees $\geq p$ | @sec:adrc-definition, @sec:adrc-computations |
| $H^n_{\mathrm{dR}}(X/k)$ | algebraic de Rham cohomology | @sec:adrc-definition |
| $\check{d}$, $\partial$ | the Čech differential, and the total differential $d + (-1)^p\check{d}$ | @sec:adrc-definition |
| $c \cdot c'$ | the product of cochains of forms | @sec:adrc-definition |
| $h^{p,q}$ | the dimension of $H^q(X, \Omega^p_X)$ | @sec:adrc-spectral-sequence |
| $F^pH^n_{\mathrm{dR}}$ | the Hodge filtration | @sec:adrc-spectral-sequence |
| $c_1(\mathcal{L})$ | the first Chern class in $H^2_{\mathrm{dR}}(X/k)$ | @sec:adrc-duality |
| $\Omega^p_X(\log D)$ | the forms with simple poles $dt/t$ along $D$ | @sec:adrc-duality |
| $\operatorname{tr}$ | the trace $H^{2n}_{\mathrm{dR}}(X/k) \to k$ | @sec:adrc-duality |
| $X^{\mathrm{an}}$, $\mathcal{F}^{\mathrm{an}}$ | the complex manifold of $X$, and the analytic sheaf of $\mathcal{F}$ | @sec:adrc-comparison |
