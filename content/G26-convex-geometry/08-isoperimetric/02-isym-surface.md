---
title: Surface area
---

In this chapter $\operatorname{vol}$ is Lebesgue measure on $\mathbb{R}^n$, $B$ is the closed unit ball, $\kappa_n = \operatorname{vol}(B)$, and $|A|_{n-1}$ is the $(n-1)$-dimensional volume of a set $A$ in a hyperplane, as in Chapter 6. Chapter 6 defines the surface area of a convex body by a mixed volume. This section shows that this number is the limit of the areas of polytopes, the Minkowski content and, up to a constant, the Hausdorff measure of the boundary.

## The definition

::: definition def:isym-surface-area (Surface area of a convex body) {lean="none: Mathlib has no mixed volumes and no surface area of a convex body"}
Let $n \ge 2$ and let $K$ be a convex body in $\mathbb{R}^n$. The **surface area of a convex body** $K$ is
$$ S(K) = n V(K[n-1], B) = n W_1(K) . $$
This is the number $S(K)$ of @def:mixv-quermassintegral, so the text uses one number and not two. If $\dim K = n - 1$, then $S(K) = 2 |K|_{n-1}$ by @prop:mixv-flat, since both sides of the flat body count. If $\dim K \le n - 2$, then $S(K) = 0$.
:::

The last claim comes from @prop:mixv-positive. The mixed volume $V(K, \dots, K, B)$ is positive only if $K$ contains $n - 1$ segments with linearly independent directions, and a body of dimension at most $n - 2$ contains no such segments. In the plane $S(K)$ is the perimeter: by @eq:mixv-ball-measure and @eq:cbod-perimeter, $S(K) = 2V(K, B) = \pi w(K) = \operatorname{per}(K)$. A segment of length $a$ in the plane has $S = 2a$, and the unit square has $S = 4$.

## Hausdorff measure on a hyperplane

We compare $S(K)$ with the Hausdorff measure $\mathcal{H}^{n-1}$ of @def:haus-measure. By part 2 of @prop:haus-lebesgue-line, $\mathcal{H}^{m} = c_m m_m$ on the Borel sets of $\mathbb{R}^m$, for the constant $c_m = \mathcal{H}^m((0, 1]^m)$. The volume N6 writes $\kappa_m$ for this constant. We write $c_m$, since here $\kappa_m$ is the volume of the unit ball. The value of $c_m$ is not needed, and $c_1 = 1$ by part 1 of @prop:haus-lebesgue-line.

::: lemma lem:isym-hyperplane (Hausdorff measure on a hyperplane) {lean="none: Mathlib has hausdorffMeasure_pi_real, the equality of the Hausdorff measure and volume on the functions from a finite type to the real numbers with the distance of the largest coordinate, and no form for a hyperplane"}
Let $E$ be an affine hyperplane in $\mathbb{R}^n$, $n \ge 2$, and let $A \subseteq E$ be a Borel set. Then $\mathcal{H}^{n-1}(A) = c_{n-1} |A|_{n-1}$.
:::

::: proof
Choose an isometry $\varphi$ of $\mathbb{R}^{n-1}$ onto $E$. Then $|A|_{n-1} = m_{n-1}(\varphi^{-1}(A))$, and $\varphi^{-1}(A)$ is a Borel set. In @def:haus-measure the value for $A$ does not change if we cover $A$ by subsets of $E$ in place of subsets of $\mathbb{R}^n$, since $U \cap E$ has at most the diameter of $U$. So @prop:haus-lipschitz for the isometry $\varphi$ gives $\mathcal{H}^{n-1}(A) = \mathcal{H}^{n-1}(\varphi^{-1}(A))$, and part 2 of @prop:haus-lebesgue-line in $\mathbb{R}^{n-1}$ gives $c_{n-1} m_{n-1}(\varphi^{-1}(A))$.
:::

In particular each subset of an affine subspace of dimension at most $n - 2$ has $\mathcal{H}^{n-1}$-measure $0$. It lies in a hyperplane $E$, in a Borel set of measure $0$ there.

## Four views of the surface area

The nearest point $p_C(z)$ of a closed convex set $C$ to $z$ is unique by @prop:cvxh-nearest. For the proof below we need two more facts about it.

::: lemma lem:isym-nearest (The nearest-point map) {lean="none: Mathlib has the orthogonal projection onto a closed convex set only through exists_norm_eq_iInf_of_complete_convex, and not this lemma"}
Let $C \subseteq D$ be convex bodies in $\mathbb{R}^n$.

1. $|p_C(x) - p_C(y)| \le |x - y|$ for all $x, y \in \mathbb{R}^n$.
2. $\partial C \subseteq p_C(\partial D)$.
:::

::: proof

1. Put $p = p_C(x)$ and $q = p_C(y)$. By @prop:cvxh-nearest, $\langle x - p, q - p \rangle \le 0$ and $\langle y - q, p - q \rangle \le 0$. The sum of these two numbers is $\langle (x - y) - (p - q), q - p \rangle = |p - q|^2 - \langle x - y, p - q \rangle$. So $|p - q|^2 \le \langle x - y, p - q \rangle \le |x - y| \, |p - q|$.
2. Let $y \in \partial C$. By part 1 of @thm:cvxh-support there is a unit vector $u$ with $\langle z - y, u \rangle \le 0$ for all $z \in C$. For $t \ge 0$ and $z \in C$ we get $\langle (y + tu) - y, z - y \rangle = t \langle u, z - y \rangle \le 0$, so $p_C(y + tu) = y$ by @prop:cvxh-nearest. The set of $t \ge 0$ with $y + tu \in D$ is compact and contains $0$, since $y \in C \subseteq D$. Let $t^*$ be its largest element. Then $y + t^* u \in D$, and $y + tu \notin D$ for $t > t^*$. So $y + t^* u \in \partial D$, and its image is $y$.
:::

::: proposition prop:isym-surface-area (Surface area of a convex body) {lean="none: Mathlib has no mixed volumes and no surface area of a convex body"}
Let $n \ge 2$, and let $K$ and $L$ be convex bodies in $\mathbb{R}^n$.

1. If $K_k \to K$ in $d_H$, then $S(K_k) \to S(K)$. For a polytope $P$ with interior points, $S(P)$ is the sum of the areas $|F|_{n-1}$ of the facets $F$ of $P$.
2. $S(K) = \lim_{s \downarrow 0} \big( \operatorname{vol}(K + sB) - \operatorname{vol}(K) \big)/s = \mathcal{M}(K)$, the Minkowski content of @def:brmk-content.
3. If $K$ has interior points, then $\mathcal{H}^{n-1}(\partial K) = c_{n-1} S(K)$. If $\dim K = n - 1$, then $\partial K = K$ and $\mathcal{H}^{n-1}(K) = c_{n-1} |K|_{n-1} = c_{n-1} S(K)/2$. If $\dim K \le n - 2$, then $\mathcal{H}^{n-1}(K) = S(K) = 0$.
4. If $K \subseteq L$, then $S(K) \le S(L)$.
5. $S(gK + x) = S(K)$ for each $g \in O(n)$ and $x \in \mathbb{R}^n$, and $S(\lambda K) = \lambda^{n-1} S(K)$ for $\lambda \ge 0$.
:::

::: proof
Part 5 follows from parts 2, 3 and 4 of @thm:mixv-rules, since $gB = B$ and $|\det g| = 1$. Part 1 follows from part 5 of @thm:mixv-rules, and the formula for $P$ is @lem:mixv-first-variation with $Q = B$, since $h_B(u) = 1$ for unit vectors $u$.

Part 2. By @thm:mixv-steiner, $\operatorname{vol}(K + sB) - \operatorname{vol}(K) = \sum_{j=1}^n \binom{n}{j} W_j(K) s^j$. Divide by $s$ and let $s \downarrow 0$: the quotient tends to $n W_1(K) = S(K)$. The limit exists, so it is the lower limit of @def:brmk-content. This is the outer content. For a flat body $\operatorname{vol}(K) = 0$, and the limit $2|K|_{n-1}$ counts both sides.

Part 4. By parts 1 and 6 of @thm:mixv-rules we may replace the copies of $K$ in $V(K, \dots, K, B)$ by $L$ one at a time, and the value does not fall at each step.

Part 3, polytopes. Let $P$ be a polytope with interior points. By part 1 of @thm:pltp-facets, $P$ is the set of $x$ with $\langle x, u_F \rangle \le h_P(u_F)$ for all facets $F$. A point of $P$ at which all these finitely many inequalities are strict is an interior point. So each $x \in \partial P$ lies in a facet. Conversely, a point $x \in F$ is not interior, since $x + \varepsilon u_F \notin P$ for $\varepsilon > 0$. So $\partial P$ is the union of the facets. Two different facets lie in two different hyperplanes, so their intersection lies in an affine subspace of dimension at most $n - 2$ and has $\mathcal{H}^{n-1}$-measure $0$. By @thm:haus-properties, $\mathcal{H}^{n-1}$ is a measure on the Borel sets. So @lem:isym-hyperplane and part 1 give
$$ \mathcal{H}^{n-1}(\partial P) = \sum_F \mathcal{H}^{n-1}(F) = c_{n-1} \sum_F |F|_{n-1} = c_{n-1} S(P) . $$

Part 3, monotone. Let $C \subseteq D$ be convex bodies. By @lem:isym-nearest and @prop:haus-lipschitz with the constant $1$,
$$ \mathcal{H}^{n-1}(\partial C) \le \mathcal{H}^{n-1}(p_C(\partial D)) \le \mathcal{H}^{n-1}(\partial D) . $$

Part 3, bodies with interior points. Both sides do not change under translations, by part 5 and @prop:haus-scaling. So let $0$ be an interior point of $K$. Let $\varepsilon > 0$. Part 2 of @thm:cbod-polytopes gives a polytope $P$ with $P \subseteq K \subseteq (1 + \varepsilon) P$. Then $P$ has interior points, and $\partial ((1 + \varepsilon) P) = (1 + \varepsilon) \partial P$. The monotone step and @prop:haus-scaling give
$$ c_{n-1} S(P) \le \mathcal{H}^{n-1}(\partial K) \le (1 + \varepsilon)^{n-1} c_{n-1} S(P) . $$
Parts 4 and 5 give $S(P) \le S(K) \le (1 + \varepsilon)^{n-1} S(P)$. So $\mathcal{H}^{n-1}(\partial K)$ and $c_{n-1} S(K)$ both lie between $c_{n-1} S(P)$ and $(1 + \varepsilon)^{n-1} c_{n-1} S(P)$. Their quotient lies between $(1 + \varepsilon)^{-(n-1)}$ and $(1 + \varepsilon)^{n-1}$ for each $\varepsilon > 0$, so it is $1$.

Part 3, flat bodies. If $\dim K \le n - 1$, then $K$ has no interior points, so $\partial K = K$, and $K$ lies in a hyperplane $E$. If $\dim K = n - 1$, @lem:isym-hyperplane gives $\mathcal{H}^{n-1}(K) = c_{n-1} |K|_{n-1}$, and @def:isym-surface-area gives $S(K) = 2|K|_{n-1}$. If $\dim K \le n - 2$, then $\mathcal{H}^{n-1}(K) = 0$ by the remark after @lem:isym-hyperplane, and $S(K) = 0$.
:::

So for a body with interior points the three numbers agree: the limit of the sums of the facet areas of polytopes that tend to $K$, the Minkowski content, and $\mathcal{H}^{n-1}(\partial K)/c_{n-1}$. For a flat body the Hausdorff measure counts the body once, while $S(K)$ and the Minkowski content count it twice. For example, the square $[0, 1]^2 \times \{0\}$ in $\mathbb{R}^3$ has $S = 2$, and the unit cube has $S = 6$.

## Sets that are not convex

Part 4 fails for sets that are not convex. Let $k \ge 1$ and $0 < \delta < 1$, and let $A$ be the comb in the unit square $Q = [0, 1]^2$ made of the strip $[0, 1] \times [0, \delta]$ and the $k$ teeth $[\frac{2i}{2k}, \frac{2i+1}{2k}] \times [0, 1]$, $i = 0, \dots, k - 1$. Then $A \subseteq Q$ is a polygon. Its boundary contains the $2k$ vertical segments $\{\frac{j}{2k}\} \times [\delta, 1]$, $j = 0, \dots, 2k - 1$, each of length $1 - \delta$. These segments are disjoint, so @lem:isym-hyperplane with $c_1 = 1$ gives
$$ \mathcal{H}^1(\partial A) \ge 2k (1 - \delta) , $$
while $\mathcal{H}^1(\partial Q) = 4$. For $k = 3$ and $\delta = 0.1$ the boundary of $A$ is longer than $5.4$. In the plane the boundary of a polygon is never shorter than the boundary of its convex hull (@exr:isym-nonconvex). So among the polygons with a given hull, the hull itself has the shortest boundary.

::: check chk:isym-surface

1. Find $S(K)$ for the segment $[0, e_1]$ in $\mathbb{R}^2$ and in $\mathbb{R}^3$.
2. Find $\operatorname{vol}(K + sB)$ for the square $K = [0, 1]^2 \times \{0\}$ in $\mathbb{R}^3$, and read off $S(K)$.
3. Why is $\partial P$ the union of the facets only for a polytope $P$ with interior points?
:::
