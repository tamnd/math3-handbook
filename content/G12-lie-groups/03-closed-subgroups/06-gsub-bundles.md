---
title: Bundles and the exact sequence
---

The map $\Psi$ of @eq:gsub-tube says more than that $G/H$ is a manifold. Over a small set of cosets, the group $G$ is a product of this set with $H$.

::: definition def:gsub-principal-bundle (Principal bundle) {lean="none: Mathlib has fiber bundles, but not principal bundles"}
Let $H$ be a Lie group. A **principal bundle** with the group $H$ is a smooth map $p \colon P \to M$ with a smooth right action of $H$ on $P$, such that $M$ is covered by open sets $N$ with diffeomorphisms
$$ \Psi \colon N \times H \to p^{-1}(N) , \qquad p(\Psi(m, h)) = m , \quad \Psi(m, h)h' = \Psi(m, hh') . $$ {#eq:gsub-local-trivial}
:::

So each fiber $p^{-1}(m)$ is one orbit of $H$, and only $e \in H$ has a fixed point on $P$. A map $\Psi$ as in the definition is a [[local-trivialization|local trivialization]].

::: theorem thm:gsub-bundle (The group as a bundle over the quotient) {lean="none: the statement uses principal bundles, which Mathlib does not have"}
Let $H$ be a closed subgroup of a Lie group $G$. Then $\pi \colon G \to G/H$ is a principal bundle with the group $H$, which acts on $G$ by $(g, h) \mapsto gh$.
:::

::: proof
For $g \in G$ let $N_g$ and $\sigma_g$ be as in the proof of @thm:gsub-quotient, and identify $N_g$ with $V$ by the chart $\varphi_g$. The map $(Y, h) \mapsto g\Psi(Y, h) = g(\exp Y)h$ is a diffeomorphism of $V \times H$ onto $\pi^{-1}(N_g)$. Its value lies in the coset $\varphi_g(Y)$, and the right product by $h'$ changes $h$ into $hh'$.
:::

::: example ex:gsub-frames (The frames of the sphere)
Let $\pi \colon SO(3) \to S^2$, $\pi(A) = Ae_3$. The fiber over $p$ is the set of the matrices $(v, w, p)$ with $v, w$ an oriented orthonormal basis of the tangent plane at $p$, and it is a circle. Over a circle of latitude the frames form a torus (@fig:gsub-bundle). But $SO(3)$ is not the product $S^2 \times SO(2)$ (@exr:gsub-frames).
:::

::: figure fig:gsub-bundle {fig=g12-gsub-bundle width=1.0}
The bundle $SO(3) \to S^2$ over a circle of latitude. (a) At each point $p$ of the circle, one frame $(v, w)$ of the tangent plane, with $v$ along the circle. (b) All frames over the circle form a torus. Its coordinates are the position of $p$ and the angle by which the frame is turned. The horizontal curve is the choice in (a), and the vertical circle is one fiber.
:::

## Lifting

Let $I = [0, 1]$, and let $\Pi_n = (I^n \times \{0\}) \cup (\partial I^n \times I)$, the bottom and the sides of the cube $I^{n+1}$. For $n = 0$ this is the point $0$ of $I$.

::: lemma lem:gsub-homotopy-lifting (Lifting of homotopies) {lean="none: Mathlib has the lifting of homotopies only for covering maps"}
Let $p \colon P \to M$ be a principal bundle. Let $F \colon I^n \times I \to M$ be continuous, and let $f \colon \Pi_n \to P$ be continuous with $p \circ f = F$ on $\Pi_n$. Then there is a continuous $\tilde F \colon I^n \times I \to P$ with $p \circ \tilde F = F$ and $\tilde F = f$ on $\Pi_n$.
:::

::: proof
First let $P = N \times H$. Then $f = (F, f_2)$ with $f_2 \colon \Pi_n \to H$. The projection of the cube from a point above the center of its top is a retraction $r \colon I^n \times I \to \Pi_n$. The map $\tilde F = (F, f_2 \circ r)$ is a lift.

In general, by @thm:cpt-lebesgue-number there is an $m$ such that $F$ takes each cube of side $1/m$ of the grid in $I^n \times I$ into an open set $N$ with a local trivialization. We construct $\tilde F$ on the layers $I^n \times [i/m, (i+1)/m]$ one after the other, starting at the bottom. Within a layer we treat the faces $D$ of the grid of $I^n$ in the order of their dimension, from the points up. If $D$ lies in $\partial I^n$, then $f$ gives $\tilde F$ on $D \times [i/m, (i+1)/m]$. If not, $\tilde F$ is known on the bottom of this box and on its sides, which lie over faces of smaller dimension. The first case extends it to the box. The parts agree where they meet, so they form a continuous map.
:::

For $n = 0$ the lemma lifts paths. The lift is not unique if $\dim H > 0$.

## The exact sequence

Fix the base points $e \in G$ and $e \in H$, and $o = eH \in G/H$. Let $i \colon H \to G$ be the inclusion. For a Lie group $G$ let $\pi_0(G)$ be the set of its components. It is the group $G/G_0$. The set $\pi_0(G/H)$ has no product in general, only the base point, the component of $o$. The sequence below is *exact* at a place if the image of the map that comes in is the kernel of the next map. The kernel is the set of the elements that go to the neutral element or the base point. Between groups this is the usual meaning of an [[exact-sequence|exact sequence]].

Let $\gamma$ be a loop in $G/H$ at $o$. By @lem:gsub-homotopy-lifting with $n = 0$ there is a path $g$ in $G$ with $g(0) = e$ and $\pi \circ g = \gamma$. Then $g(1) \in H$, and we define
$$ \partial \colon \pi_1(G/H, o) \to \pi_0(H) , \qquad \partial[\gamma] = \text{the component of } g(1)^{-1} . $$ {#eq:gsub-boundary}

::: theorem thm:gsub-exact-sequence (The exact sequence of a quotient) {lean="none: Mathlib has homotopy groups, but not the long exact sequence of a fibration"}
Let $H$ be a closed subgroup of a Lie group $G$. We do not ask that $G$ or $H$ is connected. The sequence
$$ \pi_1(H) \xrightarrow{i_*} \pi_1(G) \xrightarrow{\pi_*} \pi_1(G/H) \xrightarrow{\partial} \pi_0(H) \xrightarrow{i_*} \pi_0(G) \xrightarrow{\pi_*} \pi_0(G/H) $$ {#eq:gsub-sequence}
is exact, and the last map is onto. The first four maps are homomorphisms of groups. If each continuous map $S^2 \to G/H$ is homotopic to a constant map, then $i_* \colon \pi_1(H) \to \pi_1(G)$ is injective.
:::

::: proof
*The map $\partial$.* Let $F$ be a homotopy of loops at $o$ from $\gamma$ to $\gamma'$, and let $g, g'$ be lifts from $e$. Write $F(s, t)$ with $t$ along the loops. We lift $F$ by the lemma with $n = 1$, where the roles are: bottom $t = 0$ with the constant lift $e$, and sides $s = 0$ and $s = 1$ with $g$ and $g'$. On the top $t = 1$ the lift is a path in $H$ from $g(1)$ to $g'(1)$. So $\partial$ is well defined. Let $g_1, g_2$ be lifts of $\gamma_1, \gamma_2$, and $h_1 = g_1(1)$. The path $t \mapsto g_2(t)h_1$ lifts $\gamma_2$ and starts at $h_1$. So first $g_1$ and then this path lifts $\gamma_1 \cdot \gamma_2$. The end is $g_2(1)g_1(1)$, with the inverse $g_1(1)^{-1}g_2(1)^{-1}$. Hence $\partial$ is a homomorphism.

*At $\pi_1(G)$.* A loop in $H$ goes to a constant loop. Let $g$ be a loop in $G$ at $e$ such that $\pi \circ g$ is homotopic to the constant loop by a homotopy of loops $F(t, s)$. Lift $F$ with $g$ on the bottom $s = 0$ and $e$ on the sides. On the top $s = 1$ the lift is a loop in $H$. So $[g] \in i_*\pi_1(H)$.

*At $\pi_1(G/H)$.* If $g$ is a loop in $G$, then it lifts $\pi \circ g$, and $\partial[\pi \circ g]$ is the component of $e$. Conversely, let $g$ be a lift of $\gamma$ with $g(1) \in H_0$. Let $c$ be a path in $H_0$ from $g(1)$ to $e$. Then $g \cdot c$ is a loop in $G$, and $\pi \circ (g \cdot c)$ is $\gamma$ followed by a constant path. So $[\gamma] = \pi_*[g \cdot c]$.

*At $\pi_0(H)$.* In $G$, the lift $g$ of $\gamma$ joins $e$ to $g(1)$, so $g(1)^{-1} \in G_0$. Conversely, let $h \in H \cap G_0$, and let $g$ be a path in $G$ from $e$ to $h^{-1}$. Then $\pi \circ g$ is a loop at $o$, and $\partial$ takes its class to the component of $h$.

*At $\pi_0(G)$.* If $g \in G$ is in a component that contains an $h \in H$, then $gH$ is in the component of $hH = o$. Conversely, let $\gamma$ be a path in $G/H$ from $gH$ to $o$. A lift that starts at $g$ ends in $H$. So the component of $g$ contains an element of $H$. The last map is onto because $\pi$ is onto.

*Injectivity.* Let $c$ be a loop in $H$ that is homotopic to the constant loop in $G$. The homotopy is a map $F \colon I^2 \to G$ with $c$ on the bottom and $e$ on the other three sides. So $\pi \circ F$ is constant on $\partial I^2$, and it is $\hat f \circ q$ for the quotient map $q \colon I^2 \to I^2/\partial I^2 = S^2$ and a continuous $\hat f \colon S^2 \to G/H$. If $\hat f$ is homotopic to a constant map, it extends to a continuous map $\hat F$ of the ball $D^3$: on the sphere of radius $r$ we use the homotopy at the time $1 - r$. Let $b = q(\partial I^2)$. The map
$$ I^2 \times I \to G/H , \qquad (x, s) \mapsto \hat F((1 - s)q(x) + sb) $$
is $\pi \circ F$ for $s = 0$. It is $o$ for $s = 1$ and for $x \in \partial I^2$. Lift it by the lemma with $n = 2$, where the lift is $F(x)$ for $s = 0$ and, on the sides, $F(x)$ for all $s$. For $s = 1$ the lift is a map $I^2 \to H$ with the same values as $F$ on $\partial I^2$. So $c$ is homotopic to the constant loop in $H$.
:::

::: example ex:gsub-sequence-so3 (Why $S^2$ matters)
For $SO(3) \to S^2$ with $H = SO(2)$ the sequence begins with $\mathbb{Z} \to \pi_1(SO(3)) \to 1$. So the full turn about $e_3$ generates $\pi_1(SO(3))$, a group with two elements, and $i_*$ is not injective. The identity of $S^2$ is not homotopic to a constant map (@cor:pou-sphere-identity, which also uses a smooth map near a continuous one).
:::

::: check chk:gsub-bundles
1. Let $H = \{\pm I\}$ in $G = SU(2)$. Write the exact sequence and find $\pi_1(SO(3))$ from it.
2. Let $G/H$ be simply connected and $G$ connected. Show that $H$ is connected.
3. A principal bundle $\pi \colon G \to G/H$ has a smooth section $s$, a map with $\pi \circ s = \mathrm{id}$. Show that $G$ is diffeomorphic to $G/H \times H$.
:::
