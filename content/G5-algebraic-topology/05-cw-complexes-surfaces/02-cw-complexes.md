---
title: CW complexes
---

The torus and the spheres of @sec:cw-examples were built in stages: first points, then $1$-cells, then $2$-cells. This section makes the stages into a definition. It then gives the projective spaces a structure with one cell in each dimension, and builds two spaces with cells in all dimensions.

## The definition

::: definition def:cw-complex (CW complex)
A **CW complex** is a space $X$ with a sequence of subspaces $X^0 \subseteq X^1 \subseteq X^2 \subseteq \cdots$, which satisfies three conditions.

1. $X^0$ is a discrete space.
2. For each $n \ge 1$, the space $X^n$ comes from $X^{n-1}$ by attaching $n$-cells $D^n_\alpha$, for $\alpha$ in a set $J_n$, along maps $\varphi_\alpha \colon S^{n-1} \to X^{n-1}$.
3. $X$ is the union of the $X^n$, and a set $F \subseteq X$ is closed exactly when $F \cap X^n$ is closed in $X^n$ for each $n$.

The space $X^n$ is the **$n$-skeleton** of $X$. If $X = X^n$ for some $n$, the smallest such $n$ is the *dimension* of $X$. The complex is *finite* if it has finitely many cells in all.
:::

::: lean def:cw-complex
:::

The topology of condition 3 is the *weak topology* of the skeleta. If $X = X^n$, then condition 3 holds for free, since $F \cap X^n = F$. So the condition matters only when $X$ has cells of every dimension.

To build a CW complex, we choose the sets $J_n$ and the maps $\varphi_\alpha$ one dimension at a time, and then give the union the weak topology. The torus of @sec:cw-examples has $J_0$, $J_1$ and $J_2$ with $1$, $2$ and $1$ elements. The sphere $S^n$ has two structures: one $0$-cell and one $n$-cell, or two cells in each dimension up to $n$. A topological graph (@def:svk-graph) is a CW complex of dimension at most $1$.

::: definition def:cw-characteristic-map (Characteristic and attaching maps)
Let $X$ be a CW complex, and let $\alpha \in J_n$. The **characteristic map** $\Phi_\alpha \colon D^n \to X$ of the cell $\alpha$ is the map $D^n_\alpha \to X^n$ of the attachment, followed by the inclusion of $X^n$ in $X$. Its restriction to $S^{n-1}$ is the map $\varphi_\alpha \colon S^{n-1} \to X^{n-1}$, the **attaching map** of the cell. The image $e_\alpha = \Phi_\alpha(\operatorname{int} D^n)$ is the *open cell*, and $\Phi_\alpha(D^n)$ is the *closed cell*. For a $0$-cell $x \in X^0$, the open cell, the closed cell and the image of $\Phi_x \colon D^0 \to X$ are the point $x$.
:::

::: lean def:cw-characteristic-map
:::

By @lem:cw-attach, the map $\Phi_\alpha$ sends $\operatorname{int} D^n$ homeomorphically onto $e_\alpha$, and $e_\alpha$ is open in $X^n$. But $e_\alpha$ need not be open in $X$, since cells of higher dimension attach to it. For example, the $1$-cell $a$ of the torus is not open in $T^2$, since each disc around a point of $a$ meets the $2$-cell. The closed cell is the image of a compact set, so it is compact (@thm:tcpt-image). By continuity it lies in the closure of $e_\alpha$.

::: lemma lem:cw-topology (The topology of a CW complex) {lean="none: this library has parts 2 and 3 in another form, but not part 1"}
Let $X$ be a CW complex.

1. Each skeleton $X^n$ is a closed subset of $X$, and the topology of $X^n$ is its subspace topology.
2. $X$ is the disjoint union of its open cells, of all dimensions.
3. A set $F \subseteq X$ is closed exactly when $\Phi_\alpha^{-1}(F)$ is closed in $D^n$ for each cell $\alpha$, of each dimension $n$. So $X$ has the final topology of its characteristic maps (@def:tmap-final), and a map $f$ from $X$ to a space is continuous exactly when each $f \Phi_\alpha$ is continuous.
:::

::: proof
For part 1, @lem:cw-attach says that $X^{m-1}$ is a closed subspace of $X^m$. By induction, $X^n$ is a closed subspace of $X^m$ for $n \le m$. Let $C \subseteq X^n$ be closed in $X^n$. For $m \le n$, the set $C \cap X^m$ is closed in the subspace $X^m$ of $X^n$. For $m > n$, the set $C$ is closed in $X^n$, which is closed in $X^m$, so $C$ is closed in $X^m$. By condition 3 of @def:cw-complex, $C$ is closed in $X$. With $C = X^n$ this shows that $X^n$ is closed in $X$. Conversely, if $F$ is closed in $X$, then $F \cap X^n$ is closed in $X^n$ by condition 3. So the closed sets of $X^n$ are the traces of the closed sets of $X$.

For part 2, let $x \in X$, and let $n$ be the smallest number with $x \in X^n$. If $n = 0$, then $x$ is a $0$-cell. If $n \ge 1$, then $x \in X^n \setminus X^{n-1}$. By part 2 of @lem:cw-attach this set is the disjoint union of the open $n$-cells. So each point lies in exactly one open cell.

For part 3, if $F$ is closed, then each $\Phi_\alpha^{-1}(F)$ is closed, since $\Phi_\alpha$ is continuous. Conversely, let all these preimages be closed. We show by induction on $n$ that $F \cap X^n$ is closed in $X^n$. For $n = 0$ this holds, since $X^0$ is discrete. For $n \ge 1$, part 3 of @lem:cw-attach says that $F \cap X^n$ is closed when $F \cap X^{n-1}$ is closed in $X^{n-1}$ and each $\Phi_\alpha^{-1}(F)$ with $\alpha \in J_n$ is closed in $D^n$. Both hold, by the induction and by the hypothesis. So $F$ is closed by condition 3. The last claim is @thm:tmap-final-universal.
:::

Part 3 is the form of the topology that we use most. A map out of a CW complex can be built one cell at a time, and it is continuous when it is continuous on each closed ball $D^n_\alpha$. The same holds for a homotopy $H \colon X \times I \to Z$. By part 3, the map from the disjoint union of the balls $D^n_\alpha$ onto $X$ is a quotient map. So by @lem:htpy-quotient-product, $H$ is continuous exactly when each map $H \circ (\Phi_\alpha \times \mathrm{id})$ on $D^n_\alpha \times I$ is continuous.

@fig:cw-skeleta shows the skeleta of a second structure on the torus. Give each factor circle two $0$-cells and two $1$-cells, as in @sec:cw-examples. The products of cells are $4$ points, $2 \cdot 2 + 2 \cdot 2 = 8$ open intervals and $4$ open squares. The alternating count is $4 - 8 + 4 = 0$, the same as for the structure with $1$, $2$ and $1$ cells.

::: figure fig:cw-skeleta {fig=g5-cw-skeleta width=0.95}
A finer structure on the torus, the product of two circles with two $0$-cells and two $1$-cells each. The square stands for the torus, and opposite sides are glued. (a) The $0$-skeleton, with $4$ points. (b) The $1$-skeleton, with $8$ edges. (c) The torus, with $4$ squares as $2$-cells.
:::

## Subcomplexes

::: definition def:cw-subcomplex (Subcomplex)
A **subcomplex** of a CW complex $X$ is a closed subset $A \subseteq X$ that is a union of open cells of $X$. The pair $(X, A)$ is then a *CW pair*.
:::

::: lean def:cw-subcomplex
:::

Each skeleton $X^n$ is a subcomplex, by @lem:cw-topology. In the structure on $S^n$ with two cells in each dimension, each $S^k$ with $k \le n$ is a subcomplex. A vertex together with one open edge of a graph is not a subcomplex, since it is not closed: the other end of the edge lies in its closure.

Let $A$ be a subcomplex and let $e_\alpha \subseteq A$ be an open $n$-cell. The closed cell $\Phi_\alpha(D^n)$ lies in the closure of $e_\alpha$, which lies in $A$ since $A$ is closed. In particular the attaching map $\varphi_\alpha$ takes its values in $A^{n-1} = A \cap X^{n-1}$. So the cells of $A$ are attached to cells of $A$. The next result says that $A$ is a CW complex in its own right.

::: proposition prop:cw-subcomplex-complex (A subcomplex is a CW complex)
Let $A$ be a subcomplex of a CW complex $X$, and let $A^n = A \cap X^n$. Then $A$ with the skeleta $A^n$, the cells of $X$ that lie in $A$, and their attaching maps, is a CW complex. Its topology as a complex is the subspace topology from $X$.
:::

::: proof
The set $A^0$ is discrete as a subset of $X^0$. Let $n \ge 1$, and let $J'_n \subseteq J_n$ be the set of $n$-cells in $A$. The quotient map $q \colon X^{n-1} \sqcup \bigsqcup_{J_n} D^n_\alpha \to X^n$ sends $A^{n-1} \sqcup \bigsqcup_{J'_n} D^n_\alpha$ onto $A^n$, by the last paragraph. On this subset it glues exactly the points that the attachment of the cells $J'_n$ to $A^{n-1}$ glues. It remains to compare the topologies. Let $F \subseteq A^n$ meet $A^{n-1}$ and each $D^n_\alpha$ with $\alpha \in J'_n$ in closed sets. By induction on $n$, the set $A^{n-1}$ carries the subspace topology and is closed in $X^{n-1}$, so $F \cap A^{n-1}$ is closed in $X^{n-1}$. For $\beta \in J_n \setminus J'_n$, the open cell $e_\beta$ misses $A$. So the preimage of $F$ in $D^n_\beta$ lies in $S^{n-1}$, where it is $\varphi_\beta^{-1}(F \cap A^{n-1})$, a closed set. By part 3 of @lem:cw-attach, $F$ is closed in $X^n$. Hence $A^n$ is the adjunction space, with the subspace topology, and it is closed in $X^n$.

For the weak topology, let $F \subseteq A$ meet each $A^n$ in a closed set of $A^n$. Since $A^n$ is closed in $X^n$, the set $F \cap X^n = F \cap A^n$ is closed in $X^n$. So $F$ is closed in $X$.
:::

::: lean prop:cw-subcomplex-complex
:::

## Projective spaces

G1 defined the real projective space $\mathbb{R}P^n$ as the orbit space $S^n / \{ \pm 1 \}$, the space of lines through the origin of $\mathbb{R}^{n+1}$. We write $[x]$ for the class of a unit vector $x$, so $[x] = [-x]$. The map $\mathbb{R}^n \to \mathbb{R}^{n+1}$, $x \mapsto (x, 0)$, sends $S^{n-1}$ into $S^n$ and induces a map $\mathbb{R}P^{n-1} \to \mathbb{R}P^n$. It is injective, and we treat $\mathbb{R}P^{n-1}$ as a subset of $\mathbb{R}P^n$. Two facts make the spaces fit @lem:cw-recognize. The space $\mathbb{R}P^n$ is compact, as the image of $S^n$. It is also Hausdorff. The map $[x] \mapsto x x^{\mathsf{T}}$ to the symmetric matrices is continuous, by @thm:spq-quotient-universal. It is injective: if $x x^{\mathsf{T}} = y y^{\mathsf{T}}$, apply both sides to $x$ to get $x = (y^{\mathsf{T}} x) \, y$, so $y = \pm x$. A space with a continuous injection into a Hausdorff space is Hausdorff.

The **complex projective space** $\mathbb{C}P^n$ is the space of complex lines through the origin of $\mathbb{C}^{n+1}$. It is the orbit space of the unit sphere $S^{2n+1} \subseteq \mathbb{C}^{n+1}$ under the circle group, where $\lambda \in S^1$ acts by $z \mapsto \lambda z$. We write $[z]$ for the class of $z$, so $[z] = [\lambda z]$ for $|\lambda| = 1$. The same arguments show that $\mathbb{C}P^n$ is compact and Hausdorff: if $z z^* = w w^*$ for the conjugate transpose $w^*$, then $z = (w^* z) \, w$ with $|w^* z| = 1$. Again $\mathbb{C}P^{n-1} \subseteq \mathbb{C}P^n$ by $[z] \mapsto [z, 0]$. The space $\mathbb{C}P^0$ is one point.

::: proposition prop:cw-projective (Projective spaces) {lean="none: Mathlib has no CW structure on the projective spaces"}
1. $\mathbb{R}P^n$ is a CW complex with one cell in each dimension $0, 1, \ldots, n$. Its $k$-skeleton is $\mathbb{R}P^k$, and the attaching map of the $k$-cell is the quotient map $S^{k-1} \to \mathbb{R}P^{k-1}$.
2. $\mathbb{C}P^n$ is a CW complex with one cell in each dimension $0, 2, \ldots, 2n$. Its $2k$-skeleton is $\mathbb{C}P^k$, and the attaching map of the $2k$-cell is the quotient map $S^{2k-1} \to \mathbb{C}P^{k-1}$.
:::

::: proof
For part 1, by induction on $n$ it is enough to show that $\mathbb{R}P^n$ comes from $\mathbb{R}P^{n-1}$ by attaching one $n$-cell along the quotient map $\pi \colon S^{n-1} \to \mathbb{R}P^{n-1}$. Define $g$ on $\mathbb{R}P^{n-1} \sqcup D^n$ by the inclusion on $\mathbb{R}P^{n-1}$, and by
$$ g(x) = \bigl[ x, \sqrt{1 - |x|^2} \, \bigr] \qquad (x \in D^n) . $$
It is continuous, since $x \mapsto (x, \sqrt{1 - |x|^2})$ maps $D^n$ onto the closed upper hemisphere of $S^n$. Each line through the origin meets the closed upper hemisphere, so $g$ is onto. A point $[y, t]$ with $t \neq 0$ has exactly one representative with $t > 0$, so $g$ is injective on $\operatorname{int} D^n$, with an image disjoint from $\mathbb{R}P^{n-1}$. For $x \in S^{n-1}$ we get $g(x) = [x, 0] = \pi(x)$, which is the gluing of the attachment. So $g$ glues exactly the points that the attachment glues, and @lem:cw-recognize gives the claim.

For part 2, let $D^{2n}$ be the unit ball of $\mathbb{C}^n = \mathbb{R}^{2n}$, and define $g(z) = [z, \sqrt{1 - |z|^2}]$ on it, and the inclusion on $\mathbb{C}P^{n-1}$. A point $[w, s]$ with $s \neq 0$ has exactly one representative with $s$ real and positive: multiply by $\lambda = |s|/s$. The points with $s = 0$ form $\mathbb{C}P^{n-1}$. The rest of the proof of part 1 goes through word for word.
:::

For $n = 2$ the attaching map $S^1 \to \mathbb{R}P^1$ glues $x$ to $-x$. Under the homeomorphism $\mathbb{R}P^1 \cong S^1$ of G1, it is the map $z \mapsto z^2$ in complex notation. So $\mathbb{R}P^2$ is the disc with antipodal boundary points glued, the square $a b a b$ of @sec:svk-surfaces and the polygon $a a$ of @fig:cw-rp2. In the same way $\mathbb{C}P^1$ is a point with one $2$-cell attached, so $\mathbb{C}P^1 \cong S^2$ by @ex:cw-sphere-one-cell.

::: figure fig:cw-rp2 {fig=g5-cw-rp2 width=0.85}
The projective plane $\mathbb{R}P^2$ as a CW complex. (a) The disc $D^2$, with each boundary point $x$ glued to $-x$. The two halves of the boundary both read the letter $a$, so the word is $a a$. (b) The cells: one point $v$, one $1$-cell $a$ whose closure is the circle $\mathbb{R}P^1$, and one $2$-cell attached along the loop $a a$.
:::

The lens spaces of Chapter 4 also have one cell in each dimension, but their attaching maps are not quotient maps [@hatcher2002, Example 2.43]. Let $n \ge 2$, $m \ge 2$, $\zeta = e^{2 \pi i / m}$, and let $r_1, \ldots, r_n$ be integers prime to $m$. Let $L$ be the orbit space of the action $k \cdot z = (\zeta^{k r_1} z_1, \ldots, \zeta^{k r_n} z_n)$ on $S^{2n-1} \subseteq \mathbb{C}^n$ of @exr:covr-lens-higher, with the orbit map $\pi$. For $n = 2$, $r_1 = 1$ and $r_2 = r$ this is the lens space $L(m, r)$ of @eq:covr-lens-action. For $m = 2$ it is $\mathbb{R}P^{2n-1}$. For $k \le n$ we view $S^{2k-1}$ as the set of the points of $S^{2n-1}$ with $z_j = 0$ for $j > k$.

::: proposition prop:cw-lens (Cells of a lens space) {lean="none: Mathlib has no lens spaces"}
The space $L$ is a CW complex with one cell in each dimension $0, 1, \ldots, 2n - 1$. For $1 \le k \le n$ the following hold.

1. The $(2k-1)$-skeleton is $\pi(S^{2k-1})$.
2. The $(2k-2)$-cell has the characteristic map $\Phi_k(x) = \pi(x, \sqrt{1 - |x|^2})$ on the ball $D^{2k-2}$ of $\mathbb{C}^{k-1}$. Its attaching map is the orbit map $S^{2k-3} \to \pi(S^{2k-3})$.
3. Choose $b$ with $b r_k \equiv -1 \pmod m$, and let $\rho(x) = (\zeta^{b r_1} x_1, \ldots, \zeta^{b r_{k-1}} x_{k-1})$. The $(2k-1)$-cell is attached by $\Phi_k(x)$ at the points $(x, u)$ of $S^{2k-2} \subseteq \mathbb{C}^{k-1} \times \mathbb{R}$ with $u \le 0$, and by $\Phi_k(\rho(x))$ at the points with $u \ge 0$.
:::

::: proof
The action is by unitary maps, so it keeps distances. First, $L$ is Hausdorff. Let $\pi(y) \neq \pi(y')$. The two orbits are finite and disjoint. Let $\varepsilon$ be less than half the least distance between them, and let $U$ and $U'$ be the unions of the open $\varepsilon$-balls about the points of the two orbits. These sets are open, disjoint and invariant, so $\pi(U)$ and $\pi(U')$ are disjoint open sets that separate the two points. Each set $\pi(S^j)$ is compact, as the image of a compact set.

Let $H_k$ be the set of the points of $S^{2k-1}$ with $z_k$ real and $z_k \ge 0$, so that $\pi(H_k) = \Phi_k(D^{2k-2})$. Multiplying by $\zeta^{j r_k}$ for $j = 0, \ldots, m - 1$ rotates $z_k$ through all $m$-th roots of unity, since $r_k$ is prime to $m$. So each orbit of a point with $z_k \neq 0$ has exactly one point with $0 \le \arg z_k < 2 \pi / m$. We show by induction that $\pi(H_k)$ comes from $\pi(S^{2k-3})$ by attaching the $(2k-2)$-cell, and that $\pi(S^{2k-1})$ comes from $\pi(H_k)$ by attaching the $(2k-1)$-cell. For $k = 1$ the set $\pi(H_1)$ is the point $\pi(1, 0, \ldots, 0)$. Each step uses @lem:cw-recognize, since all these spaces are compact Hausdorff.

The map $\Phi_k$ maps $D^{2k-2}$ onto $\pi(H_k)$. For $|x| < 1$ the coordinate $z_k$ of $(x, \sqrt{1 - |x|^2})$ is positive, so the orbit has no other point of $H_k$ and no point of $S^{2k-3}$. For $|x| = 1$ we get $\pi(x, 0)$. So $\Phi_k$ glues exactly as the attaching map of part 2.

For the odd cell, write $t = \sqrt{1 - |x|^2}$ for $(x, u) \in D^{2k-1}$, so that $|u| \le t$. Let
$$ h(x, u) = \bigl( x, \ t \, e^{\pi i (1 + u / t) / m} \bigr) \quad (t > 0) , \qquad h(x, u) = (x, 0) \quad (t = 0) . $$
It is continuous, since $|h(x, u) - (x, 0)| = t$, and it maps into $S^{2k-1}$. As $u$ runs from $-t$ to $t$, the argument of $z_k$ runs from $0$ to $2 \pi / m$. The map $\pi h$ sends the interior of $D^{2k-1}$ injectively onto the orbits with $0 < \arg z_k < 2 \pi / m$, which miss $\pi(H_k)$. With the orbits in $\pi(H_k)$ this is all of $\pi(S^{2k-1})$. At $u = -t$ we get $\pi h(x, u) = \Phi_k(x)$. At $u = t$ the point $h(x, u) = (x, t \zeta)$ has the same orbit as $b \cdot (x, t \zeta) = (\rho(x), t)$, so $\pi h(x, u) = \Phi_k(\rho(x))$. These are the gluings of part 3. The induction ends with $\pi(S^{2n-1}) = L$.
:::

For $k = 2$ the $2$-cell is attached along the orbit map $S^1 \to S^1 / (\mathbb{Z}/m)$. After the homeomorphism $z \mapsto z^m$ of $S^1 / (\mathbb{Z}/m)$ with $S^1$, this loop runs $m$ times round the circle. So the $2$-skeleton is the space of @ex:svk-cyclic with the loop $z \mapsto z^m$. Then @thm:cw-two-skeleton gives $\pi_1(L) \cong \mathbb{Z}/m$ again, as in @prop:covr-lens.

## Complexes of infinite dimension

The spheres sit inside each other: $S^n \subseteq S^{n+1}$ is the set where the last coordinate is $0$. In the structure with two cells in each dimension, $S^{n+1}$ comes from $S^n$ by attaching two $(n+1)$-cells, the hemispheres. Their union, with the weak topology of condition 3 of @def:cw-complex, is the CW complex $S^\infty$. As a set, $S^\infty$ is the set of real sequences $(x_1, x_2, \ldots)$ with only finitely many nonzero terms and $\sum x_i^2 = 1$. A set is closed when it meets each $S^n$ in a closed set.

In the same way, $\mathbb{R}P^{n+1}$ comes from $\mathbb{R}P^n$ by attaching one cell, by @prop:cw-projective. Their union, with the weak topology, is the CW complex $\mathbb{R}P^\infty$, with one cell in each dimension. The map $x \mapsto -x$ of $S^\infty$ swaps the two cells of each dimension, and $\mathbb{R}P^\infty$ is the quotient of $S^\infty$ by it, also as a space. Indeed, in both topologies a set $F$ is closed exactly when each $F \cap \mathbb{R}P^n$ has a closed preimage in $S^n$, since $\mathbb{R}P^n = S^n / \{ \pm 1 \}$. The complex projective spaces give $\mathbb{C}P^\infty$, with one cell in each even dimension. We show in @sec:cw-properties that $S^\infty$ is contractible, although no sphere $S^n$ is.

::: check chk:cw-complexes
1. Give $S^1$ the structure with three $0$-cells and three $1$-cells. List all its subcomplexes that are connected.
2. Why is the open cell $e$ of $\mathbb{R}P^1$ not a subcomplex of $\mathbb{R}P^2$, and what is the smallest subcomplex that contains it?
3. Which point of $\mathbb{R}P^2$ is $g(\frac12, 0)$ in the proof of @prop:cw-projective, as a line in $\mathbb{R}^3$?
:::
