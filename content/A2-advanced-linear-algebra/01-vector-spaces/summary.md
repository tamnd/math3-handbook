---
title: Summary
---

- The remainders modulo $n$ form a field exactly when $n$ is a prime (@thm:fld-fp-field). The inverse in $\mathbb{F}_p$ comes from Bézout's identity and is computed by the extended Euclidean algorithm (@alg:fld-inverse-mod-p).
- The characteristic of a field is the least $m > 0$ with $m \cdot 1 = 0$, or 0 when there is none. It is 0 or a prime, and the prime field, the smallest subfield, is a copy of $\mathbb{Q}$ or of $\mathbb{F}_p$.
- Vector spaces, elimination and rank work over any field. The rank of an integer matrix can drop modulo a prime that divides all its largest minors.
- A family $(v_i)_{i \in I}$ can have any index set. Its combinations have finite support. It is independent when no nontrivial finite combination is zero, and a basis is an independent spanning family. The monomials form a basis of $F[x]$; the sequences $F^{\mathbb{N}}$ have no countable basis.
- Zorn's lemma: a nonempty partially ordered set in which every chain has an upper bound has a maximal element. It gives every space a basis, extends every independent set to a basis, and gives every subspace a complement (@thm:fld-basis-exists).
- Two bases of a space have the same cardinality, the dimension (@thm:fld-dimension-invariant). The dimension depends on the field: $\dim_{\mathbb{R}} \mathbb{C} = 2$, and $\mathbb{R}$ has uncountable dimension over $\mathbb{Q}$.
- The number of subspaces of dimension $k$ in $\mathbb{F}_q^n$ is the Gaussian binomial coefficient @eq:fld-gaussian-binomial.
- The linear maps from $V$ to $W$ form a space $\operatorname{Hom}(V, W)$. A linear map is fixed by its values on a basis, and these can be chosen at will (@thm:fld-free-on-basis). In finite dimension $\dim \operatorname{Hom}(V, W) = \dim V \cdot \dim W$.
- A space over $K$ is a space over each subfield $F$ of $K$. The tower law: $\dim_F V = [K : F] \cdot \dim_K V$ (@thm:fld-tower). A finite field has $p^n$ elements, where $p$ is its characteristic.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathbb{F}_p$ | the field of the integers modulo a prime $p$ | @sec:fld-fields |
| $\operatorname{char} F$ | the characteristic of a field | @sec:fld-fields |
| $F[x]$ | the polynomials in $x$ with coefficients in a field | @sec:fld-spaces |
| $\dim_F V$ | the dimension of a space over a given field | @sec:fld-dimension |
| $\operatorname{Hom}(V, W)$ | the space of linear maps from one space to another | @sec:fld-hom |
| $\operatorname{End}(V)$ | the space of linear maps from a space to itself | @sec:fld-hom |
| $[K : F]$ | the degree of a field extension | @sec:fld-change-of-field |
