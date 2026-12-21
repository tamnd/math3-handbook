---
title: Summary
---

- A Lie algebra is a vector space with a bilinear bracket, $[x, x] = 0$ and the Jacobi identity (@def:lalg-lie-algebra). The Jacobi identity holds once it holds on the triples of a basis (@prop:lalg-jacobi-basis).
- Every associative algebra is a Lie algebra under $ab - ba$ (@prop:lalg-associative). In dimension $2$ there are two algebras, the abelian one and $[x, y] = y$ (@prop:lalg-dim-two).
- The classical algebras $\mathfrak{gl}_n$, $\mathfrak{sl}_n$, $\mathfrak{so}_n$ and $\mathfrak{sp}_{2n}$ have dimensions $n^2$, $n^2 - 1$, $n(n - 1)/2$ and $n(2n + 1)$ (@prop:lalg-classical-dimensions). The real $\mathfrak{so}_3$ is $\mathbb{R}^3$ with the cross product (@prop:lalg-so3-cross).
- Ideals give quotients. $[\mathfrak{gl}_n, \mathfrak{gl}_n] = \mathfrak{sl}_n$ and $Z(\mathfrak{gl}_n) = kI$ (@prop:lalg-derived-gl). $\mathfrak{sl}_2$ is simple outside characteristic $2$ (@thm:lalg-sl2-simple).
- The isomorphism theorems hold (@thm:lalg-isomorphism). Over $\mathbb{C}$, $\mathfrak{so}_3 \cong \mathfrak{sl}_2$ and $\mathfrak{so}_4 \cong \mathfrak{sl}_2 \times \mathfrak{sl}_2$ (@prop:lalg-so4).
- The derivations form a Lie algebra (@prop:lalg-der-subalgebra), with the inner derivations as an ideal. A linear system finds them.
- $\operatorname{ad}$ is a representation (@prop:lalg-adjoint). Modules have submodules, quotients, sums, duals and tensor products (@prop:lalg-new-modules).
- $\det e^{X} = e^{\operatorname{tr} X}$ (@prop:lalg-det-exp), and the classical algebras are the tangent vectors of the matrix groups. The group commutator is $I + t^2 [X, Y]$ up to order $t^3$ (@prop:lalg-group-commutator).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $[x, y]$ | the bracket of a Lie algebra | @sec:lalg-definition |
| $c_{ij}^{k}$ | the structure constants of a basis | @sec:lalg-definition |
| $\mathfrak{gl}(V)$, $\mathfrak{gl}_n$ | the general linear Lie algebra | @sec:lalg-classical |
| $\mathfrak{sl}_n$ | the matrices of trace $0$ | @sec:lalg-classical |
| $\mathfrak{so}(V, \beta)$, $\mathfrak{so}_n$ | the orthogonal Lie algebra | @sec:lalg-classical |
| $\mathfrak{sp}(V, \beta)$, $\mathfrak{sp}_{2n}$ | the symplectic Lie algebra | @sec:lalg-classical |
| $\mathfrak{b}_n$, $\mathfrak{n}_n$ | the upper and strictly upper triangular matrices | @sec:lalg-classical |
| $e$, $h$, $f$ | the standard basis of $\mathfrak{sl}_2$ | @sec:lalg-classical |
| $\hat{\mathbf{v}}$ | the matrix of $\mathfrak{so}_3$ with $\hat{\mathbf{v}} \mathbf{w} = \mathbf{v} \times \mathbf{w}$ | @sec:lalg-classical |
| $L/I$ | the quotient Lie algebra | @sec:lalg-ideals |
| $Z(L)$ | the center of $L$ | @sec:lalg-ideals |
| $\operatorname{Der} L$ | the derivations of $L$ | @sec:lalg-derivations |
| $\operatorname{ad} x$ | the map $y \mapsto [x, y]$ | @sec:lalg-derivations |
