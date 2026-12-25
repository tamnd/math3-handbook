---
title: The Whitney embedding theorem
---

Chapter 1 defined a manifold by its charts, with no surrounding space, and asked whether every manifold is a subset of some $\mathbb{R}^N$ after all. G1 answered the question for topological manifolds and continuous maps (@thm:ury-manifold-embedding). This section gives the smooth answer for compact manifolds, with a bound on $N$: every compact $n$-manifold is diffeomorphic to a submanifold of $\mathbb{R}^{2n+1}$.

## An embedding in some Euclidean space

Recall from Chapter 3 that a smooth embedding is an injective immersion that is a homeomorphism onto its image (@def:sie-smooth-embedding), and that its image is an embedded submanifold.

::: proposition prop:pou-compact-embedding (Compact manifolds embed)
Let $M$ be a compact smooth $n$-manifold. Then there is a smooth embedding $F \colon M \to \mathbb{R}^N$ for some $N$.
:::

::: proof
Each point $p$ has a chart $(U, \varphi)$ and an open neighbourhood $V$ with $\bar{V} \subseteq U$, for instance the preimage of a small ball. By compactness finitely many such pairs $(U_i, \varphi_i)$, $V_i$, $i = 1, \dots, k$, cover $M$ with the $V_i$. By @prop:pou-cutoff there are bump functions $\rho_i$ for $\bar{V}_i$ supported in $U_i$. Let
$$ F = \big( \rho_1 \varphi_1, \ \dots, \ \rho_k \varphi_k, \ \rho_1, \ \dots, \ \rho_k \big) \colon M \to \mathbb{R}^{kn + k} , $$ {#eq:pou-compact-embedding}
where $\rho_i \varphi_i$ is set to $0$ outside $U_i$. Each component is smooth, by the gluing rule for supports.

$F$ is injective. Let $F(p) = F(q)$, and take $i$ with $p \in V_i$. Then $\rho_i(q) = \rho_i(p) = 1$, so $q \in U_i$, and $\varphi_i(q) = \rho_i \varphi_i(q) = \rho_i \varphi_i(p) = \varphi_i(p)$. Since $\varphi_i$ is injective, $q = p$.

$F$ is an immersion. Let $p \in V_i$. Near $p$ the function $\rho_i$ is $1$, so the components $\rho_i \varphi_i$ of $F$ agree with $\varphi_i$ near $p$. The differential $d(\varphi_i)_p$ is an isomorphism, so $dF_p$ is injective.

Finally, $M$ is compact and $\mathbb{R}^N$ is Hausdorff, so the continuous injection $F$ is a homeomorphism onto its image by @thm:tcpt-homeomorphism. So $F$ is a smooth embedding.
:::

::: lean prop:pou-compact-embedding
:::

This is the proof of @thm:ury-manifold-embedding in G1, with smooth bump functions. The bound $N = k(n + 1)$ depends on the number of charts. For $S^2$ with its two stereographic charts it gives $N = 6$, while $S^2$ sits in $\mathbb{R}^3$.

## Projections that keep an embedding

Let $M \subseteq \mathbb{R}^N$ be an embedded compact $n$-manifold. For a unit vector $\mathbf{a} \in S^{N-1}$, let $\pi_{\mathbf{a}}(\mathbf{x}) = \mathbf{x} - (\mathbf{x} \cdot \mathbf{a}) \mathbf{a}$ be the orthogonal projection onto the hyperplane $\mathbf{a}^\perp \cong \mathbb{R}^{N-1}$. When is $\pi_{\mathbf{a}}$ restricted to $M$ still an embedding?

1. It is injective when $\pi_{\mathbf{a}}(\mathbf{x}) \ne \pi_{\mathbf{a}}(\mathbf{y})$ for $\mathbf{x} \ne \mathbf{y}$ in $M$, that is, when $\mathbf{a}$ is not parallel to any secant $\mathbf{x} - \mathbf{y}$.
2. It is an immersion when its differential at each $\mathbf{x}$, the projection $\pi_{\mathbf{a}}$ on the tangent space $T_{\mathbf{x}}M \subseteq \mathbb{R}^N$, is injective. The kernel of $\pi_{\mathbf{a}}$ is the line of $\mathbf{a}$, so this holds when $\mathbf{a} \notin T_{\mathbf{x}}M$ for all $\mathbf{x}$.

Each condition excludes a set of directions, and a count of dimensions shows that the excluded sets are small when $N$ is large. The secant directions are the values of the map
$$ \sigma \colon (M \times M \setminus \Delta) \times \mathbb{R} \to \mathbb{R}^N , \qquad \sigma(\mathbf{x}, \mathbf{y}, t) = t (\mathbf{x} - \mathbf{y}) , $$
where $\Delta$ is the diagonal. Its domain is a manifold of dimension $2n + 1$, an open subset of the product (@prop:smf-product, @prop:smf-open-subset). The tangent directions are the values of the map
$$ \tau \colon TM \to \mathbb{R}^N , \qquad \tau(\mathbf{x}, v) = d\iota_{\mathbf{x}}(v) , $$
where $\iota$ is the inclusion. Its domain is the tangent bundle, of dimension $2n$ (@thm:tgt-tangent-bundle), and it is smooth in the natural charts. A vector $\mathbf{a}$ is parallel to a secant exactly when $\mathbf{a}$ is a value of $\sigma$, and $\mathbf{a}$ lies in a tangent space exactly when $\mathbf{a}$ is a value of $\tau$.

::: theorem thm:pou-whitney (Whitney embedding theorem, compact form) {lean="none: Mathlib has an embedding of each compact manifold in some Euclidean space, but not in dimension 2n plus 1"}
Let $M$ be a compact smooth $n$-manifold. Then there is a smooth embedding of $M$ in $\mathbb{R}^{2n+1}$ and an immersion of $M$ in $\mathbb{R}^{2n}$.
:::

::: proof
By @prop:pou-compact-embedding we may take $M \subseteq \mathbb{R}^N$ embedded. Suppose that $N > 2n + 1$. Then $2n + 1 < N$, so the images of $\sigma$ and $\tau$ have measure zero in $\mathbb{R}^N$, by @prop:pou-mini-sard. Their union has measure zero too, so it is not all of $\mathbb{R}^N \setminus \{ \mathbf{0} \}$. Pick a vector outside both images and not $\mathbf{0}$, and let $\mathbf{a}$ be its multiple of length $1$. Since both images are closed under scaling, $\mathbf{a}$ is not a value of $\sigma$ or $\tau$. So $\pi_{\mathbf{a}}$ restricted to $M$ is an injective immersion into $\mathbf{a}^\perp \cong \mathbb{R}^{N-1}$. By @thm:tcpt-homeomorphism it is a homeomorphism onto its image, since $M$ is compact. So it is an embedding of $M$ in $\mathbb{R}^{N-1}$. Repeat until $N = 2n + 1$.

For the immersion, start with $M \subseteq \mathbb{R}^{2n+1}$. The map $\tau$ has a domain of dimension $2n < 2n + 1$, so its image has measure zero. A unit vector $\mathbf{a}$ outside it gives an immersion $\pi_{\mathbf{a}}$ of $M$ in $\mathbb{R}^{2n}$.
:::

This is the **Whitney embedding theorem** for compact manifolds. The answer to the question of Chapter 1 is yes: a compact manifold defined by charts is diffeomorphic to a submanifold of $\mathbb{R}^{2n+1}$, and the abstract definition gives no new compact manifolds. It still matters. $\mathbb{R}P^2$ and $SO(3)$ have no natural place in a Euclidean space, and the abstract definition lets us work on them without choosing one.

For a curve, $n = 1$, the theorem gives an embedding in $\mathbb{R}^3$ and an immersion in $\mathbb{R}^2$. The secant directions of a curve in $\mathbb{R}^3$ can fill an open set of the sphere of directions, since $\sigma$ has a domain of dimension $3$. So a projection to the plane usually has crossings. The tangent directions form the curve $\pm \gamma'(t)/\lVert \gamma'(t) \rVert$ on $S^2$, a set of measure zero, and the projection along any other direction is an immersion. @fig:pou-whitney-projection shows this for a trefoil knot.

::: figure fig:pou-whitney-projection {fig=g4-pou-whitney-projection width=1.0}
(a) A trefoil knot $\gamma$ in $\mathbb{R}^3$. (b) The sphere of directions with the two curves $\pm \gamma'/\lVert \gamma' \rVert$ of tangent directions, a set of measure zero. The projection along a direction off these curves is an immersion. (c) The projection of the knot to a plane along a direction off the curves: an immersed closed curve with three crossings. No projection of the trefoil to a plane is injective.
:::

The proof gives more than one direction: almost every direction works. So a small change of a projection keeps it an embedding. @exr:pou-compute estimates the measure of the bad directions of the trefoil on a grid of $S^2$.

## The theorem in general

Two improvements of @thm:pou-whitney are true, and we state them without proof.

The first removes compactness. Let $M$ be a smooth $n$-manifold, not compact. An argument of the same kind, with bump functions on countably many compact pieces of $M$, gives an injective immersion in $\mathbb{R}^{2n+1}$. It may not be a homeomorphism onto its image. To fix this, add a smooth exhaustion function $f$ (@prop:pou-exhaustion) as one more coordinate: the map $(F, f)$ is proper, and a proper injective immersion is an embedding with a closed image. With more care in the choice of projections, every smooth $n$-manifold has a smooth embedding in $\mathbb{R}^{2n+1}$ as a closed subset [@whitney1936], [@lee2013, Theorem 6.15].

The second lowers the dimension. Whitney proved in 1944 that every smooth $n$-manifold embeds in $\mathbb{R}^{2n}$ [@whitney1944]. In a second paper of the same year he showed that it immerses in $\mathbb{R}^{2n-1}$ when $n > 1$. This is the strong Whitney embedding theorem. Its proof removes the double points of an immersion in $\mathbb{R}^{2n}$ one at a time, with a device now called the Whitney trick. For $n = 2$ and $\mathbb{R}P^2$ the bound $2n = 4$ is sharp, as we now see.

## The projective plane in four dimensions

::: proposition prop:pou-rp2-r4 (An embedding of the projective plane) {lean="none: the statement uses the smooth structure of the projective plane, which this library has not defined yet"}
The map $G \colon S^2 \to \mathbb{R}^4$, $G(x, y, z) = (x^2 - y^2, \ xy, \ xz, \ yz)$, satisfies $G(-\mathbf{p}) = G(\mathbf{p})$. The map $F \colon \mathbb{R}P^2 \to \mathbb{R}^4$ with $F([\mathbf{p}]) = G(\mathbf{p})$ is a smooth embedding.
:::

::: proof
Each component of $G$ is a quadratic form, so $G(-\mathbf{p}) = G(\mathbf{p})$ and $F$ is well defined. Since the quotient map $\pi \colon S^2 \to \mathbb{R}P^2$ is a local diffeomorphism (@prop:tgt-double-cover) and $F \circ \pi = G$, the map $F$ is smooth, and it is an immersion when $G$ is.

$F$ is injective. Let $G(\mathbf{p}) = G(\mathbf{q})$, with $\mathbf{p} = (x, y, z)$. In complex notation, $(x + iy)^2 = (x^2 - y^2) + 2ixy$, so $G(\mathbf{p})$ determines $(x + iy)^2$. This gives $x + iy$ up to sign, and $x^2 + y^2$, and so $z^2 = 1 - x^2 - y^2$. If $z = 0$, then $\mathbf{p} = (x, y, 0)$ is known up to sign. If $z \ne 0$, choose the sign of $z$; then $x = xz/z$ and $y = yz/z$ are known from the last two components. In both cases $\mathbf{q} = \pm \mathbf{p}$, so $[\mathbf{q}] = [\mathbf{p}]$.

$G$ is an immersion. Let $\mathbf{v} = (v^1, v^2, v^3)$ be tangent to $S^2$ at $\mathbf{p}$, so $\mathbf{p} \cdot \mathbf{v} = 0$, and suppose that $dG_{\mathbf{p}}(\mathbf{v}) = 0$:
$$ 2(x v^1 - y v^2) = 0 , \quad y v^1 + x v^2 = 0 , \quad z v^1 + x v^3 = 0 , \quad z v^2 + y v^3 = 0 . $$
The first two equations say that $(x + iy)(v^1 + iv^2) = 0$. If $x + iy \ne 0$, then $v^1 = v^2 = 0$, and the last two equations give $x v^3 = y v^3 = 0$, so $v^3 = 0$. If $x = y = 0$, then $z = \pm 1$, the last two equations give $v^1 = v^2 = 0$, and $\mathbf{p} \cdot \mathbf{v} = z v^3 = 0$ gives $v^3 = 0$. So $dG_{\mathbf{p}}$ is injective on $T_{\mathbf{p}}S^2$.

$\mathbb{R}P^2$ is compact, as the image of $S^2$. So the injective immersion $F$ is an embedding by @thm:tcpt-homeomorphism.
:::

$\mathbb{R}P^2$ does not embed in $\mathbb{R}^3$. Chapter 9 proves that each compact hypersurface of $\mathbb{R}^{n+1}$ is orientable, and $\mathbb{R}P^2$ is not orientable. It does immerse in $\mathbb{R}^3$. @thm:pou-whitney gives an immersion only in $\mathbb{R}^{2n} = \mathbb{R}^4$, but the strong theorem gives one in $\mathbb{R}^{2n-1} = \mathbb{R}^3$. Boy found such an immersion in 1901, as a student of Hilbert [@boy1903]. @fig:pou-boy draws it. The surface meets itself along a closed curve with three loops, which all pass through one triple point.

::: figure fig:pou-boy {fig=g4-pou-boy width=1.0}
Boy's surface, an immersion of $\mathbb{R}P^2$ in $\mathbb{R}^3$, drawn from the parametrization of Bryant and Kusner, seen from two directions. (a) Seen along its axis of threefold symmetry. (b) Seen from the side. It has no boundary and no singular points, but it meets itself along curves.
:::

::: check chk:pou-whitney
1. For $S^1$ with the two stereographic charts, write down the map @eq:pou-compact-embedding. In which $\mathbb{R}^N$ does it land?
2. Which projections of the circle $x^2 + y^2 = 1$, $z = 0$ in $\mathbb{R}^3$ to a plane are injective? Which are immersions?
3. Compute $G(\mathbf{p})$ in @prop:pou-rp2-r4 for $\mathbf{p} = (1, 0, 0)$, $(0, 1, 0)$ and $(0, 0, 1)$.
:::
