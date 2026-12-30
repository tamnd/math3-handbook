---
title: Summary
---

- A submodule $N \subseteq_e M$ is essential when it meets every nonzero submodule. Every submodule has a complement $C$, and then $N \oplus C \subseteq_e M$ (@prop:gold-complement). Essential submodules pass to larger ones, to finite intersections, to inverse images and to finite direct sums (@prop:gold-essential-rules).
- A module is uniform when any two nonzero submodules meet. If $M$ contains no infinite direct sum, it has an essential direct sum of $n$ uniform submodules, and $n = \operatorname{u.dim} M$ does not depend on the choice (@thm:gold-uniform-dimension). A submodule is essential exactly when it has the full dimension (@prop:gold-dimension-rules).
- A ring is left Goldie when $\operatorname{u.dim} R < \infty$ and the left annihilators satisfy the ascending chain condition. Left Noetherian rings and their subrings with finite dimension are left Goldie (@prop:gold-goldie-rings). The ring with $\mathbb{Z}$, $\mathbb{Q}$, $\mathbb{Q}$ is left Goldie and not left Noetherian.
- The left singular ideal $\operatorname{Sing}(R)$ is an ideal. Under the chain condition on the left annihilators $\ell(a)$ of elements it is nil, and in a semiprime left Goldie ring it is $0$ (@prop:gold-singular).
- In a semiprime left Goldie ring, $\ell(c) = 0$ makes $c$ regular (@prop:gold-left-regular), and every essential left ideal contains a regular element (@thm:gold-regular-element).
- Goldie's theorem: the regular elements form a left denominator set with a semisimple ring of fractions $Q(R)$ exactly when $R$ is semiprime and left Goldie (@thm:gold-goldie). Then $Q(R)$ is simple exactly when $R$ is prime.
- $\operatorname{u.dim} R$ is the length of $Q(R)$, and for prime $R$ we get $Q(R) \cong M_n(D)$ with $n = \operatorname{u.dim} R$ (@prop:gold-rank). The factors of $Q(R)$ match the minimal primes of $R$ (@prop:gold-minimal-primes).
- Torsion elements form a submodule (@prop:gold-torsion). Prime factor rings of left Noetherian rings lie in matrix rings over division rings. Small's theorem treats rings that are not semiprime (@thm:gold-small).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $r(X)$ | the right annihilator of a subset $X$ of a ring, the set of $r$ with $xr = 0$ for all $x \in X$ | @sec:gold-opening |
| $\operatorname{u.dim} M$ | the uniform dimension of a module $M$ | @sec:gold-uniform-dimension |
| $\operatorname{Sing}(R)$ | the left singular ideal of a ring $R$, the set of $a$ with $\ell(a)$ essential | @sec:gold-annihilators |
| $Q(R)$ | the ring of left fractions of a semiprime left Goldie ring $R$ with respect to its regular elements | @sec:gold-goldie |
| $T(M)$ | the torsion submodule of a module $M$, the elements killed by a regular element | @sec:gold-applications |
| $C(N)$ | the set of the elements of $R$ that are regular modulo the prime radical $N$ | @sec:gold-next |
