---
title: The volume theorem
---

Volume is a continuous simple valuation that does not change under rigid motions. This section proves **Klain's volume theorem**: each such valuation is a multiple of the volume. With @thm:vltn-klain we know that the valuation vanishes on centrally symmetric bodies once it vanishes on the unit cube. A simplex is not symmetric, but it fits with its mirror image and a symmetric middle part into a parallelotope, and a cut shows that the mirror image has the same value.

## The mirror cut

Let $\Delta$ be a simplex in $\mathbb{R}^n$, $n \ge 2$, with the facets $F_0, \dots, F_n$, the outer unit normals $u_0, \dots, u_n$ and the opposite corners $x_0, \dots, x_n$. Let $a_i = \operatorname{vol}_{n-1}(F_i)$ and let $h_i$ be the distance from $x_i$ to the hyperplane of $F_i$, so that $\operatorname{vol}(\Delta) = a_i h_i / n$. A point $x = \sum_i \lambda_i x_i$ of $\Delta$ with $\sum_i \lambda_i = 1$ has the distance $\lambda_i h_i$ from the hyperplane of $F_i$. So the point
$$ z = \sum_i \frac{a_i}{a_0 + \dots + a_n} \, x_i $$
has the same distance $\rho = n \operatorname{vol}(\Delta)/(a_0 + \dots + a_n)$ from all facets. It is the centre of the inscribed ball. Let $p_i = z + \rho u_i$, the foot of $z$ on the hyperplane of $F_i$. For $j \ne i$ we get $\langle p_i - z, u_j \rangle = \rho \langle u_i, u_j \rangle < \rho$, so $p_i$ lies in the relative interior of $F_i$.

For $i \ne j$ let $G_{ij} = F_i \cap F_j$, a face of dimension $n - 2$, and let
$$ P_{ij} = \operatorname{conv}\big( \{z, p_i\} \cup G_{ij} \big) . $$
Let $\sigma_{ij}$ be the reflection in the hyperplane $\{x : \langle x - z, u_i - u_j \rangle = 0\}$. It fixes $z$. Each $x \in G_{ij}$ has $\langle x - z, u_i \rangle = \langle x - z, u_j \rangle = \rho$, so $\sigma_{ij}$ fixes $G_{ij}$. Since $|u_i - u_j|^2 = 2 - 2\langle u_i, u_j \rangle$, the reflection maps $u_i$ to $u_j$ and $p_i$ to $p_j$. Thus $\sigma_{ij} P_{ij} = P_{ji}$, as in @fig:vltn-mirror.

::: figure fig:vltn-mirror {fig=g26-vltn-mirror width=0.85}
The mirror cut of a triangle. The centre $z$ of the inscribed circle, the feet $p_0, p_1, p_2$ on the sides, and the six pieces $P_{ij}$. The reflection $\sigma_{12}$ in the line through $z$ and the corner $G_{12}$ maps $P_{12}$ to $P_{21}$.
:::

::: lemma lem:vltn-mirror-cut (A simplex and its mirror image) {lean="none: Mathlib has no scissors congruence"}
The sets $P_{ij}$, $i \ne j$, cut $\Delta$. For each reflection $r$ in a hyperplane, the simplices $\Delta$ and $r\Delta$ are scissors congruent, with the pieces $rP_{ij} = (r \sigma_{ij}) P_{ji}$.
:::

::: proof
The facets of the simplex $F_i$ are the sets $G_{ij}$, $j \ne i$. As in the proof of @lem:vltn-triangulation, the cones from $p_i$ over the $G_{ij}$ cut $F_i$, and the cones from $z$ over these pieces cut $\Delta$. These cones are the $P_{ij}$. The sets $r P_{ij}$ cut $r\Delta$. Each $r\sigma_{ij}$ is a product of two reflections, so it is a proper rigid motion, and $(r\sigma_{ij}) P_{ji} = r P_{ij}$.
:::

## The theorem

::: theorem thm:vltn-volume (The volume theorem) {lean="none: Mathlib has no valuations on convex bodies"}
Let $\mu$ be a continuous simple valuation on $\mathcal{K}^n$ that is invariant under proper rigid motions. Then $\mu(K) = c \operatorname{vol}(K)$ for all $K$, with $c = \mu([0, 1]^n)$.
:::

::: proof
Let $\nu = \mu - c \operatorname{vol}$. It is a continuous simple valuation, invariant under proper rigid motions, and $\nu([0, 1]^n) = 0$. By @thm:vltn-klain, $\nu(K) = 0$ for each centrally symmetric body $K$. For $n = 1$ each body is a segment or a point, and we are done. Let $n \ge 2$.

Step 1: $\nu(-\Delta) = \nu(\Delta)$ for each simplex $\Delta$. For a reflection $r$, @lem:vltn-mirror-cut and @prop:vltn-simple-additive give
$$ \nu(r\Delta) = \sum_{i \ne j} \nu(r P_{ij}) = \sum_{i \ne j} \nu\big( (r\sigma_{ij}) P_{ji} \big) = \sum_{i \ne j} \nu(P_{ji}) = \nu(\Delta) . $$
The map $x \mapsto -x$ is the product of the $n$ reflections in the coordinate hyperplanes. Each reflection maps a simplex to a simplex, so $n$ such steps give the claim.

Step 2: $\nu(\Delta) = 0$ for each simplex. Since $\nu$ is translation invariant, let $\Delta = \operatorname{conv}\{0, v_1, \dots, v_n\}$, and let $\Pi = [0, v_1] + \dots + [0, v_n]$. Write the points of $\Pi$ as $\sum_i \lambda_i v_i$ with $\lambda \in [0, 1]^n$. Then $\Delta$ is the part with $\sum_i \lambda_i \le 1$, and the part $\Delta'$ with $\sum_i \lambda_i \ge n - 1$ is $\Delta' = v - \Delta$ with $v = v_1 + \dots + v_n$. For $n \ge 3$ the part $M$ with $1 \le \sum_i \lambda_i \le n - 1$ is a convex body, symmetric about $v/2$. The three parts have no common interior points, so by @prop:vltn-simple-additive and Step 1,
$$ 0 = \nu(\Pi) = \nu(\Delta) + \nu(M) + \nu(v - \Delta) = \nu(\Delta) + 0 + \nu(-\Delta) = 2\nu(\Delta) . $$
For $n = 2$ the middle part is a segment and $\Pi = \Delta \cup (v - \Delta)$. Here $x \mapsto v - x$ is a rotation by $\pi$, so $0 = \nu(\Pi) = 2\nu(\Delta)$ without Step 1.

Step 3: by @lem:vltn-triangulation and @prop:vltn-simple-additive, $\nu(P) = 0$ for each polytope $P$ with interior points, and $\nu(P) = 0$ for the others since $\nu$ is simple. By @thm:cbod-polytopes each convex body is a limit of polytopes, and $\nu$ is continuous, so $\nu = 0$.
:::

The proof uses rotations only in Step 1 and in the case $n = 2$. Translation invariance by itself does not suffice: @sec:vltn-klain gives a continuous simple translation invariant valuation on $\mathcal{K}^3$ that vanishes on the cube but not on a prism.

::: check chk:vltn-volume

1. For the triangle with the corners $(0, 0)$, $(4, 0)$ and $(0, 3)$, find the centre $z$ of the inscribed circle and the feet $p_i$.
2. In Step 2 with $n = 3$, describe the middle part $M$ of the unit cube cut by the planes $\lambda_1 + \lambda_2 + \lambda_3 = 1$ and $= 2$.
3. Why does Step 1 need a cut, while for $n = 2$ the rotation by $\pi$ suffices?
:::
