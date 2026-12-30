---
title: Summary
---

- The group $\mathbb{Z} \times \mathbb{Z}$ with the lexicographic order has no injective homomorphism into $\mathbb{R}$ that keeps the order.
- A partially ordered group has an order kept by both multiplications. Such orders correspond to the positive cones $P$, with $PP \subseteq P$, $P \cap P^{-1} = \{1\}$ and $gPg^{-1} = P$. The order is total exactly when $P \cup P^{-1} = G$ (@prop:ogh-cone).
- In an l-group, $x \wedge y = x(x \vee y)^{-1} y$, and the lattice is distributive (@thm:ogh-l-group-distributive). An l-group has no elements of finite order other than $1$ (@prop:ogh-torsion-free).
- An Archimedean ordered group with a least element above $1$ is a copy of $\mathbb{Z}$ (@prop:ogh-discrete). Without a least element above $1$, each $g > 1$ has an $f > 1$ with $f^2 \le g$ (@lem:ogh-halves).
- Hölder's theorem: an Archimedean ordered group is abelian, and $\varphi_e(g) = \sup \{ m/n : e^m \le g^n \}$ embeds it into $(\mathbb{R}, +)$ (@thm:ogh-holder). Two embeddings differ by a positive factor (@prop:ogh-holder-unique).
- The convex subgroups of an ordered group form a chain (@exr:ogh-chain), and the quotient by a convex normal subgroup is ordered (@prop:ogh-quotient). Hahn's theorem embeds each ordered abelian group into a lexicographic group of real functions on its Archimedean classes (@thm:ogh-hahn, stated).
- An abelian group is orderable exactly when it is torsion-free. The proof orders a basis of a vector space over $\mathbb{Q}$, with two uses of choice (@thm:ogh-levi).
- An Archimedean ordered field has exactly one ring homomorphism into $\mathbb{R}$ that keeps the order (@prop:ogh-archimedean-field). The field $\mathbb{R}(x)$, with $x$ above each real number, is not Archimedean.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $G^+$ | the positive cone of a partially ordered group $G$ | @sec:ogh-po-groups |
| $x \vee y$, $x \wedge y$ | the least upper bound and the greatest lower bound in an l-group | @sec:ogh-l-groups |
| $g^+$, $g^-$ | the positive part $g \vee 1$ and the negative part $g^{-1} \vee 1$ | @sec:ogh-l-groups |
| $\varphi_e$ | Hölder's map with unit $e$ | @sec:ogh-holder |
| $m_n(g)$ | the integer $m$ with $e^m \le g^n < e^{m+1}$ | @sec:ogh-holder |
| $C_g$ | the smallest convex subgroup that contains $g > 0$ | @sec:ogh-convex |
