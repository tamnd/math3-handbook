---
title: Maps to the circle
---

This section proves that $H^1(X; \mathbb{Z})$ is the group of homotopy classes of maps from a CW complex $X$ to $S^1$.

## The first cohomology group

::: proposition prop:coh-h1-hom (The first cohomology group) {lean="none: the statement uses singular cohomology, which Mathlib does not have"}
Let $X$ be a path-connected space with a base point $x_0$, and let $G$ be an abelian group. Then
$$ H^1(X; G) \cong \operatorname{Hom}(H_1(X), G) \cong \operatorname{Hom}(\pi_1(X, x_0), G) . $$ {#eq:coh-h1}
The class of a cocycle $\varphi$ goes to the homomorphism that sends the class of a loop $\gamma$ at $x_0$ to $\varphi(\gamma)$, where $\gamma$ is a singular $1$-simplex.
:::

::: proof
The group $H_0(X) \cong \mathbb{Z}$ is free (@thm:shom-h0), so $\operatorname{Ext}(H_0(X), G) = 0$, and @thm:coh-uct gives the first isomorphism, by the evaluation $\operatorname{ev}$. By @thm:shom-hurewicz, the map that sends a loop to its class as a $1$-cycle is a homomorphism $\pi_1(X, x_0) \to H_1(X)$, onto, with the commutator subgroup as its kernel. A homomorphism from $\pi_1(X, x_0)$ to the abelian group $G$ kills each commutator $a b a^{-1} b^{-1}$, so it factors in one way through $H_1(X)$. This gives the second isomorphism.
:::

So $H^1(X)$ has no torsion, since a homomorphism into $\mathbb{Z}$ kills each element of finite order.

## Maps to the circle

The circle $S^1$ is a group, the complex numbers of modulus $1$. So the maps $X \to S^1$ form a group under the pointwise product, and the homotopy classes form a group $[X, S^1]$. For a loop $\lambda \colon [0, 1] \to S^1$ write $\deg \lambda$ for its degree (@def:fgrp-loop-degree). By @thm:fgrp-circle and @thm:shom-hurewicz, the degree gives an isomorphism $H_1(S^1) \cong \mathbb{Z}$. By @prop:coh-h1-hom there is one class $u \in H^1(S^1)$ with $\operatorname{ev}(u)([\lambda]) = \deg \lambda$ for each loop $\lambda$. A map $f \colon X \to S^1$ gives the class $f^* u \in H^1(X)$, and $\operatorname{ev}(f^* u)$ sends the class of a loop $\gamma$ in $X$ to $\deg (f \circ \gamma)$.

Let $\exp \colon \mathbb{R} \to S^1$ be the covering map $t \mapsto e^{2 \pi i t}$. If $\lambda = \exp \circ \tilde{\lambda}$ and $\mu = \exp \circ \tilde{\mu}$ for paths in $\mathbb{R}$, then the pointwise quotient $\lambda \mu^{-1}$ is $\exp \circ (\tilde{\lambda} - \tilde{\mu})$. So by @def:fgrp-loop-degree
$$ \deg (\lambda \mu^{-1}) = \deg \lambda - \deg \mu . $$ {#eq:coh-degree-product}
Also $f^* u$ depends only on the homotopy class of $f$, by part 1 of @thm:coh-cohomology-axioms.

::: theorem thm:coh-circle-maps (Maps to the circle) {lean="none: the statement uses singular cohomology, which Mathlib does not have"}
Let $X$ be a connected CW complex. The map
$$ \Theta \colon [X, S^1] \to H^1(X; \mathbb{Z}) , \qquad \Theta[f] = f^* u , $$ {#eq:coh-circle-maps}
is an isomorphism of groups.
:::

::: proof
By @eq:coh-degree-product, $\operatorname{ev}$ takes $\Theta[f g^{-1}]$ and $\Theta[f] - \Theta[g]$ to the same homomorphism. By @prop:coh-h1-hom they are equal, and $\Theta$ is a homomorphism.

*Injective.* Let $\Theta[f] = 0$. We build a map $\tilde{f} \colon X \to \mathbb{R}$ with $\exp \circ \tilde{f} = f$, skeleton by skeleton. The $1$-skeleton $X^1$ is a connected graph (@lem:cw-connected), so it is path-connected and locally path-connected. For each loop $\gamma$ in $X^1$ at a $0$-cell $x_0$, $\deg (f \circ \gamma) = 0$. So $f \circ \gamma$ lifts to a closed loop in $\mathbb{R}$, and it is nullhomotopic. By the lifting criterion (@thm:covr-lifting-criterion), $f$ has a lift $\tilde{f}$ on $X^1$. Let $n \ge 2$, and let $\tilde{f}$ be defined on $X^{n-1}$. Let $\Phi_\alpha \colon D^n \to X$ be the characteristic map of an $n$-cell, with the attaching map $\phi_\alpha$. The disc is simply connected, so $f \circ \Phi_\alpha$ has a lift $L$ that agrees with $\tilde{f} \circ \phi_\alpha$ at one point of $S^{n-1}$ (@cor:covr-simply-connected-lift). On the connected sphere $S^{n-1}$ both maps lift $f \circ \phi_\alpha$, so they agree, by the uniqueness of lifts. So $L$ extends $\tilde{f}$ over the cell. The result is continuous by @lem:cw-topology. The maps $F_s = \exp \circ ((1 - s) \tilde{f})$ for $0 \le s \le 1$ form a homotopy from $f$ to the constant map $1$. So $[f] = 0$.

*Onto.* Let $\alpha \in H^1(X)$, and let $\psi \colon H_1(X) \to \mathbb{Z}$ be the homomorphism $\operatorname{ev}(\alpha)$. We build $f$ by induction on the skeleta of $X$.

1. *The $1$-skeleton.* The $1$-skeleton $X^1$ is a connected graph. Choose a maximal tree $T$ in it (@lem:svk-maximal-tree). For each edge $e$ outside $T$, let $\gamma_e$ be the loop that runs in $T$ from $x_0$ to the start of $e$, along $e$, and back in $T$ to $x_0$. These loops are a basis of the free group $\pi_1(X^1, x_0)$ (@thm:svk-graph-free), so their classes are a basis of $H_1(X^1)$. Let $f = 1$ on $T$, and on the edge $e$ let $f$ be $t \mapsto e^{2 \pi i \psi(\gamma_e) t}$ in the parameter $t \in [0, 1]$ of the edge. Then $\deg (f \circ \gamma_e) = \psi(\gamma_e)$ for each $e$, where $\gamma_e$ also stands for its class in $H_1(X)$. So $(f|_{X^1})^* u$ is the homomorphism $\psi \circ i_*$ on $H_1(X^1)$, with $i \colon X^1 \to X$ the inclusion.
2. *The $2$-cells.* Let $\phi \colon S^1 \to X^1$ attach a $2$-cell. It extends over the disc in $X$, so $i_* \phi_* = 0$ on $H_1$ (@cor:shom-contractible). Thus $\deg (f \circ \phi) = \psi(i_* \phi_* [S^1]) = 0$, and $f \circ \phi \colon S^1 \to S^1$ is nullhomotopic (@prop:fgrp-circle-classes). By @prop:htpy-nullhomotopic-extends, $f$ extends over the cell. This gives $f$ on $X^2$.
3. *The higher cells.* Let $\phi \colon S^{k-1} \to X^{k-1}$ attach a $k$-cell with $k \ge 3$. The sphere $S^{k-1}$ is simply connected, so $f \circ \phi$ lifts to $\mathbb{R}$ (@cor:covr-simply-connected-lift), and it is nullhomotopic as in the injective part. So $f$ extends over the cell.

A map on $X$ is continuous when it is continuous on each closed cell (@lem:cw-topology), so the steps give a map $f \colon X \to S^1$. Each $1$-cycle of $X$ is homologous to a cycle in $X^1$, since $H_1(X^1) \to H_1(X)$ is onto (@thm:cw-two-skeleton and @thm:shom-hurewicz). On $X^1$ the class $f^* u$ agrees with $\psi$, so $\operatorname{ev}(f^* u) = \psi$ and $\Theta[f] = \alpha$.
:::

For a connected CW complex $X$ with a finite fundamental group, such as $\mathbb{R}P^n$ with $n \ge 2$ or a lens space, $H^1(X) = 0$, so every map to the circle is nullhomotopic. For $\mathbb{R}P^2$ this is @prop:covr-rp2-circle. For a connected graph $X$ with $V$ vertices and $E$ edges, $[X, S^1] \cong \mathbb{Z}^{E - V + 1}$, one winding number for each edge outside a maximal tree (@exr:coh-circle-graphs).

## The torus

The torus $T = \mathbb{R}^2 / \mathbb{Z}^2$ has $H^1(T) \cong \mathbb{Z}^2$, with the basis dual to the loops $a$ and $b$ along the two axes (@prop:coh-free-case). For integers $p$ and $q$ the map
$$ f_{p, q}(x, y) = e^{2 \pi i (p x + q y)} $$ {#eq:coh-torus-map}
is well defined on $T$, since $p x + q y$ changes by an integer when $(x, y)$ changes by an element of $\mathbb{Z}^2$. Its winding along $a$ is $p$ and along $b$ is $q$. So $\Theta[f_{p, q}] = (p, q)$, and by @thm:coh-circle-maps each map $T \to S^1$ is homotopic to one $f_{p, q}$.

The value of $f^* u$ on a loop counts its signed crossings with a level set of $f$, such as $f = -1$ in @fig:coh-circle-map. In the same way the cocycle $\varphi$ of @fig:coh-klein corresponds to a map from the Klein bottle to the circle that winds once along $a$ (@thm:coh-circle-maps).

::: figure fig:coh-circle-map {fig=g5-coh-circle-map width=0.85}
The map $f_{2, 1}$ from the torus to the circle, drawn on the square with its opposite sides glued. The level set $f_{2, 1} = -1$ is the set of the lines $2 x + y \in \frac{1}{2} + \mathbb{Z}$. On the torus it is one closed curve. It crosses the side $a$ twice and the side $b$ once, so the cocycle of the map has the values $2$ on $a$ and $1$ on $b$.
:::

::: check chk:coh-circle-maps
1. Why is every map from $S^2$ to $S^1$ nullhomotopic?
2. Find the class $\Theta[f]$ for the map $f(x, y) = e^{2 \pi i (3 x - y)}$ on the torus.
3. How many homotopy classes of maps are there from $S^1 \vee S^1$ to $S^1$, and how are they described?
:::
