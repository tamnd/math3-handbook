---
title: Summary
---

- A representation is completely reducible when it is a direct sum of irreducible ones (@def:msk-completely-reducible), equivalently when every subrepresentation has an invariant complement.
- Maschke's theorem: when $\operatorname{char} k \nmid |G|$, the average $\bar{\pi}$ of a projection is an intertwining projection, so every representation is completely reducible (@thm:msk-maschke) and $k[G]$ is semisimple (@cor:msk-semisimple). When $\operatorname{char} k$ divides $|G|$, $N = \sum_g g$ has $N^2 = 0$, and $k[G]$ is not semisimple (@prop:msk-converse).
- The averaging element $e$ is a central idempotent, and $\rho(e)$ projects onto $V^G$ (@def:msk-averaging). In characteristic $0$, $\dim V^G$ is the average of the traces (@prop:msk-invariants-dim), which gives Burnside's lemma.
- Over $\mathbb{C}$, averaging an inner product gives an invariant one (@thm:msk-invariant-inner-product), so every representation is unitary in a suitable basis (@def:msk-unitary). Orthogonal complements are then invariant (@cor:msk-unitary-complement), and each $\rho(g)$ is diagonalizable with roots of unity as eigenvalues (@prop:msk-diagonalizable).
- The multiplicity of an irreducible $W$ in $V$ is $\dim\operatorname{Hom}_G(W, V)$ (@prop:msk-multiplicity-hom), and $\dim\operatorname{End}_G(V)$ is the sum of the squares of the multiplicities.
- $\mathbb{C}[G]$ contains each irreducible $W$ exactly $\dim W$ times, so $|G| = \sum (\dim W)^2$ (@thm:msk-regular). The Fourier transform $\hat{f}(\rho) = \sum_g f(g)\rho(g)$ maps $\mathbb{C}[G]$ onto $\prod \operatorname{End}(W_i)$ (@def:msk-fourier).
- The irreducible pieces depend on the field. The rotation of order $3$ is irreducible over $\mathbb{Q}$ and $\mathbb{R}$ and splits over $\mathbb{C}$. The plane of $S_3$ has an invariant line without complement over $\mathbb{F}_3$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\bar{\pi}$ | the average of a projection over $G$ | @sec:msk-maschke |
| $e$ | the averaging element $\frac{1}{\lvert G \rvert}\sum_g g$ of $k[G]$ | @sec:msk-averaging |
| $\langle u, v \rangle_G$ | the averaged inner product, invariant under $G$ | @sec:msk-unitary |
| $m_W(V)$ | the multiplicity of an irreducible $W$ in $V$ | @sec:msk-isotypic |
| $V_W$ | the isotypic component of type $W$ | @sec:msk-isotypic |
| $\hat{f}(\rho)$ | the Fourier transform of $f$ at a representation | @sec:msk-group-algebra |
