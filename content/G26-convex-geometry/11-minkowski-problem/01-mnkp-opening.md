---
title: Bodies from their facets
---

## A polygon from its edges

Let $e_1, \dots, e_m$ be nonzero vectors in the plane with $e_1 + \dots + e_m = 0$. Suppose that no two of them have the same direction, and that they do not all lie on one line. Write $e_k = |e_k| (\cos\theta_k, \sin\theta_k)$ and number the vectors so that $0 \le \theta_1 < \theta_2 < \dots < \theta_m < 2\pi$. Put $p_0 = 0$ and $p_k = e_1 + \dots + e_k$, so that $p_m = p_0$.

::: example ex:mnkp-pentagon (A pentagon from five vectors)
The vectors $(3, 0)$, $(1, 2)$, $(-2, 2)$, $(-2, -1)$ and $(0, -3)$ have the sum $0$, and they are in the order of their angles $0^\circ$, $63.4^\circ$, $135^\circ$, $206.6^\circ$ and $270^\circ$. The partial sums give the points $(0, 0)$, $(3, 0)$, $(4, 2)$, $(2, 4)$ and $(0, 3)$. These are the vertices of a convex pentagon $P$ in the positive order, as in @fig:mnkp-edges. The shoelace formula gives
$$ \operatorname{area}(P) = \frac12 \big| 0 + (6 - 0) + (16 - 4) + (6 - 0) + 0 \big| = 12 . $$
The edge $e_k$, turned by a quarter turn in the negative sense, is $(e_{k,2}, -e_{k,1})$. This is $|e_k|$ times the unit outer normal $u_k$ of the edge. So the normals are $(0, -1)$, $(2, -1)/\sqrt5$, $(1, 1)/\sqrt2$, $(-1, 2)/\sqrt5$ and $(-1, 0)$, and the lengths are $3$, $\sqrt5$, $2\sqrt2$, $\sqrt5$ and $3$.
:::

::: figure fig:mnkp-edges {fig=g26-mnkp-edges width=0.9}
(a) Five vectors with the sum $0$, drawn from the origin. (b) The same vectors in the order of their angles, the tail of each at the head of the one before. They form the boundary of the convex pentagon of @ex:mnkp-pentagon. Each edge carries its unit outer normal.
:::

The construction works for each such list of vectors. Let $J$ be the quarter turn $J(x_1, x_2) = (x_2, -x_1)$, and put $u_k = J e_k / |e_k|$. For two indices,
$$ \langle e_j, u_k \rangle = |e_j| \sin(\theta_k - \theta_j) . $$
First, two neighbours in the cyclic order have angles that differ by less than $\pi$. If $\theta_{k+1} - \theta_k \ge \pi$, then all the other vectors $e_j$ have $\langle e_j, u_k \rangle > 0$ and $e_{k+1}$ has $\langle e_{k+1}, u_k \rangle \ge 0$. The sum of all the vectors is $0$ and $\langle e_k, u_k \rangle = 0$, so all these numbers are $0$, and the vectors lie on one line. This is not the case.

Now fix $k$ and walk once around the cycle from $p_k$. The step from $p_{j-1}$ to $p_j$ changes $\langle \cdot, u_k \rangle$ by $|e_j| \sin(\theta_k - \theta_j)$. For the indices $j$ after $k$ with $0 < \theta_j - \theta_k < \pi$ (in the cyclic sense) this is negative, and for the indices with $\pi < \theta_j - \theta_k < 2\pi$ it is positive. At most one index has $\theta_j - \theta_k = \pi$. So the values $\langle p_j, u_k \rangle$ decrease and then increase back to $\langle p_{k-1}, u_k \rangle = \langle p_k, u_k \rangle$. The first step decreases strictly, since the gap after $\theta_k$ is less than $\pi$. So the maximum of $\langle \cdot, u_k \rangle$ on $P = \operatorname{conv}\{p_1, \dots, p_m\}$ is attained exactly on the segment $[p_{k-1}, p_k]$. Thus $[p_{k-1}, p_k] = F(P, u_k)$ is an edge of $P$ with the outer normal $u_k$, and each $p_k$ lies on two of these edges. A vertex of a polygon lies on exactly two edges, so these are all the edges of $P$.

The polygon is unique up to a translation. Its edges, taken in the positive order, are the vectors $e_k$ in the order of their angles, since the outer normal of an edge is the edge turned by $J$. The edges as vectors determine the vertices once one vertex is fixed.

In the language of Chapter 6, the surface area measure of the polygon is
$$ S_P = \sum_{k=1}^m |e_k| \, \delta_{u_k} , $$
by @eq:mixv-polytope-measure. So the measure $\sum_k |e_k| \delta_{u_k}$ comes from a polygon. Its centroid is $\sum_k |e_k| u_k = J\big(\sum_k e_k\big) = 0$, and this is the condition on the vectors.

## A tetrahedron from its normals

Let $T = \operatorname{conv}\{0, \sqrt2 e_1, \sqrt2 e_2, \sqrt2 e_3\}$ in $\mathbb{R}^3$ (@fig:mnkp-normals). Three facets lie in the planes of the coordinates. They are right triangles with legs $\sqrt2$, of area $1$, and their outer normals are $-e_1$, $-e_2$ and $-e_3$. The fourth facet is an equilateral triangle with side $2$, of area $\sqrt3$, and its outer normal is $(1, 1, 1)/\sqrt3$. The facets are balanced, as @prop:mixv-closed says:
$$ 1 \cdot (-e_1) + 1 \cdot (-e_2) + 1 \cdot (-e_3) + \sqrt3 \cdot \frac{(1, 1, 1)}{\sqrt3} = 0 . $$

::: figure fig:mnkp-normals {fig=g26-mnkp-normals width=0.6}
The tetrahedron $T = \operatorname{conv}\{0, \sqrt2 e_1, \sqrt2 e_2, \sqrt2 e_3\}$. Each facet carries its unit outer normal and its area: $1$ on the three facets in the planes of the coordinates, and $\sqrt3$ on the facet with the normal $(1, 1, 1)/\sqrt3$.
:::

Now go the other way. Let $u_1, \dots, u_4$ be unit vectors in $\mathbb{R}^3$ that do not lie in a closed half of the sphere, and let $a_1, \dots, a_4 > 0$ with $\sum_i a_i u_i = 0$. We claim that a tetrahedron has the outer normals $u_i$ and the facet areas $a_i$.

The vectors $u_i$ span $\mathbb{R}^3$. If they lay in a plane $v^\perp$, they would lie in the closed half $\{\langle \cdot, v \rangle \ge 0\}$. So the $3 \times 4$ matrix with the columns $u_i$ has rank $3$, and its kernel has dimension $1$. Every vector $b$ with $\sum_i b_i u_i = 0$ is a multiple of $a$.

Put $P = \{x : \langle x, u_i \rangle \le 1 \text{ for } i = 1, \dots, 4\}$. It contains a ball around $0$. It is bounded: if $x_k \in P$ and $|x_k| \to \infty$, a limit point $d$ of $x_k / |x_k|$ is a unit vector with $\langle d, u_i \rangle \le 0$ for all $i$, and the $u_i$ would lie in a closed half of the sphere. So $P$ is a polytope with interior points (@thm:pltp-facets). Each facet normal of $P$ is one of the $u_i$. The facet normals of a polytope with interior points do not lie in a closed half of the sphere, by the same argument, so $P$ has at least four facets, and therefore exactly four. Its facet areas $b_i > 0$ satisfy $\sum_i b_i u_i = 0$ by @prop:mixv-closed. So $b = c a$ with $c > 0$, and the tetrahedron $c^{-1/2} P$ has the facet areas $a_i$.

In this small case, the normals determine the areas up to a common factor. With five or more normals the areas can vary, and the shape of the polytope changes with them. The proof of the general case needs a new idea.

## The question

Let $n \ge 2$. Chapter 6 gives each convex body $K$ in $\mathbb{R}^n$ a finite Borel measure $S_K$ on the sphere $S^{n-1}$, the surface area measure (@def:mixv-area-measure). For a polytope with interior points it puts the mass $|F(P, u)|_{n-1}$ at the normal $u$ of each facet (@eq:mixv-polytope-measure). The **Minkowski problem** asks the converse question: given a finite Borel measure $\mu$ on $S^{n-1}$, is there a convex body $K$ with $S_K = \mu$, and how many are there?

Section 11.2 gives two necessary conditions. The measure has the centroid $0$, and it is not concentrated on a great subsphere when $K$ has interior points. Section 11.3 proves that $K$ is unique up to a translation. Sections 11.4 and 11.5 prove that the two conditions are sufficient, first for polytopes and then for all measures.

::: check chk:mnkp-opening

1. Draw the polygon of the vectors $(2, 0)$, $(0, 1)$ and $(-2, -1)$. Find its area and its measure $S_P$.
2. Why can three vectors in $\mathbb{R}^3$ never be the facet normals of a polytope with interior points?
3. Find the facet areas of $\operatorname{conv}\{0, e_1, e_2, e_3\}$, and check the balance.
:::
