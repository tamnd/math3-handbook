---
title: Excision
---

Relative homology does not see what happens far inside the subspace. A set well inside $A$ can be cut out of both $X$ and $A$ without a change in $H_n(X, A)$. This is the tool that computes homology from pieces. Its proof cuts singular simplices into small pieces, the first gap of Section 7.1.

## The theorem

::: theorem thm:exc-excision (Excision) {lean="none: the statement uses relative homology, which Mathlib does not have"}
Let $Z \subseteq A \subseteq X$, with the closure of $Z$ inside the interior of $A$. Then the inclusion $(X \setminus Z, A \setminus Z) \to (X, A)$ induces isomorphisms $H_n(X \setminus Z, A \setminus Z) \to H_n(X, A)$ for all $n$. Equivalently, if $A, B \subseteq X$ and the interiors of $A$ and $B$ cover $X$, then the inclusion $(B, A \cap B) \to (X, A)$ induces isomorphisms on all $H_n$.
:::

This is the **excision theorem** (@fig:exc-excision). The two forms are the same with $B = X \setminus Z$. The interior of $X \setminus Z$ is the complement of the closure of $Z$, so the interiors of $A$ and $B$ cover $X$ exactly when the closure of $Z$ lies in the interior of $A$. Also $A \cap B = A \setminus Z$. The proof is at the end of the subsection on small chains.

::: figure fig:exc-excision {fig=g5-exc-excision width=0.7}
Excision. The space $X$ is the large region, the subspace $A$ is the shaded region, and $Z$ is the dark set inside it. The closure of $Z$ lies in the interior of $A$, so $Z$ can be cut out of both $X$ and $A$ without a change in the relative homology.
:::

## Barycentric subdivision

A *simplex* $[v_0, \dots, v_n]$ in $\mathbb{R}^N$ is the convex hull of $n + 1$ points that are affinely independent. Its *barycenter* is $b = \frac{1}{n + 1} (v_0 + \dots + v_n)$, and its faces are the simplices spanned by nonempty subsets of the vertices.

::: definition def:exc-subdivision (Barycentric subdivision) {lean="none: Mathlib has no barycentric subdivision of singular chains"}
The **barycentric subdivision** of a simplex $\Delta = [v_0, \dots, v_n]$ is the set of the simplices $[b(F_0), b(F_1), \dots, b(F_k)]$, where $F_0 \subsetneq F_1 \subsetneq \dots \subsetneq F_k$ is a chain of faces of $\Delta$ and $b(F)$ is the barycenter of $F$. The barycentric subdivision of a simplicial complex is the union of those of its simplices.
:::

The $n$-simplices of the subdivision of $\Delta$ are the chains with $F_n = \Delta$ and $F_i$ of dimension $i$, so there are $(n + 1)!$ of them, one for each order of the vertices. They cover $\Delta$, and two of them meet in a common face. The subdivision of a triangle has $7$ vertices, $12$ edges and $6$ triangles, and the second subdivision has $25$, $60$ and $36$ (@fig:exc-subdivision). The barycenter of $\Delta$ is the vertex $b(\Delta)$ of each $n$-simplex. The other vertices of such a simplex span an $(n - 1)$-simplex of the subdivision of a face. So the subdivision of $\Delta$ is the cone from $b$ on the subdivision of its boundary.

::: figure fig:exc-subdivision {fig=g5-exc-subdivision width=0.95}
The barycentric subdivisions of a triangle at levels $1$, $2$ and $3$. Level $1$ has $7$ vertices, $12$ edges and $6$ triangles, level $2$ has $25$, $60$ and $36$, and level $3$ has $121$, $336$ and $216$. Each count gives $V - E + F = 1$. The triangles get thinner, but each diameter is at most $\frac{2}{3}$ of the one before.
:::

::: lemma lem:exc-diameter (Small simplices) {lean="none: the statement uses barycentric subdivision, which Mathlib does not have"}
Each simplex of the barycentric subdivision of an $n$-simplex $\Delta$ has diameter at most $\frac{n}{n + 1}$ times the diameter of $\Delta$.
:::

::: proof
For a point $x$, the distance from $x$ to a point of a simplex is a convex function, so it is largest at a vertex. So the diameter of a simplex is the largest distance between two of its vertices. Two vertices of a simplex of the subdivision are barycenters $b(F)$ and $b(G)$ with $F \subseteq G$, and $b(F)$ lies in $G$. So $|b(G) - b(F)| \le |b(G) - v|$ for some vertex $v$ of $G$. If $G$ has the $m + 1$ vertices $w_0 = v, w_1, \dots, w_m$, then
$$ |b(G) - v| = \Big| \frac{1}{m + 1} \sum_{i = 1}^{m} (w_i - v) \Big| \le \frac{m}{m + 1} \operatorname{diam} G \le \frac{n}{n + 1} \operatorname{diam} \Delta . $$
:::

After $m$ subdivisions, the simplices have diameter at most $(\frac{n}{n + 1})^m \operatorname{diam} \Delta$, which tends to $0$.

## Small chains

Let $\mathcal{U}$ be a family of subspaces of $X$ whose interiors cover $X$. Let $C_n^{\mathcal{U}}(X)$ be the subgroup of $C_n(X)$ spanned by the singular simplices whose image lies in a set of $\mathcal{U}$. The boundary keeps these chains small, so they form a subcomplex, with homology $H_n^{\mathcal{U}}(X)$. Subdivision cuts a simplex into small simplices (@fig:exc-small-simplices).

::: proposition prop:exc-small-chains (Small chains suffice) {lean="none: the proof needs barycentric subdivision, which Mathlib does not have"}
The inclusion $\iota \colon C_\bullet^{\mathcal{U}}(X) \to C_\bullet(X)$ induces isomorphisms $H_n^{\mathcal{U}}(X) \to H_n(X)$. There are a chain map $\rho \colon C_\bullet(X) \to C_\bullet^{\mathcal{U}}(X)$ and maps $D \colon C_n(X) \to C_{n+1}(X)$ with $\rho \iota = \mathrm{id}$ and $\partial D + D \partial = \mathrm{id} - \iota \rho$. Both $\rho$ and $D$ send the chains of each subspace of $X$ into chains of that subspace.
:::

::: proof
The plan has three steps: subdivide linear simplices, carry the subdivision to singular simplices, and subdivide each simplex until its pieces are small.

1. Let $Y \subseteq \mathbb{R}^N$ be convex. A singular simplex $\lambda \colon \Delta^n \to Y$ is *linear* if $\lambda(\sum t_i e_i) = \sum t_i w_i$ for points $w_i$, and we write $\lambda = [w_0, \dots, w_n]$. The linear chains form a subcomplex, which we augment by $\mathbb{Z}$ in degree $-1$, generated by $[\varnothing]$ with $\partial [w_0] = [\varnothing]$. For $b \in Y$ the cone $b [w_0, \dots, w_n] = [b, w_0, \dots, w_n]$, extended linearly with $b [\varnothing] = [b]$, satisfies $\partial (b \alpha) = \alpha - b \, \partial \alpha$. Let $b_\lambda$ be the image of the barycenter of $\Delta^n$. Define $\operatorname{Sd}$ and $T$ on linear chains by induction on $n$:
$$ \operatorname{Sd} [\varnothing] = [\varnothing], \quad \operatorname{Sd} \lambda = b_\lambda (\operatorname{Sd} \partial \lambda), \qquad T [\varnothing] = 0, \quad T \lambda = b_\lambda (\lambda - T \partial \lambda) . $$
For the identity of $\Delta^n$, $\operatorname{Sd}$ gives the $n$-simplices of the barycentric subdivision with signs. By induction, $\partial \operatorname{Sd} \lambda = \operatorname{Sd} \partial \lambda - b_\lambda (\operatorname{Sd} \partial \partial \lambda) = \operatorname{Sd} \partial \lambda$. Also $\partial (\lambda - T \partial \lambda) = \operatorname{Sd} \partial \lambda$ by induction, so $\partial T \lambda = \lambda - T \partial \lambda - \operatorname{Sd} \lambda$. Thus $\partial T + T \partial = \mathrm{id} - \operatorname{Sd}$.
2. For a singular simplex $\sigma \colon \Delta^n \to X$, let $\operatorname{Sd} \sigma = \sigma_\# \operatorname{Sd}(\mathrm{id}_{\Delta^n})$ and $T \sigma = \sigma_\# T(\mathrm{id}_{\Delta^n})$. A linear map carries barycenters to barycenters, so these formulas agree with step 1 on linear simplices, and they commute with $f_\#$ for each map $f$. Hence $\partial \operatorname{Sd} = \operatorname{Sd} \partial$ and $\partial T + T \partial = \mathrm{id} - \operatorname{Sd}$ on $C_\bullet(X)$. The simplices of $\operatorname{Sd}^m \sigma$ and of $T \sigma$ have their images in that of $\sigma$. Let $D_m = \sum_{0 \le i < m} T \operatorname{Sd}^i$. Then $\partial D_m + D_m \partial = \sum_{i < m} (\operatorname{Sd}^i - \operatorname{Sd}^{i+1}) = \mathrm{id} - \operatorname{Sd}^m$.
3. Let $\sigma \colon \Delta^n \to X$. The sets $\sigma^{-1}(\operatorname{int} U)$, $U \in \mathcal{U}$, are an open cover of $\Delta^n$, which has a Lebesgue number (@thm:cpt-lebesgue-number). By @lem:exc-diameter, there is a least $m(\sigma)$ such that $\sigma$ maps each simplex of the subdivision of $\Delta^n$ of level $m(\sigma)$ into a set of $\mathcal{U}$. Then $\operatorname{Sd}^m \sigma$ lies in $C^{\mathcal{U}}_n(X)$ for $m \ge m(\sigma)$. The subdivision of a face is a face of the subdivision, so $m(\tau) \le m(\sigma)$ for each face $\tau$ of $\sigma$. Let $D \sigma = D_{m(\sigma)} \sigma$ and $\rho = \mathrm{id} - \partial D - D \partial$. Then $\rho$ is a chain map, and
$$ \rho \sigma = \operatorname{Sd}^{m(\sigma)} \sigma + D_{m(\sigma)} \partial \sigma - D \partial \sigma . $$
For each face $\tau$ in $\partial \sigma$, the term $D_{m(\sigma)} \tau - D_{m(\tau)} \tau$ is the sum of the $T \operatorname{Sd}^i \tau$ with $m(\tau) \le i < m(\sigma)$. These are small, since $\operatorname{Sd}^i \tau$ is small and $T$ keeps images. So $\rho \sigma$ is small. If $\sigma$ is small, then $m(\sigma) = 0$ and $m(\tau) = 0$ for its faces, so $\rho \sigma = \sigma$.

So $\rho \iota = \mathrm{id}$, and $\iota \rho$ is chain homotopic to $\mathrm{id}$. By @prop:shom-chain-homotopy, $\iota_*$ and $\rho_*$ are inverse isomorphisms. All the chains built from $\sigma$ have their simplices inside the image of $\sigma$, which gives the last claim.
:::

::: figure fig:exc-small-simplices {fig=g5-exc-small-simplices width=0.9}
Small chains. (a) A singular $2$-simplex whose image meets both sets $U$ and $V$ of an open cover. (b) After two barycentric subdivisions, each small triangle lies in $U$ or in $V$. The chain $\operatorname{Sd}^2 \sigma$ is a sum of these small triangles with signs.
:::

::: proof
Of @thm:exc-excision. Use the second form, and let $\mathcal{U} = \{ A, B \}$. Then $C^{\mathcal{U}}_n(X) = C_n(A) + C_n(B)$. The inclusion induces an isomorphism
$$ C_n(B) / C_n(A \cap B) \to (C_n(A) + C_n(B)) / C_n(A) , $$
since both groups are free on the simplices that lie in $B$ but not in $A$. So $H_n(B, A \cap B)$ is the homology of $C^{\mathcal{U}}_\bullet(X) / C_\bullet(A)$. It remains to see that the inclusion of $C^{\mathcal{U}}_\bullet(X) / C_\bullet(A)$ into $C_\bullet(X) / C_\bullet(A)$ induces isomorphisms. The inclusions map the short exact sequence $0 \to C_\bullet(A) \to C^{\mathcal{U}}_\bullet(X) \to C^{\mathcal{U}}_\bullet(X) / C_\bullet(A) \to 0$ to the sequence of the pair $(X, A)$. By part 2 of @thm:exc-long-exact, we get a map of long exact sequences. On $H_n(A)$ it is the identity, and on $H^{\mathcal{U}}_n(X)$ it is an isomorphism by @prop:exc-small-chains. The five lemma (@prop:exc-five-lemma) gives the rest.
:::

## Good pairs

::: definition def:exc-good-pair (Good pair)
A pair $(X, A)$ is a **good pair** if $A$ is a nonempty closed subspace of $X$ and a deformation retract of a closed set $V$ whose interior contains $A$.
:::

::: lean def:exc-good-pair
:::

For example, $(D^n, S^{n-1})$ is a good pair, with $V = \{ x : \frac{1}{2} \le |x| \le 1 \}$. A point $x$ with a closed neighbourhood homeomorphic to a closed disc gives a good pair $(X, \{ x \})$.

::: proposition prop:exc-good-pair-quotient (Good pairs and quotients) {lean="none: the statement uses relative homology, which Mathlib does not have"}
For a good pair $(X, A)$, the quotient map $q \colon (X, A) \to (X / A, A / A)$ induces isomorphisms $H_n(X, A) \to H_n(X / A, A / A) \cong \tilde{H}_n(X / A)$ for all $n$.
:::

::: proof
Write $\bar{Y}$ for the image $q(Y)$ of a set $Y$, so $\bar{A}$ is a point. The maps induced by inclusions and by $q$ form a commutative diagram:
$$ \begin{array}{ccccc} H_n(X, A) & \to & H_n(X, V) & \leftarrow & H_n(X \setminus A, V \setminus A) \\ \downarrow & & \downarrow & & \downarrow \\ H_n(\bar{X}, \bar{A}) & \to & H_n(\bar{X}, \bar{V}) & \leftarrow & H_n(\bar{X} \setminus \bar{A}, \bar{V} \setminus \bar{A}) \end{array} $$
The inclusion $A \to V$ is a homotopy equivalence, so $H_n(V, A) = 0$ by case 2 of Section 7.2. Then the sequence of the triple $(X, V, A)$ shows that the upper left map is an isomorphism. The set $V$ is closed and saturated, so $q$ restricts to a quotient map $V \to \bar{V}$. The deformation retraction of $V$ fixes $A$, so it passes to $\bar{V}$ by @cor:htpy-quotient-homotopy, and the lower left map is an isomorphism too. The two maps on the right are isomorphisms by excision, of $A$ and of $\bar{A}$. Last, $q$ is a homeomorphism from the open saturated set $X \setminus A$ onto $\bar{X} \setminus \bar{A}$, so the right vertical map is an isomorphism. Hence so is the left one. Finally $H_n(\bar{X}, \bar{A}) \cong \tilde{H}_n(\bar{X})$ by case 1 of Section 7.2.
:::

## Simplicial and singular homology

Section 6.7 stated that simplicial and singular homology agree, in @thm:shom-simplicial-singular. The first step of the proof is the pair of a simplex and its boundary. Let $\mathrm{id}_k$ be the identity map of $\Delta^k$, a singular $k$-simplex. It is a relative cycle of $(\Delta^k, \partial \Delta^k)$.

::: lemma lem:exc-simplex-pair (A simplex and its boundary) {lean="none: the statement uses relative homology, which Mathlib does not have"}
The group $H_n(\Delta^k, \partial \Delta^k)$ is infinite cyclic, generated by $[\mathrm{id}_k]$, for $n = k$, and it is $0$ for $n \ne k$.
:::

::: proof
Induction on $k$. For $k = 0$ the pair is a point and the empty set, so this is @thm:shom-point. For $k = 1$ it is $(I, \partial I)$, case 3 of the list after @prop:exc-pair-sequence. Let $k \ge 2$. Let $F$ be the face of $\Delta^k$ opposite $e_0$, and let $\Lambda$ be the union of the other faces. The sets $\Delta^k$ and $\Lambda$ are star-shaped about $e_0$, so they are contractible and $H_n(\Delta^k, \Lambda) = 0$. The sequence of the triple $(\Delta^k, \partial \Delta^k, \Lambda)$ then gives an isomorphism $\partial \colon H_n(\Delta^k, \partial \Delta^k) \to H_{n-1}(\partial \Delta^k, \Lambda)$.

The inclusion $(F, \partial F) \to (\partial \Delta^k, \Lambda)$ is a map of good pairs, with radial projection from the barycenter of $F$ as the deformation retraction. It induces a homeomorphism $F / \partial F \to \partial \Delta^k / \Lambda$, a continuous bijection from a compact space onto a Hausdorff one. So it induces isomorphisms on homology, by @prop:exc-good-pair-quotient. Last, $(F, \partial F)$ is $(\Delta^{k-1}, \partial \Delta^{k-1})$ by a linear map, and this gives the groups.

For the generator, $\partial \, \mathrm{id}_k$ is the sum of the faces of $\Delta^k$ with signs, and all of them but $F$ lie in $\Lambda$. So $\partial [\mathrm{id}_k]$ is the class of $F$, which is the image of $[\mathrm{id}_{k-1}]$.
:::

We now prove @thm:shom-simplicial-singular. Let $X$ be a Delta complex, and let $X^k$ be the union of the simplices of dimension at most $k$ in $|X|$. It is the $k$-skeleton of the CW complex $|X|$, and it is the space of the Delta complex of the simplices of dimension at most $k$.

::: proof (Proof of @thm:shom-simplicial-singular)
First, $(X^k, X^{k-1})$ is a good pair for $k \ge 1$. Remove from $X^k$ a small open ball about the barycenter of each $k$-simplex. Radial projection from the barycenters deformation retracts the rest onto $X^{k-1}$. It is continuous by @cor:htpy-quotient-homotopy, since it fixes the boundary of each simplex. The characteristic maps give a map of pairs $\Phi$ from the disjoint union of the pairs $(\Delta^k_x, \partial \Delta^k_x)$, one for each $x \in X_k$, to $(X^k, X^{k-1})$.

Both quotients are the disjoint union of the $\Delta^k_x$ with all the boundaries collapsed to one point. So $\Phi_*$ is an isomorphism by @prop:exc-good-pair-quotient. The singular chains of a disjoint union are the direct sum of those of the pieces, since $\Delta^n$ is connected. By @lem:exc-simplex-pair, $H_n(X^k, X^{k-1})$ is free on the classes $[\sigma_x]$ for $x \in X_k$ when $n = k$, and it is $0$ for $n \ne k$. The simplicial chain complex of the pair is free on $X_k$ in degree $k$ and $0$ elsewhere. So $\theta_*$ sends a basis to a basis, and it is an isomorphism on these pairs.

Second, $\theta_*$ is an isomorphism on each $X^k$, by induction on $k$. On $X^0$, a discrete set of points, both homologies are free on the points in degree $0$ and $0$ elsewhere (@thm:shom-h0, @thm:shom-point). The map $\theta$ commutes with the inclusions and the quotient maps. By part 2 of @thm:exc-long-exact it maps the sequence of the pair $(X^k, X^{k-1})$ for simplicial homology to that for singular homology. In
$$ H_{n+1}(X^k, X^{k-1}) \to H_n(X^{k-1}) \to H_n(X^k) \to H_n(X^k, X^{k-1}) \to H_{n-1}(X^{k-1}) , $$
the four outer maps are isomorphisms, so the middle one is an isomorphism by @prop:exc-five-lemma.

Third, let $X$ have any dimension. For $k > n + 1$, the sequences of the pairs $(X^k, X^{k-1})$ show that $H_n(X^{n+1}) \to H_n(X^k)$ is an isomorphism, for both theories. A singular chain is a finite sum of simplices with compact images, so it lies in some skeleton $X^k$ by @thm:cw-compact-finite. So each class of $H_n(|X|)$ comes from some $H_n(X^k)$, and a cycle of $X^{n+1}$ that bounds in $|X|$ bounds in some $X^k$. Hence $H_n(X^{n+1}) \to H_n(|X|)$ is an isomorphism. The same holds for simplicial chains, and $\theta_*$ commutes with these maps.
:::

A subcomplex $A$ of a Delta complex $X$ is a family of subsets $A_n \subseteq X_n$ that the face maps send into each other. Its space $|A|$ is a closed subspace of $|X|$, a union of closed cells. The simplicial chains of $A$ form a subcomplex of those of $X$, and the quotient gives the simplicial homology $H^\Delta_n(X, A)$ of the pair.

::: proposition prop:exc-simplicial-singular (The comparison for pairs) {lean="none: the statement uses relative homology, which Mathlib does not have"}
Let $A$ be a subcomplex of a Delta complex $X$. Then $\theta$ induces isomorphisms $H^\Delta_n(X, A) \to H_n(|X|, |A|)$ for all $n$. These commute with the maps of the sequences of the pair.
:::

::: proof
The map $\theta$ sends simplicial chains of $A$ to singular chains of $|A|$. So it maps the short exact sequence of the simplicial chains of the pair to the singular one, and part 2 of @thm:exc-long-exact maps the long exact sequences. In each block of five terms, the maps on the homology of $A$ and of $X$ are isomorphisms by @thm:shom-simplicial-singular. So the map on the middle term $H_n(X, A)$ is an isomorphism by @prop:exc-five-lemma.
:::

So the Betti numbers of a finite Delta complex, computed from its boundary matrices in Chapter 6, are the ranks of its singular homology groups. They depend only on the space, and not on the Delta complex.

::: check chk:exc-excision
1. Let $X = S^1$, $A$ the closed upper half circle and $Z$ the north pole. Does @thm:exc-excision apply? What is $(X \setminus Z, A \setminus Z)$?
2. How many simplices of dimension $3$ has the barycentric subdivision of a tetrahedron?
3. Is $(\mathbb{R}, \mathbb{Q})$ a good pair?
:::
