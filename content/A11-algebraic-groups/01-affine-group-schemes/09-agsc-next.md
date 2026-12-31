---
title: What comes next
---

From Chapter 2 to Chapter 11 the field $k$ is algebraically closed. By @thm:agsc-points an algebraic group is then an affine variety with a group law given by polynomial maps, and it is the same as a smooth algebraic group scheme. We write $k[G]$ for $\mathcal{O}(G)$, and we work with the points.

The tools of this chapter stay in use. A rational representation of $G$ is a comodule of $k[G]$, and by @prop:agsc-regular it lies in a sum of copies of $k[G]$. Chapter 2 uses this to put every algebraic group into some $\mathrm{GL}_n$. Chapter 5 uses @prop:agsc-stabilizer with an exterior power to write a closed subgroup $H$ as the stabilizer of a line, and builds the quotient $G/H$ from it. Chapter 2 defines the Lie algebra as the tangent space at $e$, and by @thm:agsc-points it is $\operatorname{Lie}(G)$ of @def:agsc-lie-algebra, with the bracket of @thm:agsc-lie-algebra.

Some facts about varieties need group schemes in their proofs. Let $\operatorname{char} k = 0$, and let $H$ and $K$ be closed subgroups of $G$. The intersection of the two group schemes has the Lie algebra $\operatorname{Lie}(H) \cap \operatorname{Lie}(K)$ by the definition over $k[\varepsilon]$. By @thm:agsc-cartier it is smooth, so it is the variety $H \cap K$. Chapter 2 proves in this way that $\operatorname{Lie}(H \cap K) = \operatorname{Lie}(H) \cap \operatorname{Lie}(K)$. In characteristic $p$ this fails: in $\mathbb{G}_a^2$ the line $y = 0$ and the curve $y = x^p$ meet in one point, but both have the tangent line $y = 0$.

Group schemes that are not smooth return twice. In Chapter 11, $k$ has characteristic $p$, and the Frobenius morphism of @def:agsc-frobenius gives the Frobenius twist of a representation. The kernels $G_{(r)}$ and their Lie algebras from Section 1.8 explain why a twisted representation has a zero differential. In Chapter 12 the field $k$ is arbitrary again, and an algebraic group over $k$ is given by its Hopf algebra, as in this chapter. Two groups over $k$ can then become isomorphic only over $\overline{k}$.

The volume builds no quotient of group schemes and no group scheme that is not affine. Milne's notes treat algebraic groups that are not affine, and they build the quotients of group schemes in [@milne2015a, Chapter 7].

::: check chk:agsc-next
1. Why is an algebraic group of Chapter 2 the same as a smooth algebraic group scheme over $k = \overline{k}$?
2. Where does the proof of $\operatorname{Lie}(H \cap K) = \operatorname{Lie}(H) \cap \operatorname{Lie}(K)$ use characteristic $0$?
3. Compute the Lie algebras of the line $y = 0$ and of the curve $y = x^p$ in $\mathbb{G}_a^2$, and the Lie algebra of their intersection as a group scheme.
:::
