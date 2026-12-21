---
title: "Link: smooth orientations and de Rham"
---

G4 orients smooth manifolds by charts and integrates differential forms. This section compares that theory with the homological one of this chapter. The later chapters do not depend on it.

## Two kinds of orientation {#sec:pdual-link-orientation link=G4}

Let $M$ be a smooth $n$-manifold with an orientation in the sense of @def:stk-orientation. Fix the generator $g$ of $H_n(\mathbb{R}^n \mid 0)$ that the standard simplex gives. For a positive chart $(U, x)$ and $p \in U$, excision and the translation by $x(p)$ carry $g$ to a generator $\mu_p$ of $H_n(M \mid p)$. A linear map $A$ acts on $H_n(\mathbb{R}^n \mid 0)$ by the sign of $\det A$, since $GL_n(\mathbb{R})$ has two path components and a reflection has degree $-1$. A diffeomorphism that fixes $0$ acts as its derivative at $0$. Two positive charts differ by a map with positive Jacobian determinant, so they give the same $\mu_p$. The classes $\mu_p$ are locally consistent, since one chart serves a whole ball. So a smooth orientation gives a homological orientation.

Conversely, a homological orientation makes a chart with connected domain positive or negative, as it maps each $\mu_p$ to $g$ or to $- g$. So on a smooth manifold the two notions of orientability agree. The orientation double cover of @def:stk-orientation-cover is the cover $\hat{M}$ of @prop:pdual-orientation-cover, with the same two points over each $p$. @prop:stk-double-cover shows that it is oriented.

## Integrals and the fundamental class {#sec:pdual-link-integration link=G4}

Let $M$ be a compact connected oriented smooth $n$-manifold without boundary. By @thm:drc-de-rham the de Rham cohomology of $M$ is isomorphic to $H^\bullet(M; \mathbb{R})$, and the wedge product becomes the cup product. Under this isomorphism
$$ \int_M \omega = \langle [\omega], [M] \rangle , $$ {#eq:pdual-integral}
where $[M] \in H_n(M; \mathbb{R})$ is the fundamental class of the orientation. Both sides are linear maps on a space of dimension $1$, by @thm:drc-top-cohomology and @thm:pdual-top-homology. A form with support in a small ball of a positive chart and with integral $1$ gives $1$ on both sides.

Then @eq:drc-poincare-pairing becomes
$$ \int_M \omega \wedge \eta = \langle [\omega] \smile [\eta], [M] \rangle . $$
So @prop:drc-poincare-duality, which G4 states without proof, is part 1 of @thm:pdual-pairing with $R = \mathbb{R}$. The proof that G4 cites uses forms with compact support and Mayer-Vietoris on a good cover, the same induction as @lem:pdual-mv. Part 2 of @thm:drc-top-cohomology, that $H^n = 0$ for a nonorientable $M$, follows from part 2 of @thm:pdual-top-homology. Indeed @thm:coh-uct over $\mathbb{R}$ gives $H^n(M; \mathbb{R}) \cong \operatorname{Hom}(H_n(M), \mathbb{R}) \oplus \operatorname{Ext}(H_{n-1}(M), \mathbb{R})$. The first term is $0$, and the second is $0$ since $H_{n-1}(M)$ is finitely generated and $\mathbb{R}$ is divisible.

## The degree modulo 2 {#sec:pdual-link-degree link=G4}

Let $F \colon M \to N$ be a smooth map of closed $n$-manifolds, with $N$ connected. Then $F_* [M] = d \, [N]$ in $H_n(N; \mathbb{Z}/2) \cong \mathbb{Z}/2$, with the fundamental classes of @thm:pdual-fundamental-class. This is the degree of @def:cell-degree with $\mathbb{Z}/2$ in place of $\mathbb{Z}$. We claim that $d$ is the degree modulo 2 of @def:pou-mod2-degree.

Take a regular value $y$ with the preimages $x_1, \ldots, x_r$. Choose disjoint balls $B_i$ about the $x_i$ that $F$ maps diffeomorphically onto a ball about $y$. By @thm:pdual-top-homology, $[N]$ maps to the generator of $H_n(N \mid y; \mathbb{Z}/2)$. The image of $[M]$ in $H_n(M \mid \{ x_1, \ldots, x_r \}; \mathbb{Z}/2)$ is the sum of the local generators, one for each $B_i$, by excision. Each goes to the generator at $y$. So $d \equiv r$ modulo $2$. Since $F_*$ depends only on the homotopy class of $F$, this proves @thm:pou-mod2-degree again when $N$ is closed. With orientations and $\mathbb{Z}$, the same argument counts the $x_i$ with the signs of the Jacobian determinants.
