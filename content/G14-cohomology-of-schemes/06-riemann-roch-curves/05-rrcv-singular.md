---
title: Singular curves
---

In this section $k$ is algebraically closed, and $C$ is a reduced curve over $k$ with the components $C_1, \dots, C_s$.

## The cost of a singular point

Let $\pi : \widetilde{C} \to C$ be the disjoint union of the [[normalization-of-scheme|normalizations]] of the $C_i$. The curve $\widetilde{C}$ is smooth, and $\pi$ is finite (@thm:mph-normalization). For a point $P$ of $C$ let $\widetilde{\mathcal{O}}_P$ be the stalk of $\pi_\ast\mathcal{O}_{\widetilde{C}}$ at $P$. It is the integral closure of $\mathcal{O}_{C, P}$ in the product of the function fields of the components through $P$. Since $C$ is reduced, there is an exact sequence
$$ 0 \to \mathcal{O}_C \to \pi_\ast\mathcal{O}_{\widetilde{C}} \to \mathcal{S} \to 0 , $$ {#eq:rrcv-normalization}
where $\mathcal{S}$ has finite support. Let $\delta_P = \dim_k\mathcal{S}_P = \dim_k\widetilde{\mathcal{O}}_P/\mathcal{O}_{C, P}$. For irreducible curves this is the number of @def:blw-delta. It is $0$ exactly at the smooth points.

::: proposition prop:rrcv-singular-genus (Genus of a singular curve) {lean="none: Mathlib has no arithmetic genus of a curve"}
Let $k$ be algebraically closed and $C$ a reduced connected curve over $k$. Let $g_1, \dots, g_s$ be the genera of the normalizations of its components. Then
$$ h^1(\mathcal{O}_C) = p_a(C) = \sum_{i=1}^s (g_i - 1) + 1 + \sum_{P \in C}\delta_P . $$ {#eq:rrcv-singular-genus}
:::

::: proof
The Euler characteristic of @eq:rrcv-normalization gives $\chi(\mathcal{O}_C) = \sum_i (1 - g_i) - \sum_P\delta_P$. And $p_a = 1 - \chi(\mathcal{O}_C)$, with $h^0(\mathcal{O}_C) = 1$ by @prop:vlc-constants.
:::

This extends @thm:blw-genus from plane curves to all reduced curves. @fig:rrcv-delta shows the simplest singular points.

::: figure fig:rrcv-delta {fig=g14-rrcv-delta width=0.98}
A node, a cusp, a tacnode and a triple point in the plane, with the number $\delta$ of conditions that a function on the normalization must satisfy.
:::

::: example ex:rrcv-three-lines (A quartic, and three lines)
A plane quartic has $p_a = 3$ (@eq:sfin-plane-genus). If it is irreducible with exactly one singular point $P$, and $\delta_P = 1$, then its normalization has genus $2$.

Three lines through one point of a plane form a cubic, so $p_a = 1$. The formula says $1 = -3 + 1 + \delta$, so $\delta = 3$. The three coordinate axes of space also meet in one point $P$. Here $\mathcal{O}_{C, P}$ consists of all triples in $\widetilde{\mathcal{O}}_P$ with the same value at the three points over $P$. For a triple $(a, b, c)$ with the common value $e$ is the restriction of $a(x) + b(y) + c(z) - 2e$. So $\delta = 2$ and $p_a = 0$.
:::

::: lemma lem:rrcv-delta-one (Points with one condition) {lean="none: left to a later pass"}
Let $k$ be algebraically closed, $C$ a reduced curve and $P$ a point with $\delta_P = 1$. Then the maximal ideal $\mathfrak{m}_P$ of $\mathcal{O}_{C, P}$ is an ideal of $\widetilde{\mathcal{O}}_P$, and one of the following holds.

1. There are exactly two points $P_1, P_2$ over $P$, and $\mathcal{O}_{C, P} = \{a \in \widetilde{\mathcal{O}}_P : a(P_1) = a(P_2)\}$.
2. There is exactly one point $P'$ over $P$. If $t$ generates its maximal ideal, then $\mathcal{O}_{C, P} = k + t^2\widetilde{\mathcal{O}}_P$.
:::

::: proof
The $\mathcal{O}_{C, P}$-module $\widetilde{\mathcal{O}}_P/\mathcal{O}_{C, P}$ has length $1$, so $\mathfrak{m}_P$ kills it. Hence $\mathfrak{m}_P\widetilde{\mathcal{O}}_P \subseteq \mathcal{O}_{C, P}$. This ideal does not contain $1$, because all points over $P$ are zeros of $\mathfrak{m}_P$. So it is $\mathfrak{m}_P$, and $\dim_k\widetilde{\mathcal{O}}_P/\mathfrak{m}_P = 2$. The ideals of $\widetilde{\mathcal{O}}_P$ of codimension $2$ belong to the divisors $P_1 + P_2$ and $2P'$ over $P$. Finally $\mathcal{O}_{C, P} = k + \mathfrak{m}_P$.
:::

A point as in part 1 is a *node*, and a point as in part 2 is a *cusp*. A **nodal curve** is a reduced curve that has no singular points other than nodes. At a node the two branches can belong to the same component or to two components.

## Line bundles

::: theorem thm:rrcv-singular-picard (Picard group of a singular curve) {lean="none: Mathlib has the Picard group of a ring, but not that of a projective curve"}
Let $k$ be algebraically closed and $C$ a reduced curve over $k$ with the normalization $\pi : \widetilde{C} \to C$ as above.

1. There is an exact sequence
$$ 1 \to H^0(C, \mathcal{O}_C^\times) \to H^0(\widetilde{C}, \mathcal{O}_{\widetilde{C}}^\times) \to \bigoplus_{P}\widetilde{\mathcal{O}}_P^\times/\mathcal{O}_{C, P}^\times \to \operatorname{Pic} C \xrightarrow{\ \pi^\ast\ } \operatorname{Pic}\widetilde{C} \to 1 , $$ {#eq:rrcv-picard}
   where $P$ runs through the singular points.
2. The group $\widetilde{\mathcal{O}}_P^\times/\mathcal{O}_{C, P}^\times$ is $k^\times$ at a node, by $a \mapsto a(P_1)/a(P_2)$. It is the additive group $k$ at a cusp, by $a_0 + a_1t + \cdots \mapsto a_1/a_0$.
:::

::: proof

1. The sheaf $\pi_\ast\mathcal{O}_{\widetilde{C}}^\times/\mathcal{O}_C^\times$ is concentrated in the finitely many singular points, with the stalks $\widetilde{\mathcal{O}}_P^\times/\mathcal{O}_{C, P}^\times$. So its $H^0$ is their sum, and its $H^1$ is $0$. By @cor:shfc-picard $H^1(C, \mathcal{O}_C^\times) = \operatorname{Pic} C$. The long exact sequence is therefore @eq:rrcv-picard with $H^1(C, \pi_\ast\mathcal{O}_{\widetilde{C}}^\times)$ in the place of $\operatorname{Pic}\widetilde{C}$. By part 2 of @cor:shfc-leray the two groups are equal if $R^1\pi_\ast\mathcal{O}_{\widetilde{C}}^\times = 0$. The last map is then $\pi^\ast$, because both maps pull back the transition functions of a line bundle. Let $V$ be an affine neighbourhood of a point $P$ such that all components of $V$ contain $P$. By @prop:shfc-direct-image we must show that each line bundle $\mathcal{M}$ on $\pi^{-1}(V)$ is trivial on $\pi^{-1}(V')$ for a smaller neighbourhood $V'$. The scheme $\pi^{-1}(V)$ is affine, so $\mathcal{M}$ has a section with nonzero values at the finitely many points over $P$. Its zeros form a finite set. Remove the image of this set from $V$.
2. At a node the map $a \mapsto a(P_1)/a(P_2)$ is a homomorphism onto $k^\times$, and its kernel is $\mathcal{O}_{C, P}^\times$ by @lem:rrcv-delta-one. At a cusp $(a_0 + a_1t)(b_0 + b_1t) \equiv a_0b_0 + (a_0b_1 + a_1b_0)t$ modulo $t^2$. So $a \mapsto a_1/a_0$ is a homomorphism onto $k$, and the elements with $a_1 = 0$ are its kernel.
:::

A line bundle on a nodal curve is thus a line bundle on the normalization with a glueing: an isomorphism of the fibres at $P_1$ and $P_2$ for each node.

::: example ex:rrcv-nodal-cubic (Singular cubics)
Let $C$ be an irreducible plane cubic with a node. Its normalization is $\mathbb{P}^1$. The global units on both curves are the constants. So $1 \to k^\times \to \operatorname{Pic} C \to \mathbb{Z} \to 0$ is exact. It splits, because $\mathbb{Z}$ is free, and $\operatorname{Pic} C \cong k^\times \times \mathbb{Z}$. With a cusp we get $k \times \mathbb{Z}$. So the classes of degree $0$ form the group $k^\times$ or $k$. For a smooth cubic they form the group of the points (@prop:rrcv-genus-one).
:::

## Forms at a singular point

The sheaf $\omega^\circ$ also has a description on the normalization (@fig:rrcv-node). Let $\Omega_K$ be the space of rational forms on $\widetilde{C}$, a family of one rational form for each component.

::: proposition prop:rrcv-nodal-dualizing (Dualizing sheaf of a reduced curve) {lean="none: Mathlib has no dualizing sheaves"}
Let $k$ be algebraically closed and $C$ a reduced curve over $k$ with the normalization $\pi : \widetilde{C} \to C$.

1. The dualizing sheaf $\omega^\circ_C$ is the sheaf of the rational forms $\omega$ on $\widetilde{C}$ such that at each point $P$ of the open set
$$ \sum_{\pi(P') = P}\operatorname{Res}_{P'}(a\omega) = 0 \qquad \text{for all } a \in \mathcal{O}_{C, P} . $$ {#eq:rrcv-rosenlicht}

2. At a node these are the forms with at most simple poles at $P_1$ and $P_2$ and with $\operatorname{Res}_{P_1}\omega + \operatorname{Res}_{P_2}\omega = 0$. The sheaf $\omega^\circ_C$ is invertible there. So a nodal curve is Gorenstein, and $\deg\omega^\circ_C = 2p_a - 2$.
:::

::: figure fig:rrcv-node {fig=g14-rrcv-node width=0.9}
A node and its two branches. A section of the dualizing sheaf is a form on the normalization with simple poles at the two points over the node. The residues are opposite.
:::

::: proof

1. The proof puts $\omega^\circ_C$ between $\pi_\ast\Omega_{\widetilde{C}}$ and the sheaf of @eq:rrcv-rosenlicht and compares lengths.

   *The sheaf consists of rational forms.* We have $\operatorname{Hom}(\kappa(P), \omega^\circ_C) = H^1(\kappa(P))^\vee = 0$ for each point $P$. So $\omega^\circ_C$ has no nonzero sections with finite support. By @thm:sdua-residues the differentials with the sum of the residues are the dualizing sheaf of each component of $\widetilde{C}$. So $\Omega_{\widetilde{C}}$ with the sum of all residues is the dualizing sheaf of the disjoint union $\widetilde{C}$, and @prop:sdua-finite gives
$$ \pi_\ast\Omega_{\widetilde{C}} \cong \mathcal{H}om(\pi_\ast\mathcal{O}_{\widetilde{C}}, \omega^\circ_C) , \qquad e(\varphi) = \varphi(1) , \qquad \operatorname{res} = \operatorname{tr}_C \circ\, e_\ast . $$
   At the generic points $\pi$ is an isomorphism, so $e : \pi_\ast\Omega_{\widetilde{C}} \to \omega^\circ_C$ is an isomorphism there. Neither sheaf has sections with finite support. So $e$ is injective, and $\pi_\ast\Omega_{\widetilde{C}} \subseteq \omega^\circ_C \subseteq \Omega_K$.

   *The length.* The quotient $\mathcal{T} = \omega^\circ_C/\pi_\ast\Omega_{\widetilde{C}}$ has finite support. By part 3 of @thm:rrcv-riemann-roch on $C$ and on the components of $\widetilde{C}$
$$ \dim_k H^0(\mathcal{T}) = \chi(\omega^\circ_C) - \chi(\Omega_{\widetilde{C}}) = \chi(\mathcal{O}_{\widetilde{C}}) - \chi(\mathcal{O}_C) = \sum_P\delta_P . $$ {#eq:rrcv-dualizing-length}

   *The residues are $0$.* Let $\omega$ be in the stalk of $\omega^\circ_C$ at $P$. It defines an element of $\mathcal{T}_P \subseteq H^0(\mathcal{T})$. Its image in $H^1(C, \pi_\ast\Omega_{\widetilde{C}}) = H^1(\widetilde{C}, \Omega_{\widetilde{C}})$ is, up to sign, the class of the principal parts of $\omega$ at the points over $P$ (@prop:sdua-repartitions). This class maps to $0$ in $H^1(C, \omega^\circ_C)$. Since $\operatorname{res} = \operatorname{tr}_C \circ\, e_\ast$, we get $\sum_{P'}\operatorname{Res}_{P'}\omega = 0$. For $a \in \mathcal{O}_{C, P}$ the form $a\omega$ is also in the stalk. This is @eq:rrcv-rosenlicht.

   *Nothing is missing.* Let $W_P$ be the space of the forms with @eq:rrcv-rosenlicht and $\widetilde{\Omega}_P$ the stalk of $\pi_\ast\Omega_{\widetilde{C}}$. The pairing
$$ W_P/\widetilde{\Omega}_P \times \widetilde{\mathcal{O}}_P/\mathcal{O}_{C, P} \to k , \qquad (\omega, a) \mapsto \sum_{\pi(P') = P}\operatorname{Res}_{P'}(a\omega) $$
   is well defined. Let $\omega$ have a pole of order $m \geq 1$ at a point $P'$ over $P$. There is an $a \in \widetilde{\mathcal{O}}_P$ with a zero of order $m - 1$ at $P'$ and with zeros of high order at the other points over $P$. Then the sum is not $0$. So $\dim_k W_P/\widetilde{\Omega}_P \leq \delta_P$. By @eq:rrcv-dualizing-length equality holds for all $P$, and $W_P$ is the stalk of $\omega^\circ_C$.
2. By @lem:rrcv-delta-one $\mathcal{O}_{C, P} = k + \mathfrak{m}_P$, where $\mathfrak{m}_P$ consists of the functions that vanish at $P_1$ and $P_2$. The condition for all $a \in \mathfrak{m}_P$ says that the poles are at most simple. The condition for $a = 1$ is the one on the residues. Let $\omega_0$ be a form with simple poles and with the residues $1$ and $-1$. Each other form in the stalk is $b\omega_0$ with $b \in \widetilde{\mathcal{O}}_P$ and $b(P_1) - b(P_2) = 0$. So $\omega_0$ is a basis. The degree is part 2 of @thm:rrcv-riemann-roch.
:::

Compare @fig:rrcv-node with the form $dt/(t(t + 1))$ of @ex:sdua-node-cusp. The three axes in space are not Gorenstein. There @eq:rrcv-rosenlicht allows the simple poles with three residues whose sum is $0$. This is a space of dimension $2$ modulo $\mathfrak{m}_P\omega^\circ_C$, so one generator does not suffice.

::: check chk:rrcv-singular

1. An irreducible plane curve of degree $5$ has four nodes and one cusp, and no other singular point. Find the genus of its normalization.
2. Two copies of $\mathbb{P}^1$ meet in $n$ nodes, and the curve has no other singular point. Find $p_a$ and $\deg\omega^\circ$ on each component.
3. Where does the proof of @thm:rrcv-singular-picard use that $C$ is reduced?
:::
