---
title: Summary
---

- An LCA group is an abelian topological group with a locally compact Hausdorff topology (@def:pont-lca). It has a Haar measure, and $L^1(G)$ is a commutative Banach algebra, with a unit exactly when $G$ is discrete (@prop:pont-l1-algebra).
- The dual group $\hat G$ consists of the characters with the compact-open topology (@def:pont-dual). It is an LCA group, and it is also the space of the characters of the algebra $L^1(G)$ (@prop:pont-gelfand).
- $\hat{\mathbb{R}} \cong \mathbb{R}$, $\hat{\mathbb{T}} \cong \mathbb{Z}$, $\hat{\mathbb{Z}} \cong \mathbb{T}$, and $\mathbb{Z}/N\mathbb{Z}$ is isomorphic to its dual (@thm:pont-dual-examples). Compact and discrete are exchanged (@thm:pont-compact-discrete), and products go to products (@prop:pont-dual-product).
- The transform $\hat f(\chi) = \int f \overline{\chi}$ (@def:pont-fourier) is the Gelfand transform of $L^1(G)$, and it vanishes at infinity (@prop:pont-riemann-lebesgue).
- The continuous positive definite functions are the transforms of the finite positive measures on $\hat G$ (@prop:pont-positive-measure), proved on $\mathbb{R}^n$ in @thm:pont-bochner.
- With the dual measure, inversion and Plancherel's theorem have no other factor (@thm:pont-inversion, @thm:pont-plancherel). A factor $c$ on $G$ is a factor $c^{-1}$ on $\hat G$.
- $G \cong \hat{\hat G}$ by $x \mapsto e_x$ (@thm:pont-duality), proved for products of $\mathbb{R}^n$, $\mathbb{T}$, $\mathbb{Z}$ and finite groups. Subgroups of $G$ correspond to quotients of $\hat G$ (@prop:pont-subgroups).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathbb{T}$ | the circle group, by angles or by numbers of modulus 1 | @sec:pont-lca |
| $f * g$ | the convolution for the Haar measure of G | @sec:pont-lca |
| $\hat G$ | the dual group of G | @sec:pont-dual |
| $W(K, \varepsilon)$ | the characters within $\varepsilon$ of 1 on K | @sec:pont-dual |
| $\hat f(\chi)$ | the Fourier transform on G | @sec:pont-fourier |
| $\chi \otimes \psi$ | the character of a product | @sec:pont-fourier |
| $e_x$ | evaluation at x, a character of the dual group | @sec:pont-duality |
| $H^\perp$ | the annihilator of the subgroup H | @sec:pont-duality |
