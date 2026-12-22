---
title: Summary
---

- An element $f \in A$ is a function on $\operatorname{Spec} A$ with the value $f(x) \in \kappa(x)$ (@def:aff-residue-field). It has the value $0$ at all points exactly when it is nilpotent.
- $\operatorname{Spec}\mathbb{Z}[x]$ is the family of the affine lines over $\mathbb{Q}$ and over all $\mathbb{F}_p$ (@fig:aff-zx).
- The functions on $D(f)$ are the fractions $a/f^n$. The ring $A_f$ depends only on the set $D(f)$ (@lem:aff-canonical).
- Fractions that agree on the overlaps glue, by a relation $1 = \sum_i c_if_i^N$ (@thm:aff-exact, @alg:aff-glue).
- $\operatorname{Spec} A$ is a locally ringed space with the global functions $A$ and the stalks $A_{\mathfrak{p}}$ (@thm:aff-structure-sheaf).
- Morphisms $X \to \operatorname{Spec} A$ are ring homomorphisms $A \to \Gamma(X, \mathcal{O}_X)$ (@thm:aff-adjunction). So affine schemes are dual to rings (@cor:aff-duality).
- A closed subscheme $\operatorname{Spec} A/I$ remembers the ideal and not only its zeros (@prop:aff-closed). The intersection has the ideal $I + J$, and it keeps the contact (@ex:aff-tangent-line).
- The plane without the origin is not affine (@prop:aff-punctured).
- The fibre over $y$ has the ring $B \otimes_A \kappa(y)$ (@prop:aff-fibre). If $B$ is free of rank $n$, the points of each fibre, counted with length and degree, give $n$ (@prop:aff-fibre-degree).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\kappa(x)$, $f(x)$ | the residue field of $x$, and the value of $f$ in it | @sec:aff-points |
| $S(U)$ | the elements of $A$ without a zero on $U$ | @sec:aff-structure-sheaf |
| $\mathcal{O}_{\operatorname{Spec} A}$ | the structure sheaf, with $A_f$ on $D(f)$ | @sec:aff-structure-sheaf |
| $u_X$ | the canonical map $X \to \operatorname{Spec}\Gamma(X, \mathcal{O}_X)$ | @sec:aff-duality |
| $R[\varepsilon]$ | the dual numbers, $\varepsilon^2 = 0$ | @sec:aff-nilpotents |
