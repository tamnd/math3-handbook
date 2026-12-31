---
title: Manifolds are bases
---

Chapters 2 to 5 prove their theorems for bases, the spaces of @def:clsp-base. This section shows that each smooth manifold is a base. The main step is a cell structure on each open set of $\mathbb{R}^N$, built from cubes. At the end we compare continuous and smooth bundles over a manifold.

## Dyadic cubes

For an integer $j$ let $s = 2^{-j}$. A *dyadic interval* of side $s$ is an interval $[m s, (m + 1) s]$ with $m \in \mathbb{Z}$. A *dyadic cube* of side $s$ is a product $Q = I_1 \times \dots \times I_N$ of dyadic intervals of side $s$. Its diameter is $s \sqrt{N}$. An *open face* of $Q = \prod_i [a_i, a_i + s]$ is a product $F = F_1 \times \dots \times F_N$ in which each factor $F_i$ is $\{ a_i \}$, $\{ a_i + s \}$ or the open interval $(a_i, a_i + s)$. Its dimension is the number of open intervals among the factors, and its closure $\overline{F}$ is a closed face of $Q$. Each point of $Q$ lies in exactly one open face of $Q$, and the open face of dimension $N$ is the interior of $Q$. We say that $F$ has *level* $s$. Each factor of a face of level $s$ is a point of $s \mathbb{Z}$ or an open interval $(m s, (m + 1) s)$.

::: lemma lem:clsp-dyadic (Dyadic cubes and faces are nested) {lean="none: Mathlib has Int.floor, but not this statement"}

1. Let $Q$ and $Q'$ be dyadic cubes of sides $s \leq t$ whose interiors meet. Then $Q \subseteq Q'$.
2. Let $F$ and $G$ be open faces of levels $s$ and $t$ that meet. Then $F \subseteq G$ or $G \subseteq F$. If $F \subsetneq G$, then $s < t$.
:::

::: proof
*Part 1.* Let $s \leq t$, two powers of $2$. Each multiple of $t$ is a multiple of $s$, so no multiple of $t$ lies strictly between $m s$ and $(m + 1) s$. So $[m s, (m + 1) s]$ lies in one dyadic interval of side $t$, and it meets each other one in at most one point. Apply this to each coordinate.

*Part 2.* First let $X$ and $Y$ be factors of levels $s$ and $t$ with $X \subsetneq Y$. Then $Y$ is an open interval of length $t$. Suppose that $s \geq t$. If $X$ is a point, it lies in $s \mathbb{Z} \subseteq t \mathbb{Z}$, so it is not strictly inside $Y$. If $X$ is an open interval, its length $s \geq t$ forces $X = Y$. Both cases are impossible, so $s < t$.

Two factors that meet are nested. Two points that meet are equal, a point that meets an open interval lies in it, and two open intervals that meet are nested by part 1. So $F_i$ and $G_i$ are nested for each $i$. If $F_i \subsetneq G_i$ for one $i$ and $G_j \subsetneq F_j$ for one $j$, then $s < t$ and $t < s$. So $F \subseteq G$ or $G \subseteq F$, and $F \subsetneq G$ gives $s < t$.
:::

Now fix an open set $U \subseteq \mathbb{R}^N$, and let $d(Y, Z)$ be the distance between two sets, with $d(Y, \varnothing) = \infty$. A dyadic cube $Q$ of side $s$ is *small* if $s \leq 1$ and $s \sqrt{N} \leq d(Q, \mathbb{R}^N \setminus U)$. A small cube lies in $U$, since its distance to the complement is positive. A dyadic cube in a small cube is small. Let $\mathcal{Q}$ be the set of the small cubes that lie in no larger small cube.

::: lemma lem:clsp-cube-cover (A cover by cubes) {lean="none: Mathlib has Metric.infDist, but not this statement"}

1. Each small cube lies in a cube of $\mathcal{Q}$.
2. The cubes of $\mathcal{Q}$ cover $U$, and two different cubes of $\mathcal{Q}$ have disjoint interiors.
3. Each point of $U$ has a neighbourhood that meets only finitely many cubes of $\mathcal{Q}$.
:::

::: proof
*Part 1.* Let $D$ be small. The dyadic cubes of side at most $1$ that contain $D$ form a finite chain $D = C_0 \subseteq C_1 \subseteq \dots \subseteq C_m$, by part 1 of @lem:clsp-dyadic, with the side doubling at each step. If $C_l$ is small, then so is each $C_i$ with $i \leq l$. Let $C_l$ be the last small cube of the chain. A small cube that contains $C_l$ contains $D$, so it is in the chain. So $C_l \in \mathcal{Q}$.

*Part 2.* Let $x \in U$ and $\delta = d(x, \mathbb{R}^N \setminus U)$. Choose $s \leq 1$ with $2 s \sqrt{N} \leq \delta$, and a dyadic cube $D$ of side $s$ that contains $x$. Each point of $D$ has distance at most $s \sqrt{N}$ from $x$, so $d(D, \mathbb{R}^N \setminus U) \geq \delta - s \sqrt{N} \geq s \sqrt{N}$. So $D$ is small, and part 1 gives a cube of $\mathcal{Q}$ that contains $x$. If the interiors of two cubes of $\mathcal{Q}$ meet, then one lies in the other by @lem:clsp-dyadic, and they are equal by the choice of $\mathcal{Q}$.

*Part 3.* If $U = \mathbb{R}^N$, each dyadic cube of side $1$ is small, and $\mathcal{Q}$ is the set of these unit cubes. Otherwise let $x \in U$, $\delta = d(x, \mathbb{R}^N \setminus U)$ and $r = \delta / 4$. Let $Q \in \mathcal{Q}$ meet the ball $B(x, r)$, and let $s < 1$ be its side. The dyadic cube $P$ of side $2 s$ that contains $Q$ is not small. It contains a point $y$ with $|y - x| < r$, so $d(P, \mathbb{R}^N \setminus U) \geq \delta - r - 2 s \sqrt{N}$. Since $P$ is not small, $2 s \sqrt{N} > 3 r - 2 s \sqrt{N}$, that is $s > 3 r / (4 \sqrt{N})$. So each cube of $\mathcal{Q}$ that meets $B(x, r)$ has a side of at least $s_0 = \min(1, 3 r / (4 \sqrt{N}))$, and it lies in the ball $B(x, r + \sqrt{N})$. These cubes have disjoint interiors and each has volume at least $s_0^N$, so there are finitely many of them.
:::

Let $\mathcal{F}$ be the set of the open faces of the cubes of $\mathcal{Q}$. A *cell* of $U$ is a face $F \in \mathcal{F}$ such that no $G \in \mathcal{F}$ satisfies $G \subsetneq F$. In words, a cell contains no smaller face of the family.

::: example ex:clsp-unit-interval (The open interval and the half plane)
Let $N = 1$ and $U = (0, 1)$. The interval $[a, a + s]$ is small when $s \leq a$ and $s \leq 1 - a - s$. The maximal ones are $[2^{-j-1}, 2^{-j}]$ and $[1 - 2^{-j}, 1 - 2^{-j-1}]$ for $j \geq 1$. For example $[1/4, 1/2]$ is small, and the larger interval $[0, 1/2]$ contains $0$. The cover accumulates at both ends of $U$. Two neighbours share an end point, so no face lies strictly inside another face. The cells are the points $2^{-j}$ and $1 - 2^{-j}$ for $j \geq 1$, and the open intervals between them.

Now let $N = 2$ and let $U$ be the upper half plane $y > 0$. Picture the plane with its squares. The unit squares above the line $y = 2$ are small. Between the lines $y = 1$ and $y = 2$ the cover has squares of side $1/2$, between $y = 1/2$ and $y = 1$ squares of side $1/4$, and so on towards the axis. Along the line $y = 1$ the bottom edge $(0, 1/2) \times \{ 1 \}$ of a large square contains the vertex $(1/4, 1)$ of two small squares. So this edge is no cell. It falls into the two cells $(0, 1/4) \times \{ 1 \}$ and $(1/4, 1/2) \times \{ 1 \}$ and the cell $\{ (1/4, 1) \}$. The interiors of the squares are the cells of dimension $2$.
:::

## The cell structure

::: proposition prop:clsp-bases (Manifolds are bases) {lean="none: Mathlib has smooth manifolds and TopCat, but no CW complexes as spaces with cells"}

1. Each open set $U \subseteq \mathbb{R}^N$ is a CW complex. Its cells are the cells above, and the closed cells are cubes of dimension at most $N$.
2. Each smooth manifold without boundary is a base.
:::

::: proof
*Step 1.* Let $F$ be an open face of $Q \in \mathcal{Q}$, of side $s$. Let one point $p \in F$ lie in a cube $Q' \in \mathcal{Q}$ of side $s' < s$. We show that each point of $F$ lies in a cube of $\mathcal{Q}$ of side less than $s$. By part 1 of @lem:clsp-dyadic, $Q'$ lies in a dyadic cube $C$ of side $s$. Both $C$ and $Q$ contain $p$. In each coordinate where $F_i$ is an open interval, $p_i$ lies inside it, so $C_i = \overline{F_i}$. Where $F_i$ is a point, this point is $p_i$, and $p_i \in C_i$. So $\overline{F} \subseteq C$.

The cube $C$ is not small. Otherwise part 1 of @lem:clsp-cube-cover gives $M \in \mathcal{Q}$ with $Q' \subseteq C \subseteq M$ and $Q' \neq M$, and this is against part 2 of that lemma. Now let $y \in C \cap U$. The cube $C$ is the union of its dyadic subcubes of each smaller side. So the proof of part 2 of the lemma gives a small dyadic cube $D$ with $y \in D \subseteq C$. Let $M \in \mathcal{Q}$ contain $D$. The interiors of $M$ and $C$ meet, so they are nested. If $C \subseteq M$, then $C$ is small, which is false. So $M \subsetneq C$, and the side of $M$ is less than $s$. Since $F \subseteq Q \subseteq U$ and $F \subseteq C$, this holds for each $y \in F$.

*Step 2: the cells cover $U$, and two different cells are disjoint.* Let $x \in U$. By @lem:clsp-cube-cover, finitely many cubes of $\mathcal{Q}$ contain $x$, at least one. Choose one, $Q$, of the smallest side $s$, and let $F$ be the open face of $Q$ that contains $x$. Suppose that some $G \in \mathcal{F}$, a face of $Q' \in \mathcal{Q}$, satisfies $G \subsetneq F$. By part 2 of @lem:clsp-dyadic the side of $Q'$ is less than $s$, and $Q'$ contains the points of $G \subseteq F$. Step 1 then gives a cube of $\mathcal{Q}$ of side less than $s$ that contains $x$, which is false. So $F$ is a cell. If two cells meet, they are nested by @lem:clsp-dyadic. A cell contains no smaller face, so they are equal.

*Step 3: the closure of a cell is a finite union of cells.* Let $F$ be a cell, an open face of $Q \in \mathcal{Q}$. The closed face $\overline{F}$ is the union of the open faces $G$ of $Q$ that lie in it. Let $y \in G$, and let $H$ be the cell that contains $y$. The faces $G$ and $H$ meet, so they are nested. If $G \subsetneq H$, then $H$ contains a smaller face of the family, and it is no cell. So $H \subseteq G$, and $G$ is a union of cells. The compact set $\overline{F}$ meets only finitely many cubes of $\mathcal{Q}$, by part 3 of @lem:clsp-cube-cover, and so only finitely many cells. A cell $H$ in $\overline{F} \setminus F$ lies in a face $G \neq F$ of $\overline{F}$, and $\dim H \leq \dim G < \dim F$.

*Step 4: the CW structure.* Let $X^n$ be the union of the cells of dimension at most $n$. Each closure $\overline{F}$ of a cell of dimension $n$ is a closed cube of dimension $n$. So there is a homeomorphism $\Phi_F \colon D^n \to \overline{F}$ that maps $S^{n-1}$ onto $\overline{F} \setminus F$, which lies in $X^{n-1}$ by Step 3. Each closed cell lies in a cube of $\mathcal{Q}$, and each cube has finitely many faces. So the closed cells form a locally finite family of closed sets. A set $A \subseteq U$ that meets each closed cell in a closed set is then a locally finite union of closed sets, so it is closed. In particular each $X^n$ is closed, and $X^0$ is discrete.

Let $\Pi \colon X^{n-1} \sqcup \coprod_F D^n \to X^n$ be the inclusion on $X^{n-1}$ and $\Phi_F$ on the disc of $F$. It is continuous and onto. By Step 2 it is injective on the open discs, and it sends a point $z \in S^{n-1}$ of the disc of $F$ to $\Phi_F(z) \in X^{n-1}$. Let $A \subseteq X^n$ have a closed preimage. Then $A \cap \overline{F} = \Phi_F(\Phi_F^{-1}(A))$ is compact for each cell of dimension $n$, and $A \cap \overline{F}$ is closed for the cells in $X^{n-1}$. So $A$ is closed, and $\Pi$ is a quotient map. Hence $X^n$ comes from $X^{n-1}$ by attaching the $n$-cells along the maps $\Phi_F|_{S^{n-1}}$. With $U = X^N$ and the closed sets above, all three conditions of @def:cw-complex hold.

*Part 2.* Let $M$ be a smooth manifold without boundary, of dimension $n$. It is Hausdorff. Let $(U_\alpha)$ be an open cover. @thm:pou-partition-exists gives a smooth partition of unity $(\psi_\alpha)$ subordinate to it. The sets $\{ \psi_\alpha > 0 \}$ cover $M$, each lies in $U_\alpha$, and they form a locally finite family. So $M$ is paracompact.

By @thm:msrd-whitney, $M$ is diffeomorphic to a submanifold $S \subseteq \mathbb{R}^N$, $N = 2n + 1$, that is a closed subset. By @thm:tubn-tubular, for $S$ in the manifold $\mathbb{R}^N$ and with $W = \mathbb{R}^N$, there is a tube $e \colon \nu_S \to \mathbb{R}^N$, a diffeomorphism onto an open set $U$ with $e(z, \mathbf{0}) = z$. Let $r_t(e(z, v)) = e(z, (1 - t) v)$ for $t \in I$. These maps form a homotopy of maps $U \to U$ from the identity to a map $r_1$ onto $S$, and $r_1$ is the identity on $S$. So the inclusion $S \to U$ is a homotopy equivalence, with the inverse $r_1$. By part 1, $U$ is a CW complex, so $M$ is homotopy equivalent to a CW complex. If $M$ is empty, then $U$ is empty. If $n = 0$, then $U$ is a union of disjoint open intervals. Neither case needs a change.
:::

The proof gives an infinite complex for each nonempty $M$, also for a compact one, since the cubes become small near the boundary of $U$. This is no problem: a base needs only the homotopy type of a CW complex.

::: example ex:clsp-punctured-plane (The circle and the punctured plane)
Let $S = S^1 \subseteq \mathbb{R}^2$. Its normal bundle is the set of the pairs $(z, t z)$ with $t \in \mathbb{R}$. The map $e(z, t z) = e^t z$ is a tube onto $U = \mathbb{R}^2 \setminus \{ \mathbf{0} \}$. So $S^1$ and the punctured plane are homotopy equivalent, as the proof says. The cubes of $U$ shrink towards the origin, so $U$ has infinitely many cells. The circle itself has the small structure with one point and one open arc. By part 3 of @cor:clsp-homotopy-equivalence and Section 1.6, each of $S^1$ and $U$ has exactly two real bundles of each rank $k \geq 1$, up to isomorphism. So $[S^1, BO(k)]$ has two elements, by @thm:clsp-classification.
:::

## Smooth bundles

G4 works with smooth bundles over manifolds, and this chapter with continuous ones. The next proposition compares the two. For $\mathbb{F} = \mathbb{C}$ a smooth complex bundle is a smooth bundle with local trivializations that are complex linear on the fibres. Let $H$ be the real vector space of the self-adjoint $N \times N$ matrices over $\mathbb{F}$. Part 1 of @prop:clsp-tautological identifies $\operatorname{Gr}_k(\mathbb{F}^N)$ with the closed set $\mathcal{P} = \{ P \in H : P^2 = P, \ \operatorname{tr} P = k \}$ of the projections of rank $k$.

::: proposition prop:clsp-smooth (Smooth and continuous bundles) {lean="none: Mathlib has smooth vector bundles, but no Grassmannian with its tautological bundle"}
Let $M$ be a smooth manifold without boundary.

1. The set $\mathcal{P}$ is a submanifold of $H$, and $\gamma_k(\mathbb{F}^N)$ is a smooth bundle over it.
2. If $M$ is compact, each bundle over $M$ is isomorphic to a smooth bundle.
3. If two smooth bundles over $M$ are isomorphic, there is a smooth isomorphism between them.
:::

::: proof
*Part 1.* Fix $P_0 \in \mathcal{P}$ with the plane $Q_0$, and let $V$ be the space of the linear maps $L \colon Q_0 \to Q_0^\perp$. For $L \in V$ let $A = \iota + L \colon Q_0 \to \mathbb{F}^N$, where $\iota$ is the inclusion. The image of $A$ is the graph of $L$, a plane of dimension $k$. Since $L$ maps into $Q_0^\perp$, we get $A^* A = I + L^* L$, an invertible map of $Q_0$. So
$$ j(L) = A (A^* A)^{-1} A^* $$
is the projection onto the graph of $L$, and $j \colon V \to H$ is smooth. Let $O$ be the open set of the $P \in H$ for which $B(P) = P_0 P \iota \colon Q_0 \to Q_0$ is invertible, and let $\varphi(P) = (I - P_0) P \iota B(P)^{-1}$ on $O$. This map $O \to V$ is smooth, by Cramer's rule.

For $u \in Q_0$ we have $A^* u = u$, since $\langle u, v + L v \rangle = \langle u, v \rangle$ for $v \in Q_0$. Also $P_0 A = I$ on $Q_0$. So $B(j(L)) = (I + L^* L)^{-1}$, and $j(L) \in O$. Then $\varphi(j(L)) = (I - P_0) A = L$. Conversely, let $P \in \mathcal{P} \cap O$. For $u \in Q_0$ put $w = B(P) u$. Then $P u = w + \varphi(P) w$. As $u$ runs through $Q_0$, so does $w$. So the graph of $\varphi(P)$ lies in the image of $P$, and both have dimension $k$. Hence $P = j(\varphi(P))$.

So $\varphi$ maps the open set $\mathcal{P} \cap O$ of $\mathcal{P}$ homeomorphically onto $V$, with the inverse $j$. The maps $\varphi$ for all $P_0$ are charts of $\mathcal{P}$, and their transition maps $\varphi' \circ j$ are smooth. In each chart the inclusion $\mathcal{P} \to H$ is $j$, and $j$ is an immersion, since $\varphi \circ j = \mathrm{id}$. So $\mathcal{P}$ is an embedded submanifold of $H$ (@def:sie-embedded-submanifold), of dimension $d k (N - k)$ with $d = \dim_{\mathbb{R}} \mathbb{F}$, and it is a closed subset.

For the bundle, the maps $(P, v) \mapsto (\varphi(P), B(P)^{-1} P_0 v)$ send the part of $\gamma_k(\mathbb{F}^N)$ over $\mathcal{P} \cap O$ bijectively onto $V \times Q_0$. The inverse is $(L, u) \mapsto (j(L), j(L) u)$, since $P_0 P u = B(P) u$ for $u \in Q_0$. The transition maps are smooth again. So these maps are charts of the total space, and the maps $(P, v) \mapsto (P, B(P)^{-1} P_0 v)$ are local trivializations, linear on the fibres. They are diffeomorphisms onto $(\mathcal{P} \cap O) \times Q_0$, and $Q_0 \cong \mathbb{F}^k$ by a basis.

*Part 2.* Let $E$ be a bundle over the compact manifold $M$. By @cor:clsp-compact there is a map $f \colon M \to \mathcal{P}$ with $E \cong f^* \gamma_k(\mathbb{F}^N)$. The space $H$ is a real vector space, so we may view it as some $\mathbb{R}^K$. By part 1 and @thm:trnv-whitney-approximation, with $A$ empty and $\delta = 1$, $f$ is homotopic to a smooth map $g \colon M \to \mathcal{P}$. The bundle $g^* \gamma_k(\mathbb{F}^N)$ is smooth by @def:vbd-pullback, and $E \cong g^* \gamma_k(\mathbb{F}^N)$ by part 1 of @cor:clsp-homotopy-equivalence.

*Part 3.* Let $E$ and $E'$ be smooth bundles over $M$, and let $\phi \colon E \to E'$ be an isomorphism. The manifold $M$ is paracompact and Hausdorff by @prop:clsp-bases. So $E$ and $E'$ have continuous metrics by @prop:clsp-metric. Let $\lVert T \rVert$ be the operator norm of $T \colon E_y \to E'_y$. In local orthonormal frames a continuous section of $\operatorname{Hom}(E, E')$ is a continuous matrix, so its norm is a continuous function. Let $\varepsilon(y) = 1 / \lVert \phi(y)^{-1} \rVert$. If $\lVert T - \phi(y) \rVert < \varepsilon(y)$, then $T = \phi(y)(I + X)$ with $\lVert X \rVert < 1$. So $(I + X) u = 0$ gives $\lvert u \rvert = \lvert X u \rvert < \lvert u \rvert$ for $u \neq 0$, and $T$ is invertible.

For each $x \in M$ choose smooth local trivializations of $E$ and $E'$ over one neighbourhood of $x$. Let $\sigma_x$ be the bundle map that has the constant matrix of $\phi(x)$ in them. Let $V_x$ be the set of the points $y$ of this neighbourhood with $\lVert \sigma_x(y) - \phi(y) \rVert < \varepsilon(y)$, an open set that contains $x$. @thm:pou-partition-exists gives a smooth partition of unity $(\rho_x)$ subordinate to $(V_x)$. Each $\rho_x \sigma_x$ is $0$ outside the support of $\rho_x$, so it extends by $0$ to a smooth bundle map over $M$. The sum $\psi = \sum_x \rho_x \sigma_x$ is locally finite, so it is a smooth bundle map $E \to E'$. At each point $y$,
$$ \lVert \psi(y) - \phi(y) \rVert \leq \sum_x \rho_x(y) \, \lVert \sigma_x(y) - \phi(y) \rVert < \varepsilon(y) , $$
since only points $x$ with $y \in V_x$ count. So $\psi$ is invertible on each fibre, and it is a smooth isomorphism by @lem:vbd-fibrewise-iso.
:::

Part 2 is true for each manifold without boundary, also for a noncompact one, but we do not prove it here. Its proof needs a map into a finite Grassmannian, which takes more work. By parts 2 and 3, for a compact manifold the smooth bundles up to smooth isomorphism are the continuous bundles up to isomorphism. So @thm:clsp-classification also classifies the smooth bundles of G4 over a compact manifold.

::: check chk:clsp-bases

1. In @ex:clsp-unit-interval with $U = (0, 1)$, which cube of $\mathcal{Q}$ contains the point $3/8$? Which cells lie in this cube?
2. For $U = \mathbb{R}^N$, why does the definition of a small cube need the condition $s \leq 1$?
3. In the half plane of @ex:clsp-unit-interval, list the cells in the closure of the open square $(0, 1/2) \times (1, 3/2)$.
:::
