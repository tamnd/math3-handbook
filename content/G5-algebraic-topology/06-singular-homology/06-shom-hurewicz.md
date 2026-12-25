---
title: The fundamental group and H₁
---

A loop is a map $I \to X$ with equal ends, and a singular $1$-simplex is a map $\Delta^1 \to X$. So each loop is a $1$-cycle. This section shows that the class of the cycle depends only on the path class of the loop, and that the resulting map from $\pi_1$ to $H_1$ is the abelianization. So $H_1$ of each path connected space follows from its fundamental group.

## Paths as chains

We identify $\Delta^1$ with $I$ as in @sec:shom-singular, so that each path $f$ is a singular $1$-simplex with $\partial f = f(1) - f(0)$. We write $c_x$ for the constant path at $x$, $f \cdot g$ for the product of paths and $\bar{f}$ for the reverse path, as in Chapter 2. We write $a \sim b$ when two $1$-chains differ by a boundary.

::: lemma lem:shom-paths (Paths up to boundaries) {lean="none: this library has not stated it yet"}
Let $f$ and $g$ be paths in $X$.

1. Each constant path $c_x$ is a boundary.
2. If $f \simeq_p g$, then $f \sim g$.
3. If $f(1) = g(0)$, then $f \cdot g \sim f + g$.
4. $\bar{f} \sim -f$.
:::

::: proof
For part 1, the constant singular $2$-simplex $\kappa$ with the value $x$ has $\partial \kappa = c_x - c_x + c_x = c_x$.

For part 2, let $F \colon I \times I \to X$ be a path homotopy from $f$ to $g$. So $F(s, 0) = f(s)$, $F(s, 1) = g(s)$, $F(0, t) = x$ and $F(1, t) = y$. Cut the square by its diagonal into the triangles $[(0, 0), (1, 0), (1, 1)]$ and $[(0, 0), (0, 1), (1, 1)]$, and compose these affine maps with $F$. This gives singular $2$-simplices $\tau_1$ and $\tau_2$. Let $d$ be $F$ on the diagonal. Then
$$ \partial \tau_1 = c_y - d + f , \qquad \partial \tau_2 = g - d + c_x . $$
So $f - g = \partial (\tau_1 - \tau_2) + c_x - c_y$, which is a boundary by part 1.

For part 3, define $\tau \colon \Delta^2 \to X$ by $\tau(t_0, t_1, t_2) = (f \cdot g)(\tfrac12 t_1 + t_2)$. The edge $\tau \circ \delta_2$ is $s \mapsto (f \cdot g)(\tfrac12 s) = f(s)$. The edge $\tau \circ \delta_0$ is $s \mapsto (f \cdot g)(\tfrac12 + \tfrac12 s) = g(s)$. The edge $\tau \circ \delta_1$ is $f \cdot g$ (@fig:shom-hurewicz). So $\partial \tau = g - f \cdot g + f$.

For part 4, part 3 gives $f \cdot \bar{f} \sim f + \bar{f}$. By @prop:fgrp-path-laws, $f \cdot \bar{f} \simeq_p c_x$, and $c_x \sim 0$ by parts 1 and 2. So $f + \bar{f} \sim 0$.
:::

::: figure fig:shom-hurewicz {fig=g5-shom-hurewicz width=0.8}
The singular $2$-simplex $\tau$ of @lem:shom-paths, part 3. On the left the triangle $\Delta^2$, with the lines on which $\tau$ is constant. Each such line is parallel to the segment from $e_1$ to the midpoint of the opposite edge. On the right its image: the edges are $f$, $g$ and $f \cdot g$, so $\partial \tau = g - f \cdot g + f$.
:::

The map $\tau$ of part 3 is the composite of $f \cdot g$ with a projection of the triangle onto its edge $[e_0, e_2]$, which sends $e_1$ to the midpoint. So $\tau$ fills the triangle $f$, $g$, $f \cdot g$ with no new information. Its use is that it exists.

## The Hurewicz theorem

::: definition def:shom-hurewicz (Hurewicz homomorphism) {lean="none: Mathlib has no Hurewicz homomorphism"}
Let $x_0 \in X$. The **Hurewicz homomorphism** is the map $h \colon \pi_1(X, x_0) \to H_1(X)$, $h[f] = [f]$, that sends the path class of a loop to the homology class of the loop as a $1$-cycle.
:::

The map is well defined by @lem:shom-paths, part 2, and it is a homomorphism by part 3: $h([f][g]) = [f \cdot g] = [f] + [g]$. The group $H_1(X)$ is abelian. So by @prop:hom-abelianization, $h$ factors through the abelianization $\pi_1(X, x_0)^{\mathrm{ab}} = \pi_1(X, x_0) / [\pi_1, \pi_1]$.

::: theorem thm:shom-hurewicz (Hurewicz) {lean="none: Mathlib has no theorem of Hurewicz"}
Let $X$ be path connected and $x_0 \in X$. Then $h \colon \pi_1(X, x_0) \to H_1(X)$ is onto, and its kernel is the commutator subgroup. So $h$ induces an isomorphism
$$ \pi_1(X, x_0)^{\mathrm{ab}} \cong H_1(X) . $$
:::

::: proof
For each point $x$ choose a path $\gamma_x$ from $x_0$ to $x$, with $\gamma_{x_0} = c_{x_0}$. Extend $x \mapsto \gamma_x$ by linearity to a homomorphism $\Gamma \colon C_0(X) \to C_1(X)$. For a path $\sigma$ from $x$ to $y$, put
$$ \langle \sigma \rangle = \gamma_x \cdot \sigma \cdot \bar{\gamma}_y , $$
a loop at $x_0$. By @lem:shom-paths, parts 3 and 4, $h[\langle \sigma \rangle] = [\sigma + \gamma_x - \gamma_y] = [\sigma - \Gamma(\partial \sigma)]$.

The map $h$ is onto. Let $z = \sum_k m_k \sigma_k$ be a $1$-cycle. Then
$$ h \Big( \prod_k [\langle \sigma_k \rangle]^{m_k} \Big) = \Big[ \sum_k m_k \sigma_k - \Gamma \Big( \partial \sum_k m_k \sigma_k \Big) \Big] = [z - \Gamma(\partial z)] = [z] , $$
since $\partial z = 0$.

The kernel lies in the commutator subgroup. Let $A = \pi_1(X, x_0)^{\mathrm{ab}}$, written additively, and let $q \colon \pi_1(X, x_0) \to A$ be the quotient map. Define a homomorphism $\Phi \colon C_1(X) \to A$ on the basis by $\Phi(\sigma) = q[\langle \sigma \rangle]$. Let $\tau$ be a singular $2$-simplex with the vertices $x = \tau(e_0)$, $y = \tau(e_1)$ and $z = \tau(e_2)$, and the edges $\sigma_0 = \tau \circ \delta_0$, $\sigma_1 = \tau \circ \delta_1$, $\sigma_2 = \tau \circ \delta_2$. Then
$$ \langle \sigma_2 \rangle \cdot \langle \sigma_0 \rangle \cdot \overline{\langle \sigma_1 \rangle} \simeq_p \gamma_x \cdot (\sigma_2 \cdot \sigma_0 \cdot \bar{\sigma}_1) \cdot \bar{\gamma}_x $$
by @prop:fgrp-path-laws, since the paths $\bar{\gamma}_y \cdot \gamma_y$ and $\bar{\gamma}_z \cdot \gamma_z$ cancel. The loop $\sigma_2 \cdot \sigma_0 \cdot \bar{\sigma}_1$ is $\tau$ applied to a loop in $\Delta^2$ round its boundary. This loop is path homotopic to the constant loop by @prop:htpy-convex, since $\Delta^2$ is convex. So $\Phi(\sigma_2) + \Phi(\sigma_0) - \Phi(\sigma_1) = 0$, that is, $\Phi(\partial \tau) = 0$. So $\Phi$ vanishes on $B_1(X)$.

Now let $f$ be a loop at $x_0$ with $h[f] = 0$. Then the cycle $f$ is a boundary, so $\Phi(f) = 0$. But $\langle f \rangle = c_{x_0} \cdot f \cdot c_{x_0} \simeq_p f$, so $\Phi(f) = q[f]$. Thus $q[f] = 0$, and $[f]$ lies in the commutator subgroup.

The commutator subgroup lies in the kernel, since $H_1(X)$ is abelian. So the kernel is the commutator subgroup, and $h$ induces an isomorphism $A \cong H_1(X)$ by @prop:hom-abelianization. Its inverse is the map that $\Phi$ induces on $H_1(X)$.
:::

If $X$ is not path connected, @lem:shom-components gives $H_1(X)$ as the direct sum of $H_1$ of the path components, and the theorem applies to each.

## The running spaces

The Hurewicz theorem gives $H_1$ of each space whose group we know. With @thm:shom-h0 it gives the first two homology groups.

::: corollary cor:shom-h1-examples (First homology of the running spaces) {lean="none: the proof needs the theorem of Hurewicz, which Mathlib does not have"}
The following spaces have the first homology groups shown.

1. The circle: $H_1(S^1) \cong \mathbb{Z}$, and the sphere $S^n$ for $n \ge 2$: $H_1(S^n) = 0$.
2. The wedge of $k$ circles: $\mathbb{Z}^k$.
3. The torus $T^2$: $\mathbb{Z}^2$, and the surface $M_g$: $\mathbb{Z}^{2g}$.
4. The projective plane $\mathbb{R}P^2$: $\mathbb{Z}/2$, and the surface $N_h$: $\mathbb{Z}^{h-1} \oplus \mathbb{Z}/2$, so the Klein bottle $K = N_2$ has $\mathbb{Z} \oplus \mathbb{Z}/2$.
5. The projective space $\mathbb{R}P^n$ for $n \ge 2$: $\mathbb{Z}/2$, and the lens space $L(m, r)$: $\mathbb{Z}/m$.
:::

::: proof
Each space is path connected. Part 1 follows from @thm:fgrp-circle and @prop:fgrp-sphere. For part 2, @prop:svk-wedge gives the free group on $k$ letters, whose abelianization is $\mathbb{Z}^k$. Parts 3 and 4 are @cor:svk-abelianization-distinguishes, which computes the abelianizations of the groups of @prop:svk-surfaces. The Klein bottle is $N_2$ by @prop:cw-klein-rp2. For part 5 the groups $\mathbb{Z}/2$ and $\mathbb{Z}/m$ of @cor:covr-rpn and @prop:covr-lens are abelian.
:::

These groups agree with the simplicial groups $H^\Delta_1$ of @prop:shom-torus, @prop:shom-rp2 and @prop:shom-klein. This is a first instance of the comparison of @sec:shom-comparison. The Hurewicz theorem says nothing about $H_2$. For the torus, @prop:shom-torus found a $2$-cycle of the Delta complex, and @sec:shom-comparison states that it gives $H_2(T^2) \cong \mathbb{Z}$.

For the circle, the isomorphism sends the loop $\omega_1$ that goes once round to a generator of $H_1(S^1)$. A map $f \colon S^1 \to S^1$ acts on $H_1(S^1) \cong \mathbb{Z}$ as the multiplication by an integer, the degree of $f$. By the naturality of $h$, which follows from its definition, this integer is the $n$ with $f_*[\omega_1] = [\omega_n]$ in $\pi_1(S^1)$, for a map $f$ that fixes the basepoint. Chapter 7 defines the degree of a map $S^n \to S^n$ in the same way, from $H_n(S^n) \cong \mathbb{Z}$.

The theorem also shows what homology loses. The figure eight has a free group of rank $2$, which is not abelian, and $H_1$ keeps only $\mathbb{Z}^2$. A space with a perfect fundamental group, one equal to its commutator subgroup, has $H_1 = 0$. Poincaré built a closed $3$-manifold with this property in 1904. Its group has $120$ elements, and its homology is that of $S^3$.

::: check chk:shom-hurewicz
1. Use @lem:shom-paths to show that $(f \cdot g) \cdot k \sim f + g + k$ for paths $f$, $g$, $k$ with matching ends.
2. Let $a$ and $b$ be the two loops of the figure eight. Find $h(a b a^{-1} b^{-1})$ and $h(a^2 b^{-1})$.
3. Which space of @cor:shom-h1-examples has $H_1 \cong \mathbb{Z}/7$?
:::
