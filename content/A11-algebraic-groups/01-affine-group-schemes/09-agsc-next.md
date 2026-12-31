---
title: What comes next
---

From Chapter 2 to Chapter 11 the field $k$ is algebraically closed. By @thm:agsc-points an algebraic group is then a smooth algebraic group scheme, and we write $k[G]$ for $\mathcal{O}(G)$. A rational representation is a comodule, so by @prop:agsc-regular every algebraic group lies in some $\mathrm{GL}_n$ (Chapter 2). Chapter 5 writes a closed subgroup as the stabilizer of a line by @prop:agsc-stabilizer, and builds $G/H$ from it.

Some facts about varieties need group schemes in their proofs. Let $\operatorname{char} k = 0$ and $H, K \subseteq G$ closed. The group scheme $H \cap K$ has the Lie algebra $\operatorname{Lie}(H) \cap \operatorname{Lie}(K)$, and by @thm:agsc-cartier it is smooth, so it is the variety $H \cap K$. In characteristic $p$ this fails: in $\mathbb{G}_a^2$ the line $y = 0$ and the curve $y = x^p$ meet in one point, and both have the tangent line $y = 0$.

Group schemes that are not smooth return in Chapter 11, where the Frobenius kernels explain why a Frobenius twist has a zero differential, and in Chapter 12, where two groups can become isomorphic only over $\overline{k}$. The volume builds no quotient of group schemes; see [@milne2015a, Chapter 7].

::: check chk:agsc-next
1. Why is an algebraic group of Chapter 2 the same as a smooth algebraic group scheme over $k = \overline{k}$?
2. Where does the proof of $\operatorname{Lie}(H \cap K) = \operatorname{Lie}(H) \cap \operatorname{Lie}(K)$ use characteristic $0$?
3. Compute the Lie algebras of the line $y = 0$ and of the curve $y = x^p$ in $\mathbb{G}_a^2$, and the Lie algebra of their intersection as a group scheme.
:::
