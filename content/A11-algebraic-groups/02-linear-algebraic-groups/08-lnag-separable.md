---
title: Separable maps and characteristic $0$
---

In characteristic $p$ a bijective homomorphism need not be an isomorphism, and the Lie algebra of an intersection can be too small. Both failures come from inseparable extensions of function fields. We define separable morphisms, and we prove with group schemes that the second failure does not happen in characteristic $0$.

## Separable morphisms

Let $\varphi \colon X \to Y$ be a dominant morphism of irreducible varieties. Then $\varphi^*$ is an embedding of function fields $k(Y) \to k(X)$ (@thm:mrat-function-fields).

::: definition def:lnag-separable (Separable morphism) {lean="none: Mathlib has no morphisms of varieties as sets of points"}
A dominant morphism $\varphi \colon X \to Y$ of irreducible varieties is a **separable morphism** when $k(X)$ is separably generated over $\varphi^*k(Y)$. This means that there is a transcendence basis $t_1, \dots, t_d$ of $k(X)$ over $\varphi^*k(Y)$ such that $k(X)$ is a [[separable-extension|separable]] algebraic extension of $\varphi^*k(Y)(t_1, \dots, t_d)$.
:::

In characteristic $0$ each algebraic extension is separable, so each dominant morphism is separable.

::: example ex:lnag-frobenius (The Frobenius of the additive group)
Let $p > 1$ and $F \colon \mathbb{G}_a \to \mathbb{G}_a$, $F(x) = x^p$. It is a homomorphism, since $(x + y)^p = x^p + y^p$. It is injective, since $x^p = y^p$ gives $(x - y)^p = 0$, and it is onto, since $k$ is algebraically closed. Its pullback maps $t$ to $t^p$, so $F^*k(t) = k(t^p)$, and $k(t)$ is purely inseparable of degree $p$ over $k(t^p)$. So $F$ is not separable. Its differential is multiplication by $pt^{p-1} = 0$ (@ex:tspc-fibre). So $F$ is not an isomorphism: an isomorphism has a bijective differential by @thm:lnag-lie-algebra, part 3. Also $F^*$ is not onto, since $t \notin k[t^p]$.
:::

So a bijective homomorphism of algebraic groups need not be an isomorphism. @exr:lnag-frobenius-inverse asks for the inverse map of $F$.

## Intersections in characteristic 0

::: proposition prop:lnag-char-zero-intersection (Lie algebra of an intersection) {lean="none: Mathlib has no Lie algebra of a group scheme"}
Let $\operatorname{char} k = 0$, and let $H, K$ be closed subgroups of an algebraic group $G$. Then
$$ \operatorname{Lie}(H \cap K) = \operatorname{Lie}(H) \cap \operatorname{Lie}(K) . $$
:::

*Plan of the proof.* The ideal $J_H + J_K$ defines a closed subgroup scheme $M$ of $G$. Its Lie algebra is $\operatorname{Lie}(H) \cap \operatorname{Lie}(K)$ in every characteristic. In characteristic $0$ it is smooth, so it is the group scheme of the algebraic group $H \cap K$.

::: proof
Let $A = k[G]$, and regard $G$ as a smooth group scheme with $\mathcal{O}(G) = A$ (@thm:agsc-points). The ideals $J_H$ and $J_K$ are the kernels of the maps of Hopf algebras $A \to k[H]$ and $A \to k[K]$ (@thm:agsc-points). So $\Delta(J_H) \subseteq J_H \otimes A + A \otimes J_H$, with the same for $J_K$, and both ideals are stable under the antipode and lie in $I_G$. So $J = J_H + J_K$ has the same properties, and it defines a closed subgroup scheme $M$ with $\mathcal{O}(M) = A/J$ (@prop:tnag-closed, @lem:agsc-closed-subgroup).

*Step 1: the Lie algebra of $M$.* By @thm:agsc-lie-algebra, part 4, $\operatorname{Lie}(M)$ is the set of the $D \in \operatorname{Lie}(G)$ with $D(J) = 0$. A linear map vanishes on $J_H + J_K$ exactly when it vanishes on $J_H$ and on $J_K$. So $\operatorname{Lie}(M) = \operatorname{Lie}(H) \cap \operatorname{Lie}(K)$. This step holds in every characteristic.

*Step 2: $M$ is smooth.* Since $\operatorname{char} k = 0$, the group scheme $M$ is smooth by @thm:agsc-cartier. So $A/J$ has no nonzero nilpotent elements (@def:agsc-smooth), and $J$ is a radical ideal.

*Step 3: the points of $M$.* The points of $M$ are the homomorphisms $A/J \to k$, that is, the points of $G$ where all of $J_H$ and $J_K$ vanish. This set is $H \cap K$. Since $J$ is radical, it is the ideal $J_{H \cap K}$ of $H \cap K$ by the Nullstellensatz, and $A/J = k[H \cap K]$. So by @thm:agsc-points the smooth group scheme $M$ is the group scheme of the algebraic group $H \cap K$, and $\operatorname{Lie}(H \cap K) = \operatorname{Lie}(M)$.

Steps 1 and 3 give the claim.
:::

In @ex:lnag-strict we have $A/J = k[x]/(x^p)$, which has the nilpotent element $x$. So $M$ is not smooth there, and its Lie algebra $k \times 0$ is larger than $\operatorname{Lie}(H \cap K) = 0$. @exr:lnag-intersection-char-p asks which step of the proof fails.

## Equivariant morphisms

Let $G$ be a connected algebraic group. A *homogeneous space* of $G$ is a variety with a transitive action of $G$. A morphism $\varphi \colon X \to Y$ of homogeneous spaces is *equivariant* when $\varphi(gx) = g\varphi(x)$ for all $g$ and $x$. The following theorem is stated, and it is not proved here. No proof in this book uses it.

::: theorem thm:lnag-equivariant (Bijective equivariant morphisms, stated) {lean="none: Mathlib has no actions of algebraic groups on varieties as sets of points"}
Let $\varphi \colon X \to Y$ be an equivariant morphism of homogeneous spaces of a connected algebraic group $G$. Then $\varphi$ is an isomorphism exactly when it is bijective and $d_x\varphi \colon T_xX \to T_{\varphi(x)}Y$ is bijective for some $x \in X$ [@springer1998, Theorem 5.3.2(iii)].
:::

For $p > 1$ let $G = \mathbb{G}_a$ act on $X = k$ by $g \cdot x = x + g$ and on $Y = k$ by $g \cdot y = y + g^p$. The Frobenius $F$ of @ex:lnag-frobenius is equivariant and bijective, and its differential is $0$ at each point. In agreement with the theorem, $F$ is not an isomorphism.

::: check chk:lnag-separable
1. Let $\varphi \colon \mathbb{G}_m \to \mathbb{G}_m$ be $t \mapsto t^2$. For which $p$ is $\varphi$ separable?
2. Show that $\operatorname{Lie}(H \cap K) \subseteq \operatorname{Lie}(H) \cap \operatorname{Lie}(K)$ in every characteristic.
3. Let $p > 1$. Find the differential of $t \mapsto t^p$ on $\mathbb{G}_m$.
:::
