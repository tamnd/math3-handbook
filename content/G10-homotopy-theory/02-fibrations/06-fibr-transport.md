---
title: Transport along paths
---

A covering has a way to move the fibre over one point to the fibre over another: lift a path in the base from each point of the first fibre. A Hurewicz fibration does the same, but the lifts are not unique. This section shows that the result is unique up to homotopy. So the fibres over one path component of the base are homotopy equivalent, and the loops of the base act on the homotopy classes of maps into the fibre.

In this section $p \colon E \to B$ is a Hurewicz fibration, and $F_b = p^{-1}(b)$ for $b \in B$.

## Lifts of squares

The proofs below lift homotopies that are given on three sides of a square. The next lemma turns them into the form of the definition.

::: lemma lem:fibr-square-lift (Lifting a family of squares) {lean="none: Mathlib has no Hurewicz fibrations"}
Let $Y$ be a space and $\Gamma \colon Y \times I \times I \to B$ a map, with the points written $(y, t, u)$. Let $L$ be a map on $Y \times (0 \times I \cup I \times \{ 0, 1 \})$ with $p \circ L = \Gamma$ there. Then $L$ extends to a map $\tilde{\Gamma} \colon Y \times I \times I \to E$ with $p \circ \tilde{\Gamma} = \Gamma$.
:::

::: proof
Identify $I \times I$, with the coordinates $(t, u)$, with the set $Q = [-1, 1] \times I$ of @lem:fibr-cube-pairs for $k = 1$, by $(t, u) \mapsto (2u - 1, t)$. Then the set $0 \times I \cup I \times \{ 0, 1 \}$ becomes the union $Q_0 \cup S$ of the bottom and the two sides. Let $\Phi$ be the homeomorphism of @lem:fibr-cube-pairs, with $\Phi(Q_0) = Q_0 \cup S$, and let $\Theta = \mathrm{id}_Y \times \Phi$. The homotopy $\Gamma \circ \Theta$ on $(Y \times [-1, 1]) \times I$ has the lift $L \circ \Theta$ on $(Y \times [-1, 1]) \times 0$. Since $p$ is a Hurewicz fibration, there is a lift $K$ of $\Gamma \circ \Theta$ that extends it. Then $\tilde{\Gamma} = K \circ \Theta^{-1}$.
:::

## Transport

Let $\gamma$ be a path in $B$ from $b_0$ to $b_1$. The homotopy $G(x, t) = \gamma(t)$ on $F_{b_0} \times I$ starts at the constant map with the value $b_0$, and the inclusion $F_{b_0} \to E$ lifts it. Let $\tilde{G}$ be a lift of $G$ that starts at the inclusion. Its end $x \mapsto \tilde{G}(x, 1)$ lies over $\gamma(1) = b_1$. We call the map
$$ L_\gamma \colon F_{b_0} \to F_{b_1} , \qquad L_\gamma(x) = \tilde{G}(x, 1) , $$
a transport along $\gamma$. It depends on the choice of $\tilde{G}$, but only up to homotopy, as the next proposition shows.

::: proposition prop:fibr-transport (Transport along paths) {lean="none: Mathlib has no Hurewicz fibrations"}
Let $p \colon E \to B$ be a Hurewicz fibration.

1. Let $\gamma$ and $\gamma'$ be paths from $b_0$ to $b_1$ that are homotopic rel their ends. Then each transport along $\gamma$ is homotopic to each transport along $\gamma'$. We write $[L_\gamma]$ for the homotopy class.
2. For the constant path, $L_{c_{b_0}} \simeq \mathrm{id}$. For a path $\delta$ from $b_1$ to $b_2$, $L_{\gamma \cdot \delta} \simeq L_\delta \circ L_\gamma$.
3. Each $L_\gamma$ is a homotopy equivalence, with the homotopy inverse $L_{\bar{\gamma}}$. So two fibres over points of one path component of $B$ are homotopy equivalent.
:::

::: proof
1. Let $H$ be a homotopy rel ends from $\gamma$ to $\gamma'$, with $H(\cdot, u) = \gamma_u$. Let $\tilde{G}$ and $\tilde{G}'$ be the lifts that define the two transports. Let $\Gamma(x, t, u) = \gamma_u(t)$ on $F_{b_0} \times I \times I$. Define $L$ as the inclusion $x$ at $t = 0$, as $\tilde{G}$ at $u = 0$, and as $\tilde{G}'$ at $u = 1$. These fit, and $p \circ L = \Gamma$ there. By @lem:fibr-square-lift there is a lift $\tilde{\Gamma}$ of $\Gamma$ that extends $L$. On the edge $t = 1$ it lies over $\gamma_u(1) = b_1$. So $(x, u) \mapsto \tilde{\Gamma}(x, 1, u)$ is a homotopy in $F_{b_1}$ from $L_\gamma$ to $L_{\gamma'}$.
2. The constant homotopy $\tilde{G}(x, t) = x$ lifts the constant path, and it gives $L_{c_{b_0}} = \mathrm{id}$. By part 1 every other transport along $c_{b_0}$ is homotopic to it. For the second claim, let $\tilde{G}$ and $\tilde{D}$ be the lifts that define $L_\gamma$ and $L_\delta$. The map equal to $\tilde{G}(x, 2t)$ for $t \le \frac12$ and to $\tilde{D}(L_\gamma(x), 2t - 1)$ for $t \ge \frac12$ is continuous, by @thm:tmap-pasting. It lifts the homotopy $(x, t) \mapsto (\gamma \cdot \delta)(t)$ and starts at the inclusion. Its end is $L_\delta L_\gamma$, so this map is a transport along $\gamma \cdot \delta$. Part 1 gives the claim for every transport.
3. By @prop:fgrp-path-laws, $\gamma \cdot \bar{\gamma}$ is homotopic rel ends to $c_{b_0}$, and $\bar{\gamma} \cdot \gamma$ to $c_{b_1}$. By parts 1 and 2, $L_{\bar{\gamma}} L_\gamma \simeq L_{\gamma \cdot \bar{\gamma}} \simeq \mathrm{id}$, and in the same way $L_\gamma L_{\bar{\gamma}} \simeq \mathrm{id}$.
:::

For a covering the lifts of paths are unique, and $L_\gamma$ is the bijection of fibres of G5. For the product $B \times F$ one transport is the identity of $F$, with the constant lift in the factor $F$.

## Fibre homotopy equivalence

::: definition def:fibr-fibre-homotopy-equivalence (Fibre homotopy equivalence) {lean="none: Mathlib has no fibre homotopy equivalences"}
Let $p_1 \colon E_1 \to A$ and $p_2 \colon E_2 \to A$ be maps. A map $\varphi \colon E_1 \to E_2$ is a map over $A$ if $p_2 \circ \varphi = p_1$. A homotopy $H$ is over $A$ if each $H(\cdot, t)$ is a map over $A$. A map $\varphi$ over $A$ is a **fibre homotopy equivalence** if there is a map $\psi \colon E_2 \to E_1$ over $A$ such that $\psi \varphi \simeq \mathrm{id}$ and $\varphi \psi \simeq \mathrm{id}$ by homotopies over $A$.
:::

A fibre homotopy equivalence restricts to a homotopy equivalence $p_1^{-1}(a) \to p_2^{-1}(a)$ for each $a \in A$, since the homotopies keep each fibre in itself.

::: proposition prop:fibr-homotopic-pullbacks (Pullbacks along homotopic maps) {lean="none: Mathlib has no Hurewicz fibrations"}
Let $p \colon E \to B$ be a Hurewicz fibration, and let $f_0, f_1 \colon A \to B$ be homotopic maps. Then the pullbacks $f_0^* E \to A$ and $f_1^* E \to A$ are fibre homotopy equivalent.
:::

::: proof
The proof follows Hatcher [@hatcher2002, Proposition 4.62]. Let $F \colon A \times I \to B$ be a homotopy from $f_0$ to $f_1$. The pullback $P = F^* E \to A \times I$ is a Hurewicz fibration by @prop:fibr-pullback. Let $\pi \colon P \to A \times I$ be its projection and $q = \mathrm{pr}_1 \circ \pi$. For $s \in I$ let $P_s = \pi^{-1}(A \times s)$. The map $((a, s), e) \mapsto (a, e)$ is a homeomorphism from $P_s$ onto $f_s^* E$ over $A$. So we must show that $P_0$ and $P_1$ are fibre homotopy equivalent over $A$, with the maps $q$.

For a path $\sigma$ in $I$ from $s_0$ to $s_1$ we transport in the direction of $I$ and keep the point of $A$. The homotopy $G(x, t) = (q(x), \sigma(t))$ on $P_{s_0} \times I$ starts at $\pi$ on $P_{s_0}$, and the inclusion lifts it. Let $\tilde{G}$ be a lift that starts at the inclusion, and let $M_\sigma(x) = \tilde{G}(x, 1)$. Then $\pi M_\sigma(x) = (q(x), s_1)$, so $M_\sigma \colon P_{s_0} \to P_{s_1}$ is a map over $A$.

Let $\sigma(t) = t$ and $\bar{\sigma}(t) = 1 - t$. Let $K(x, t) = \tilde{G}(x, 2t)$ for $t \le \frac12$, and let $K(x, t)$ be the lift for $\bar{\sigma}$, started at $M_\sigma(x)$, at the time $2t - 1$ for $t \ge \frac12$. As in part 2 of @prop:fibr-transport, $K$ is a lift of $(x, t) \mapsto (q(x), \tau(t))$ with $\tau = \sigma \cdot \bar{\sigma}$. It ends at $M_{\bar{\sigma}} M_\sigma(x)$. Let $\tau_u(t) = (1 - u) \tau(t)$, so $\tau_0 = \tau$ and $\tau_1$ is constant at $0$, with $\tau_u(0) = \tau_u(1) = 0$. Let $\Gamma(x, t, u) = (q(x), \tau_u(t))$ on $P_0 \times I \times I$. Define $L$ as $x$ at $t = 0$, as $K$ at $u = 0$, and as $x$ at $u = 1$. By @lem:fibr-square-lift, for the Hurewicz fibration $P$, it extends to a lift $\tilde{\Gamma}$. On the edge $t = 1$, $\tilde{\Gamma}(x, 1, u)$ lies over $(q(x), 0)$. So it is a homotopy over $A$ in $P_0$ from $M_{\bar{\sigma}} M_\sigma$ to the identity. In the same way, with the roles of $0$ and $1$ exchanged, $M_\sigma M_{\bar{\sigma}} \simeq \mathrm{id}$ over $A$.
:::

::: corollary cor:fibr-contractible-base (Fibrations over a contractible base) {lean="none: Mathlib has no Hurewicz fibrations"}
Let $p \colon E \to B$ be a Hurewicz fibration with $B$ contractible, let $b_0 \in B$, and let $F = p^{-1}(b_0)$. Then $E$ is fibre homotopy equivalent over $B$ to the product $B \times F \to B$.
:::

::: proof
The identity of $B$ is homotopic to the constant map $c$ with the value $b_0$. The pullback along the identity is $\{ (b, e) : b = p(e) \} \cong E$ over $B$. The pullback along $c$ is $\{ (b, e) : p(e) = b_0 \} = B \times F$. By @prop:fibr-homotopic-pullbacks these are fibre homotopy equivalent.
:::

This is Hatcher [@hatcher2002, Corollary 4.63]. A fibre bundle over a contractible paracompact space is even a product, but that needs more than homotopy lifting, and this volume does not use it.

## The action of the loops

Let $b_0 \in B$, $F = F_{b_0}$, and let $Z$ be a space. For a loop $\gamma$ at $b_0$ the class $[L_\gamma]$ is a homotopy class of maps $F \to F$. It depends only on the class of $\gamma$ in $\pi_1(B, b_0)$, by part 1 of @prop:fibr-transport.

::: definition def:fibr-monodromy-action (The action of the fundamental group on the fibre) {lean="none: Mathlib has no Hurewicz fibrations"}
Let $p \colon E \to B$ be a Hurewicz fibration and $F = p^{-1}(b_0)$. For $[\gamma] \in \pi_1(B, b_0)$, a homotopy class $[g]$ of maps $Z \to F$, and $a \in H_k(F)$, let
$$ [\gamma] \cdot [g] = [L_{\bar{\gamma}} \circ g] , \qquad [\gamma] \cdot a = (L_{\bar{\gamma}})_* \, a . $$
This is the action of $\pi_1(B, b_0)$ on the set $[Z, F]$ of homotopy classes and on $H_k(F)$, the monodromy action.
:::

The rules are well defined, since homotopic maps induce the same map on homology. They are left actions. Indeed $\overline{\gamma \cdot \delta} = \bar{\delta} \cdot \bar{\gamma}$, so part 2 of @prop:fibr-transport gives
$$ ([\gamma][\delta]) \cdot [g] = [L_{\bar{\delta} \cdot \bar{\gamma}} \circ g] = [L_{\bar{\gamma}} L_{\bar{\delta}} \circ g] = [\gamma] \cdot ([\delta] \cdot [g]) , $$
and the class of the constant loop acts as the identity. On $H_k(F)$ each element acts by an automorphism, with the inverse given by $[\bar{\gamma}]$. The bar in the definition makes the action a left action. It also matches the rule of @def:hhgp-change-basepoint, where $\beta_\gamma$ moves a class from the end of $\gamma$ back to its start.

::: example ex:fibr-monodromy-loops (The path fibration)
Let $X$ be a based space and $p \colon P X \to X$ the path fibration of @prop:fibr-path-fibration, with the fibre $\Omega X$. Let $\gamma$ be a loop at $x_0$, and lift $G(\delta, t) = \gamma(t)$ on $\Omega X \times I$ by @eq:fibr-path-lift, starting at the inclusion of $\Omega X$. At $t = 1$ the formula gives the path that runs through $\delta$ on $[0, \frac12]$ and through $\gamma$ on $[\frac12, 1]$, which is $\delta \cdot \gamma$. So one transport along $\gamma$ is $L_\gamma(\delta) = \delta \cdot \gamma$. The path components of $\Omega X$ are the elements of $\pi_1(X, x_0)$, as in @ex:fibr-loops-circle. The action on $[\mathrm{pt}, \Omega X] = \pi_0(\Omega X) = \pi_1(X, x_0)$ is
$$ [\gamma] \cdot [\delta] = [\delta \cdot \bar{\gamma}] = [\delta] [\gamma]^{-1} . $$
So each element $[\gamma] \ne 1$ moves every path component of $\Omega X$. On $H_0(\Omega X)$, the free abelian group on the set $\pi_1(X, x_0)$, it permutes the basis with no fixed element. For $X = S^1$ and the loop $\omega(t) = e^{2 \pi i t}$, the class $[\omega]$ acts on $\pi_0(\Omega S^1) = \mathbb{Z}$ by $n \mapsto n - 1$, with the degree of @ex:fibr-loops-circle.
:::

The action is trivial for a product $B \times F$, and @exr:fibr-product-action asks you to prove this. Section 6.2 treats the action for a Serre fibration.

::: check chk:fibr-transport
1. Let $p \colon \mathbb{R} \to S^1$ be the covering $t \mapsto e^{2 \pi i t}$, and let $\omega$ be the loop $t \mapsto e^{2 \pi i t}$. Compute $L_\omega$ on the fibre $\mathbb{Z}$ over $1$, and the action of $[\omega]$ on it.
2. In @ex:fibr-monodromy-loops, why does $\delta \cdot \gamma$ lie in the fibre over $x_0$?
3. Why do fibre homotopy equivalent maps $E_1 \to A$ and $E_2 \to A$ have homotopy equivalent fibres?
:::
