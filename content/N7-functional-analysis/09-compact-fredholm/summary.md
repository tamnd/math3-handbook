---
title: Summary
---

- An integral equation with a kernel of finite rank is a linear system (@alg:fred-degenerate). It has exactly one solution unless $\det(I - \lambda B) = 0$ (@sec:fred-examples).
- Operators of finite rank are compact (@def:fred-finite-rank). The compact operators form a closed two-sided ideal (@prop:fred-ideal), and they send weakly convergent sequences to norm convergent ones (@prop:fred-weak-to-norm). $V$, $K$ and $A$ are compact, and $S$ and $M$ are not. On a Hilbert space each compact operator is a limit of operators of finite rank (@prop:fred-finite-rank-limit).
- $T$ is compact if and only if $T'$ is compact (@thm:fred-schauder).
- For $T$ compact and $z \ne 0$, $z - T$ has a kernel of finite dimension and a closed range (@thm:fred-riesz), and the chains of kernels and ranges of its powers stop (@prop:fred-chains).
- $z - T$ is injective if and only if it is onto, and $\dim \ker(z - T) = \dim \ker(z - T')$ (@thm:fred-alternative). $(z - T) x = y$ is solvable exactly when $f(y) = 0$ for each $f$ with $T' f = z f$ (@prop:fred-solvability). Nyström's method solves the equations numerically (@alg:fred-nystrom).
- The spectrum of a compact operator is countable, its nonzero points are eigenvalues with eigenspaces of finite dimension, and $0$ is its only possible limit point (@thm:fred-spectrum). $\sigma(A) = \{0, \frac13\}$ (@prop:fred-kernel-xy), $\sigma(V) = \{0\}$, and the eigenvalues of $K$ are $1/(n^2 \pi^2)$.
- A Fredholm operator has a kernel and a cokernel of finite dimension (@def:fred-operator), and its index is their difference (@def:fred-index). $\operatorname{ind} S = -1$ (@prop:fred-shift-index). The index of a product is the sum (@prop:fred-index-product). Small and compact perturbations keep the index (@prop:fred-open, @thm:fred-index-stable).
- A continuous map of a compact convex set into itself has a fixed point (@thm:fred-schauder-fixed-point). This gives Peano's theorem (@cor:fred-peano) and solutions of nonlinear integral equations (@cor:fred-nonlinear).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{coker} F$ | the cokernel $Y / \operatorname{ran} F$ of $F \in B(X, Y)$ | @sec:fred-index |
| $\operatorname{ind} F$ | the index of a Fredholm operator $F$ | @sec:fred-index |
