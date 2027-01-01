---
title: What comes next
---

From Chapter 2 to Chapter 11 the field $k$ is algebraically closed. By @thm:agsc-points an algebraic group is then a smooth algebraic group scheme, and we write $k[G]$ for $\mathcal{O}(G)$. A rational representation is a comodule, so a subcomodule $V \subseteq k[G]$ of finite dimension that contains generators of $k[G]$ (@thm:rphf-finiteness) puts $G$ into $\mathrm{GL}(V)$ as a closed subgroup (Chapter 2). Chapter 5 writes a closed subgroup as the stabilizer of a line by @prop:agsc-stabilizer, and builds $G/H$ from it.

Some facts about varieties need group schemes. For closed $H, K \subseteq G$ with the ideals $J_H$ and $J_K$, the group scheme $H \cap K = V(J_H + J_K)$ has the Lie algebra $\operatorname{Lie}(H) \cap \operatorname{Lie}(K)$ in every characteristic, since a derivation into $k_e$ kills $J_H + J_K$ exactly when it kills both ideals. In characteristic $0$ this group scheme is smooth by @thm:agsc-cartier, so it is the variety $H \cap K$, and the variety has the same Lie algebra. In characteristic $p$ this fails: in $\mathbb{G}_a^2$ the line $y = 0$ and the curve $y = x^p$ meet in one point and have the same tangent line.

Group schemes that are not smooth return in Chapter 11, where the Frobenius kernels explain why a Frobenius twist has a zero differential. They return in Chapter 12, where two groups can become isomorphic only over $\overline{k}$. The volume builds no quotient of group schemes; see [@milne2015a, Chapter 7].

::: check chk:agsc-next
1. Why is an algebraic group of Chapter 2 the same as a smooth algebraic group scheme over $k = \overline{k}$?
2. Where does the proof that the variety $H \cap K$ has the Lie algebra $\operatorname{Lie}(H) \cap \operatorname{Lie}(K)$ use characteristic $0$?
3. Compute the Lie algebras of the line $y = 0$ and of the curve $y = x^p$ in $\mathbb{G}_a^2$, and the Lie algebra of their intersection as a group scheme.
:::
