---
title: Summary
---

- Two matrices over $R$ are equivalent when $B = PAQ$ with invertible $P$ and $Q$ (@def:snf-equivalent). Equivalent matrices present isomorphic modules. The characteristic matrix $xI - A$ over $F[x]$ and a matrix of integers are two cases of one theory.
- Over a principal ideal domain every submodule of $R^n$ is free of rank at most $n$ (@thm:snf-submodule-free), and every finitely generated module has a presentation matrix with independent columns (@prop:snf-presentation-exists). Over $\mathbb{Z}[x]$ the ideal $(2, x)$ is not free (@pit:snf-not-pid).
- The Bézout step replaces two entries $a, b$ by a gcd and $0$ with a matrix of determinant $1$ (@lem:snf-bezout-step). With it every matrix over a principal ideal domain is equivalent to a diagonal matrix $\operatorname{diag}(d_1, \dots, d_r, 0, \dots)$ with $d_1 \mid d_2 \mid \dots \mid d_r$ (@thm:snf-smith). The products $d_1 \cdots d_k$ are the gcds $\Delta_k(A)$ of the $k \times k$ minors, so the form is unique up to units (@prop:snf-minors). Over a Euclidean domain division with remainder computes it (@alg:snf-smith).
- A submodule $N$ of $R^n$ has stacked bases: a basis $e_1, \dots, e_n$ of $R^n$ and $d_1 \mid \dots \mid d_r$ with $d_1 e_1, \dots, d_r e_r$ a basis of $N$ (@prop:snf-stacked). Then $R^n / N \cong R/(d_1) \oplus \dots \oplus R/(d_r) \oplus R^{n - r}$ (@cor:snf-quotient-of-stacked).
- Structure theorem: a finitely generated module over a principal ideal domain is $R^s \oplus R/(d_1) \oplus \dots \oplus R/(d_t)$ with non-units $d_1 \mid \dots \mid d_t$ (@thm:snf-structure), and also $R^s$ plus cyclic modules $R/(p^e)$ for irreducible $p$ (@thm:snf-elementary). The annihilator of the torsion part is $(d_t)$ (@prop:snf-annihilator).
- The rank, the invariant factors and the elementary divisors are determined by $M$ (@thm:snf-uniqueness). The proof counts the dimensions $c_k(p)$ of $p^{k-1}T / p^kT$ over the field $R/(p)$.
- Consequences. A finitely generated torsion-free module is free (@cor:snf-torsion-free). The torsion part splits off, with a complement that is not unique (@cor:snf-torsion-split); $M$ needs exactly $s + t$ generators (@prop:snf-generators); and $\mathbb{Z}/m \oplus \mathbb{Z}/n$ is cyclic exactly when $\gcd(m, n) = 1$ (@cor:snf-cyclic-test).
- For $R = \mathbb{Z}$ the chapter gives the structure of finitely generated abelian groups of A3 (@cor:snf-abelian-groups). The plane $\mathbb{Z}^2$ has $\sigma(n)$ subgroups of index $n$ (@prop:snf-sublattice-count).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $a \sim b$ | $a$ and $b$ are associates | @sec:snf-smith |
| $\ell(a)$ | the number of irreducible factors of $a \neq 0$, with multiplicity | @sec:snf-smith |
| $\Delta_k(A)$ | a gcd of the $k \times k$ minors of $A$ | @sec:snf-smith |
| $\operatorname{diag}(d_1, \dots, d_r)$ | the diagonal matrix with the entries $d_1, \dots, d_r$ | @sec:snf-smith |
| $M_{\mathrm{tors}}$ | the torsion submodule of $M$ | @sec:snf-uniqueness |
| $c_k(p)$ | the dimension of $p^{k-1}T / p^k T$ over $R/(p)$ | @sec:snf-uniqueness |
| $\sigma(n)$ | the sum of the positive divisors of $n$ | @sec:snf-abelian |
