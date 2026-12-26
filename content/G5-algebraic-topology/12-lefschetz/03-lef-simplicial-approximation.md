---
title: Simplicial approximation
---

The Hopf trace formula needs a cellular map, and @thm:cell-approximation gives one up to homotopy, without a proof. For the fixed point theorem we need more control: the new map must stay close to the old one. This section proves that a map of simplicial complexes is close to a simplicial map, after a subdivision of its domain.

## Simplicial maps and stars

Let $\mathcal{K}$ be a finite simplicial complex on the vertex set $V = \{ 0, \ldots, m \}$, with its space $|\mathcal{K}| \subseteq \mathbb{R}^{m+1}$ (@def:shom-simplicial-complex). A point $x \in |\mathcal{K}|$ has the coordinates $x_v \ge 0$, with $\sum_v x_v = 1$. The **carrier of a point** $x$ is the set $\{ v : x_v > 0 \}$, a simplex of $\mathcal{K}$. Let $|s|$ be the closed simplex, the convex hull of the points $e_v$ for $v \in s$. Then $x$ lies in $|s|$ exactly when its carrier is a face of $s$.

::: definition def:lef-simplicial-map (Simplicial map)
Let $\mathcal{K}$ and $\mathcal{L}$ be finite simplicial complexes. A **simplicial map** $g \colon \mathcal{K} \to \mathcal{L}$ is a map of the vertices such that $g(s) = \{ g(v) : v \in s \}$ is a simplex of $\mathcal{L}$ for each simplex $s$ of $\mathcal{K}$. It induces the map $|g| \colon |\mathcal{K}| \to |\mathcal{L}|$, $x \mapsto \sum_v x_v \, e_{g(v)}$.
:::

::: lean def:lef-simplicial-map
:::

The map $|g|$ is the restriction of the linear map that sends $e_v$ to $e_{g(v)}$, so it is continuous. It is affine on each closed simplex and sends $|s|$ onto $|g(s)|$, a simplex that may have a smaller dimension. We write $g$ for $|g|$. A simplicial map is cellular for the structures whose cells are the open simplices, since it sends the $k$-simplices into the union of the simplices of dimension at most $k$.

::: definition def:lef-star (Open star) {lean="none: the definition uses the space of a simplicial complex, which Mathlib does not have"}
The **open star** of a vertex $v$ of $\mathcal{K}$ is $\operatorname{St} v = \{ x \in |\mathcal{K}| : x_v > 0 \}$.
:::

The coordinate $x_v$ is continuous, so $\operatorname{St} v$ is open in $|\mathcal{K}|$. It is the set of the points whose carrier contains $v$, the union of the interiors of the simplices with the vertex $v$ (@fig:lef-star). The open stars of all vertices cover $|\mathcal{K}|$, since the coordinates of a point sum to $1$.

::: figure fig:lef-star {fig=g5-lef-star width=0.9}
(a) A triangulated disc and the open star of the vertex $v$, shaded. It contains the open triangles and edges at $v$ and the point $v$, but not the outer edges of those triangles. (b) The star condition: a map $f$ sends the open star of $v$ into the open star of the vertex $g(v)$.
:::

::: lemma lem:lef-stars (Stars that meet) {lean="none: the statement uses open stars, which this library has not defined yet"}
Let $w_0, \ldots, w_k$ be vertices of $\mathcal{L}$. A point $y$ lies in $\operatorname{St} w_0 \cap \cdots \cap \operatorname{St} w_k$ exactly when $w_0, \ldots, w_k$ are vertices of the carrier of $y$. So the intersection is not empty exactly when $\{ w_0, \ldots, w_k \}$ is a simplex of $\mathcal{L}$.
:::

::: proof
The first statement is the definition: $y_{w_i} > 0$ for each $i$. If $y$ is in the intersection, then $\{ w_0, \ldots, w_k \}$ is a subset of the carrier of $y$, so it is a simplex. Conversely, if it is a simplex $t$, the barycenter of $|t|$ has the coordinate $1/(k+1)$ at each $w_i$.
:::

## Simplicial approximations

::: definition def:lef-simplicial-approximation (Simplicial approximation) {lean="none: the definition uses open stars, which Mathlib does not have"}
Let $f \colon |\mathcal{K}| \to |\mathcal{L}|$ be a map. A **simplicial approximation** to $f$ is a map $g$ of the vertices of $\mathcal{K}$ to those of $\mathcal{L}$ with
$$ f(\operatorname{St} v) \subseteq \operatorname{St} g(v) \qquad \text{for each vertex } v \text{ of } \mathcal{K} . $$ {#eq:lef-star-condition}
:::

::: lemma lem:lef-approximation-close (A simplicial approximation is close) {lean="none: the statement uses simplicial approximation, which this library has not defined yet"}
Let $g$ be a simplicial approximation to $f \colon |\mathcal{K}| \to |\mathcal{L}|$. Then $g$ is a simplicial map. For each $x \in |\mathcal{K}|$, the points $f(x)$ and $g(x)$ lie in the closed simplex $|t|$ of the carrier $t$ of $f(x)$. The maps $f$ and $g$ are homotopic by $h_s(x) = (1 - s) f(x) + s \, g(x)$.
:::

::: proof
Let $x \in |\mathcal{K}|$ have the carrier $s = \{ v_0, \ldots, v_k \}$. Then $x \in \operatorname{St} v_i$ for each $i$, so $f(x) \in \operatorname{St} g(v_i)$ by @eq:lef-star-condition. By @lem:lef-stars, each $g(v_i)$ is a vertex of the carrier $t$ of $f(x)$. So $g(s) \subseteq t$ is a simplex, and $g(x) = \sum_i x_{v_i} e_{g(v_i)}$ lies in $|t|$. Each simplex of $\mathcal{K}$ is the carrier of its barycenter, so $g$ is simplicial. The segment from $f(x)$ to $g(x)$ lies in the convex set $|t| \subseteq |\mathcal{L}|$. The formula for $h_s$ is continuous in $(x, s)$, as a map into $\mathbb{R}^{m'+1}$ with values in $|\mathcal{L}|$.
:::

A simplicial approximation need not exist. Let $\mathcal{S}$ be the boundary of a triangle, with the vertices $0$, $1$, $2$. Identify $|\mathcal{S}|$ with $S^1$ by the homeomorphism that sends each edge, at constant speed, onto an arc of a third of a turn. The vertices sit at the angles $0$, $\frac{1}{3}$ and $\frac{2}{3}$, measured in turns. Let $f(z) = z^2$. The star of the vertex $0$ is the open arc of angles between $-\frac{1}{3}$ and $\frac{1}{3}$. The arc has length $\frac{2}{3}$ of a turn, and $f$ doubles lengths, so its image wraps $\frac{4}{3}$ of a turn and is all of $S^1$. Each open star misses a vertex, so none of them holds this image. The remedy is to make the simplices of the domain smaller, which is why we subdivide.

## Subdivision

The barycentric subdivision $\operatorname{Sd} \mathcal{K}$ is the simplicial complex whose vertices are the simplices of $\mathcal{K}$, and whose simplices are the chains $s_0 \subsetneq s_1 \subsetneq \cdots \subsetneq s_k$. Send a vertex $s$ to the barycenter $b(s)$ of $|s|$ and extend affinely on each simplex. This map $|\operatorname{Sd} \mathcal{K}| \to |\mathcal{K}|$ is continuous. It is a bijection, since the simplices of the subdivision of each simplex cover it and two of them meet in a common face, as noted after @def:exc-subdivision. Its domain is compact and its target is Hausdorff, so it is a homeomorphism. We use it to view $\operatorname{Sd} \mathcal{K}$ as a finer triangulation of the same space. Iterating gives $\operatorname{Sd}^r \mathcal{K}$. The mesh of $\mathcal{K}$ is the largest diameter of its closed simplices. If $\mathcal{K}$ has dimension $n$, @lem:exc-diameter gives
$$ \operatorname{mesh} \operatorname{Sd}^r \mathcal{K} \le \Big( \frac{n}{n+1} \Big)^r \operatorname{mesh} \mathcal{K} , $$
which tends to $0$ as $r \to \infty$.

::: theorem thm:lef-simplicial-approximation (Simplicial approximation) {lean="none: the statement uses simplicial approximation, which this library has not defined yet"}
Let $\mathcal{K}$ and $\mathcal{L}$ be finite simplicial complexes, and let $f \colon |\mathcal{K}| \to |\mathcal{L}|$ be a map. Then there is an $r \ge 0$ and a simplicial approximation $g \colon \operatorname{Sd}^r \mathcal{K} \to \mathcal{L}$ to $f$, and $g \simeq f$. Moreover, $r$ can be any integer with $\operatorname{mesh} \operatorname{Sd}^r \mathcal{K}$ smaller than a Lebesgue number of the cover of $|\mathcal{K}|$ by the sets $f^{-1}(\operatorname{St} w)$.
:::

We call this the **simplicial approximation theorem**. The proof has four steps.

1. The sets $f^{-1}(\operatorname{St} w)$ form an open cover with a Lebesgue number $\delta$.
2. Subdivide until the mesh is less than $\delta$.
3. Then each open star of the subdivision lies in a ball of radius $\delta$, so in one set of the cover; this chooses $g$.
4. @lem:lef-approximation-close does the rest.

::: proof
Step 1. The open stars of $\mathcal{L}$ cover $|\mathcal{L}|$, and $f$ is continuous, so the sets $f^{-1}(\operatorname{St} w)$ form an open cover of $|\mathcal{K}|$. The space $|\mathcal{K}|$ is a finite union of closed simplices, so it is compact. A compact metric space is sequentially compact, and @thm:cpt-lebesgue-number gives a Lebesgue number $\delta > 0$: each ball $B(x, \delta)$ lies in some $f^{-1}(\operatorname{St} w)$ (@def:cpt-lebesgue-number).

Step 2. Choose $r$ with $\operatorname{mesh} \operatorname{Sd}^r \mathcal{K} < \delta$, and write $\mathcal{K}' = \operatorname{Sd}^r \mathcal{K}$.

Step 3. Let $v$ be a vertex of $\mathcal{K}'$, and let $x \in \operatorname{St} v$, open star in $\mathcal{K}'$. The carrier of $x$ contains $v$, so $x$ and $v$ lie in one closed simplex of $\mathcal{K}'$, of diameter less than $\delta$. Hence $\operatorname{St} v \subseteq B(v, \delta)$, which lies in some $f^{-1}(\operatorname{St} w)$. Choose such a $w$ and put $g(v) = w$. Then $f(\operatorname{St} v) \subseteq \operatorname{St} g(v)$.

Step 4. So $g$ is a simplicial approximation to $f$, and @lem:lef-approximation-close shows that $g$ is simplicial and homotopic to $f$.
:::

The proof gives more. Each point $g(x)$ lies in the same closed simplex of $\mathcal{L}$ as $f(x)$. So if $\operatorname{mesh} \mathcal{L} < \varepsilon$, then $|f(x) - g(x)| < \varepsilon$ for all $x$.

## Degrees from simplicial maps

Let $\mathcal{S}$ be the boundary of the simplex on $\{ 0, \ldots, n+1 \}$, all its proper nonempty subsets, so $|\mathcal{S}| \cong S^n$. Let $f \colon |\mathcal{S}| \to |\mathcal{S}|$ have a simplicial approximation $g \colon \operatorname{Sd}^r \mathcal{S} \to \mathcal{S}$. Fix an $n$-simplex $\sigma$ of $\mathcal{S}$ and its barycenter $y$. An $n$-simplex $\tau$ of $\operatorname{Sd}^r \mathcal{S}$ contains a point of $g^{-1}(y)$ only if $g$ maps its vertices bijectively onto those of $\sigma$. Then $g$ is an affine homeomorphism $|\tau| \to |\sigma|$, and there is one such point, inside $\tau$. Simplices of lower dimension map into faces, which miss $y$. By @lem:cell-local-sum,
$$ \deg f = \deg g = p - q , $$ {#eq:lef-degree-count}
where $p$ and $q$ count the $n$-simplices $\tau$ that $g$ maps onto $\sigma$ with and against the orientations. Here each local degree is $\pm 1$, as for a homeomorphism (@def:cell-local-degree).

For $f(z) = z^2$ on the triangle $\mathcal{S}$ above, one subdivision is enough (@fig:lef-simplicial-approximation). The six vertices of $\operatorname{Sd} \mathcal{S}$ sit at the angles $\frac{k}{6}$, and the star of the $k$-th one is the arc of angles between $\frac{k-1}{6}$ and $\frac{k+1}{6}$. The map $f$ sends it onto the arc between $\frac{k-1}{3}$ and $\frac{k+1}{3}$, the open star of the vertex at the angle $\frac{k}{3}$. So $g$ sends the vertex $k$ of $\operatorname{Sd} \mathcal{S}$ to the vertex $k$ modulo $3$ of $\mathcal{S}$. Each edge of $\mathcal{S}$ is covered by two edges of $\operatorname{Sd} \mathcal{S}$, both with the orientation, so $\deg f = 2$.

::: figure fig:lef-simplicial-approximation {fig=g5-lef-simplicial-approximation width=0.9}
(a) The subdivision $\operatorname{Sd} \mathcal{S}$ of the boundary of a triangle, with the vertices $0, \ldots, 5$ at the angles $\frac{k}{6}$. Each edge is coloured by its image under $g$. (b) The triangle $\mathcal{S}$ with the vertices $0$, $1$, $2$. The map $g$ sends the vertex $k$ to $k$ modulo $3$, and it covers each edge of $\mathcal{S}$ twice in the same direction, so $\deg g = 2$.
:::

## Maps into larger spheres

Section 8.6 stated that each map $S^k \to S^n$ with $k < n$ is homotopic to a constant (@cor:cell-spheres-homotopy), and deduced it from @thm:cell-approximation, which was not proved there. Here is a complete proof. Let $\mathcal{S}^k$ and $\mathcal{S}^n$ be the boundaries of simplices of dimensions $k+1$ and $n+1$, and let $f \colon |\mathcal{S}^k| \to |\mathcal{S}^n|$ be a map. By @thm:lef-simplicial-approximation, $f$ is homotopic to a simplicial map $g \colon \operatorname{Sd}^r \mathcal{S}^k \to \mathcal{S}^n$. Its image lies in the union of the simplices of dimension at most $k < n$, so it misses the barycenter $y$ of an $n$-simplex. The space $|\mathcal{S}^n| \setminus \{ y \}$ is homeomorphic to $S^n$ minus a point, by the radial projection from the center of the big simplex. So it is homeomorphic to $\mathbb{R}^n$ and contractible. Hence $g$ is homotopic to a constant inside it, and so is $f$.

::: check chk:lef-simplicial-approximation
1. Describe the open star of a vertex of the boundary of a tetrahedron, and of its barycentric subdivision.
2. Let $\mathcal{K}$ be the complex of an edge $\{ 0, 1 \}$ and its vertices. Is the constant map $|\mathcal{K}| \to |\mathcal{K}|$ with the value $\frac{1}{2}(e_0 + e_1)$ a simplicial map? Find a simplicial approximation to it.
3. Why is the image of a simplicial map $g \colon \operatorname{Sd}^r \mathcal{S}^k \to \mathcal{S}^n$ not all of $|\mathcal{S}^n|$ when $k < n$?
:::
