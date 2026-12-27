---
title: Induced homomorphisms
---

A map carries loops to loops and path homotopies to path homotopies. So it induces a homomorphism of fundamental groups. This section proves the rules for these homomorphisms. With them, homotopy equivalent spaces have isomorphic groups, and the group of a product is the product of the groups. In this section $f$ and $g$ are maps, and $\gamma$ and $\delta$ are loops.

## The homomorphism of a map

::: definition def:fgrp-induced (Induced homomorphism)
Let $f \colon X \to Y$ be a map and $x_0 \in X$. The **induced homomorphism** $f_* \colon \pi_1(X, x_0) \to \pi_1(Y, f(x_0))$ is $f_*[\gamma] = [f \circ \gamma]$.
:::

::: lean def:fgrp-induced
:::

The rule is well defined: if $H$ is a path homotopy from $\gamma$ to $\gamma'$, then $f \circ H$ is a path homotopy from $f \circ \gamma$ to $f \circ \gamma'$. It is a homomorphism, since $f \circ (\gamma \cdot \delta) = (f \circ \gamma) \cdot (f \circ \delta)$ by @eq:fgrp-product. Two rules follow at once from $(g \circ f) \circ \gamma = g \circ (f \circ \gamma)$ and $\mathrm{id} \circ \gamma = \gamma$:
$$ (g \circ f)_* = g_* \circ f_* , \qquad (\mathrm{id}_X)_* = \mathrm{id} . $$ {#eq:fgrp-functor}
In the language of F6, $\pi_1$ is a functor from spaces with a chosen point, and maps that keep the chosen point, to groups. A homeomorphism $f$ has an inverse $g$, and @eq:fgrp-functor gives $g_* f_* = \mathrm{id}$ and $f_* g_* = \mathrm{id}$. So homeomorphic spaces have isomorphic fundamental groups.

The rules already show that some maps do not exist. Let $A \subseteq X$ with the inclusion $i \colon A \to X$, and let $r \colon X \to A$ be a retraction (@def:htpy-retraction). Then $r \circ i = \mathrm{id}_A$, so $r_* i_* = \mathrm{id}$ on $\pi_1(A, a_0)$ for each $a_0 \in A$. Thus $i_*$ is injective and $r_*$ is surjective. Section 2.6 uses this for the disc and its boundary circle. For the torus, the circle $A = S^1 \times \{ (1, 0) \}$ is a retract, by the projection $(z, z') \mapsto (z, (1, 0))$. So the inclusion of the meridian induces an injective homomorphism, as Section 2.5 confirms: it is $m \mapsto (m, 0)$ from $\mathbb{Z}$ to $\mathbb{Z}^2$.

## Homotopic maps

Let $F$ be a homotopy from $f$ to $g \colon X \to Y$, and let $x_0 \in X$. The path $h(t) = F(x_0, t)$ is the track of the basepoint, from $f(x_0)$ to $g(x_0)$. The two homomorphisms $f_*$ and $g_*$ go to the groups at two points, and the track compares them.

::: theorem thm:fgrp-homotopy-invariance (Homotopy invariance) {lean="none: Mathlib has the equivalence of fundamental groupoids of a homotopy equivalence, but not the isomorphism of the fundamental groups"}
1. Let $F$ be a homotopy from $f$ to $g \colon X \to Y$ and $h(t) = F(x_0, t)$. Then $g_* = \beta_h \circ f_*$ as homomorphisms from $\pi_1(X, x_0)$ to $\pi_1(Y, g(x_0))$.
2. If $f \colon X \to Y$ is a homotopy equivalence, then $f_* \colon \pi_1(X, x_0) \to \pi_1(Y, f(x_0))$ is an isomorphism for each $x_0 \in X$.
:::

::: proof
1. Let $\gamma$ be a loop at $x_0$ and put $G(s, t) = F(\gamma(s), t)$, a map $I \times I \to Y$. It maps the bottom side of the square to $f \circ \gamma$, the top side to $g \circ \gamma$, and both vertical sides to $h$. In the convex square, the path along the bottom side and up the right side and the path up the left side and along the top side have the same ends $(0, 0)$ and $(1, 1)$. So they are path homotopic, by the remark after @def:fgrp-path-homotopy. Composed with $G$, this gives $(f \circ \gamma) \cdot h \simeq_p h \cdot (g \circ \gamma)$. Multiply on the left by $\bar{h}$ and use @prop:fgrp-path-laws: $g \circ \gamma \simeq_p \bar{h} \cdot (f \circ \gamma) \cdot h$. This says $g_*[\gamma] = \beta_h f_*[\gamma]$.
2. Let $g \colon Y \to X$ with $g f \simeq \mathrm{id}_X$ and $f g \simeq \mathrm{id}_Y$. Put $x_1 = g f(x_0)$. By part 1 and @eq:fgrp-functor, $g_* f_* = (g f)_* = \beta_h$ for a path $h$, which is an isomorphism by @thm:fgrp-basepoint. Here $f_*$ starts at $x_0$, and $g_*$ goes from $\pi_1(Y, f(x_0))$ to $\pi_1(X, x_1)$. So $g_*$ is surjective. In the same way $f_* g_* = (f g)_*$, with $f_*$ now at the point $x_1$, is an isomorphism, so $g_*$ is injective. Thus $g_*$ is an isomorphism, and $f_* = g_*^{-1} \beta_h$ is one too.
:::

Part 2 needs the care with basepoints. The map $g$ need not send $f(x_0)$ back to $x_0$, so $g_*$ and the inverse of $f_*$ live at different points, and $\beta_h$ connects them.

::: corollary cor:fgrp-contractible (Contractible spaces)
A contractible space is simply connected.
:::

::: proof
Let $X$ be contractible. By @def:htpy-contractible there are maps $f \colon X \to \{ * \}$ and $g \colon \{ * \} \to X$ with $g f \simeq \mathrm{id}_X$. Let $H$ be a homotopy from $\mathrm{id}_X$ to $g f$. For each $x$, the path $t \mapsto H(x, t)$ joins $x$ to the point $g(*)$, so $X$ is path-connected. By part 2 of @thm:fgrp-homotopy-invariance, $\pi_1(X, x_0)$ is isomorphic to the group of a point, which is trivial.
:::

::: lean cor:fgrp-contractible
:::

So each invariant of Chapter 1 now has a group. By @prop:htpy-punctured-space, $\pi_1(\mathbb{R}^n \setminus \{ 0 \}) \cong \pi_1(S^{n-1})$. By @ex:htpy-mobius the Möbius band has the group of the circle, and by @ex:htpy-letters each capital letter has the group of a point, the circle or the figure eight.

## Products

Let $\mathrm{pr}_X \colon X \times Y \to X$ and $\mathrm{pr}_Y \colon X \times Y \to Y$ be the two projections.

::: proposition prop:fgrp-product (Fundamental group of a product) {lean="none: Mathlib has the product of fundamental groupoids, but not the isomorphism of the fundamental groups"}
Let $x_0 \in X$ and $y_0 \in Y$. The map
$$ \pi_1(X \times Y, (x_0, y_0)) \to \pi_1(X, x_0) \times \pi_1(Y, y_0) , \qquad [\gamma] \mapsto ((\mathrm{pr}_X)_* [\gamma], (\mathrm{pr}_Y)_* [\gamma]) $$
is an isomorphism.
:::

::: proof
It is a homomorphism, since both components are. By @thm:spq-product-universal, a map into $X \times Y$ is a pair of maps, one into each factor. So a loop $\gamma$ at $(x_0, y_0)$ is a pair $(\alpha, \beta)$ of loops at $x_0$ and $y_0$, and a path homotopy in $X \times Y$ is a pair of path homotopies. The loop $(\alpha, \beta)$ goes to $([\alpha], [\beta])$, so the map is surjective. If $\alpha \simeq_p c_{x_0}$ by $H$ and $\beta \simeq_p c_{y_0}$ by $G$, then $(H, G)$ is a path homotopy from $(\alpha, \beta)$ to the constant loop. So the kernel is trivial.
:::

The proposition reduces the torus $T^2 \cong S^1 \times S^1$ to the circle, which Section 2.5 treats.

::: check chk:fgrp-functor
1. Let $f \colon X \to Y$ be a constant map. What is $f_*$?
2. Let $i \colon S^1 \to \mathbb{R}^2$ be the inclusion. What is $i_*$? Can you conclude from it that $\pi_1(S^1)$ is trivial?
3. Let $F(z, t) = e^{2\pi i t} z$ be a homotopy from $\mathrm{id}$ to $\mathrm{id}$ on $S^1 \subseteq \mathbb{C}$. What is the track $h$ of the basepoint $1$, and what does part 1 of @thm:fgrp-homotopy-invariance say here?
:::
