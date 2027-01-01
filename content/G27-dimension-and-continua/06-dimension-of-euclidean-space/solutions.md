---
title: Solutions
---

## Check yourself

::: answer chk:eucd-opening
1. The full segment $L = \{ \frac12 \} \times [0, 1]$ is a partition. Its complement is the union of $U = [0, \frac12) \times [0, 1]$ and $W = (\frac12, 1] \times [0, 1]$, which are open in $I^2$, disjoint, and hold the left side and the right side. The half segment $L' = \{ \frac12 \} \times [0, \frac12]$ is not one. Each point $(x, y) \notin L'$ is joined to the top side by the vertical segment up to $(x, 1)$, and this segment misses $L'$, since $y > \frac12$ when $x = \frac12$. The top side is connected, so $I^2 \setminus L'$ is connected, and it is not a union of two disjoint nonempty open sets.
2. Put $U_1 = [0, \frac13) \times [0, 1]$ and $W_1 = (\frac23, 1] \times [0, 1]$. They are open in $I^2$ and disjoint, $U_1$ holds the left side, $W_1$ holds the right side, and $U_1 \cup W_1 = I^2 \setminus L_1$.
3. If $\varnothing$ were a partition, then $I^2 = U \cup W$ with $U$ and $W$ open, disjoint and nonempty. This is impossible, because $I^2$ is convex and so connected.
:::

::: answer chk:eucd-faces
1. Here $d_1(x) = \lvert x - \frac13 \rvert$. For $x \le \frac13$ we get $f(x) = x + (\frac13 - x) = \frac13$, and for $x \ge \frac13$ we get $f(x) = x - (x - \frac13) = \frac13$. So $f$ is the constant map with the value $\frac13$, and its only fixed point is $\frac13 \in L_1$.
2. The segment $\sigma$ from a point $x \in U_i$ ends at a point of $B_i$. Since $B_i \subseteq W_i$, the segment meets both $U_i$ and $W_i$. So it must cross $L_i$, which gives the bound $d_i(x) \le 1 - x_i$.
3. Yes. The open disc misses $A_2$ and $B_2$. Let $U_2$ be the union of the strip and the disc, and let $W_2$ be the rest. These sets are open, disjoint, $A_2 \subseteq U_2$ and $B_2 \subseteq W_2$. The set $L_2$ does not change, so $L_1 \cap L_2$ does not change either. Only the map $f$ of the proof changes: it now pushes the points of the disc upwards.
:::

::: answer chk:eucd-fundamental
1. Here $x = (\frac12, 1)$, $s_2 = 0$ and $s_1(k) = \frac12 \varepsilon_2$. First $Z_2 = [0, 1] \cap \mathbb{Z} = \{ 0, 1 \}$. For $k_2 = 0$ we get $s_1 = 0$ and $Z_1 = [-\frac12, \frac12] \cap \mathbb{Z} = \{ 0 \}$. For $k_2 = 1$ we get $s_1 = \frac12$ and $Z_1 = [-1, 0] \cap \mathbb{Z} = \{ -1, 0 \}$. So the bricks are
$$ B_{(0, 0)} = [0, 1] \times [0, 1], \qquad B_{(-1, 1)} = [-\tfrac12, \tfrac12] \times [1, 2], \qquad B_{(0, 1)} = [\tfrac12, \tfrac32] \times [1, 2] . $$
2. The largest simplices are the edges, with $2$ vertices, so $\dim \lvert K \rvert = 1$ by the part on polyhedra.
3. The bound $\dim I^n \ge n$ uses @thm:eucd-faces, through @thm:covd-partitions. The bound $\dim I^n \le n$ uses a Lebesgue number, to put each small brick inside a member of the cover.
:::

::: answer chk:eucd-lebesgue
1. Let $\mathcal{F}$ be a finite closed cover of $I$ with the face condition, and suppose that its members are pairwise disjoint. The complement of a member is the union of the other members, a finite union of closed sets. So each member is open and closed. The interval $I$ is connected, so a nonempty member equals $I$. It meets $A_1 = \{ 0 \}$ and $B_1 = \{ 1 \}$, against the face condition.
2. By the formulas for $\Delta_0$, $t_0 = 1 / (1 + \frac23 + \frac12) = \frac{6}{13}$, $t_1 = \frac23 t_0 = \frac{4}{13}$ and $t_2 = \frac12 t_0 = \frac{3}{13}$. So $t = (\frac{6}{13}, \frac{4}{13}, \frac{3}{13})$. The point $(\frac13, \frac12)$ lies in $F_4 = K_0$ and in $F_1 \cup F_3 = K_1$, but not in $F_2 = K_2$. So $t \in C_0 \cap C_1$ and $t \notin C_2$.
3. Each rectangle meets both $A_1 = \{ x_1 = 0 \}$ and $B_1 = \{ x_1 = 1 \}$. So the face condition fails, and the theorem says nothing about this cover.
:::

::: answer chk:eucd-interior
1. It is the set $Z_1$ of the proof of @lem:eucd-irrational-points for $n = 3$. That proof gives $\operatorname{ind} Z_1 \le 0$, and $Z_1$ is not empty. So its dimension is $0$.
2. The push $f_k$ is defined on $\mathbb{R}^n \setminus \{ a_k \}$. So it is defined on $M_{k-1}$ only when $a_k \notin M_{k-1}$.
3. The set $M$ contains the open half-plane $\{ y > 0 \}$, so its interior is not empty, and $\dim M = 2$ by @prop:eucd-interior.
:::

::: answer chk:eucd-cantor-manifold
1. Both are Cantor-manifolds. For $n = 1$ the $1$-dimensional Cantor-manifolds are the $1$-dimensional continua. The circle is a continuum, and $\dim S^1 = 1$ by @thm:eucd-fundamental. The figure eight is compact and connected, since its two circles are connected and meet. It is a union of two closed sets of dimension $1$, so its dimension is $1$ by the sum theorem and @prop:covd-closed.
2. No. The compactum $X$ has $\dim X = 2$. Put $M_1 = I^2$ and let $M_2$ be the segment. They are closed and proper, and $M_1 \cap M_2 = \{ (1, 1) \}$ has dimension $0 = n - 2$. By @prop:eucd-cantor-unions, $X$ is not a Cantor-manifold.
3. In the chain step, where finitely many of the closed sets $C \setminus V$ already have an empty intersection (@thm:tcpt-fip). It enters also in @lem:eucd-glue, where $L \times I$ is a compactum for @prop:covd-product and @thm:covd-spheres, and where the compact set $B \times I$ has a positive distance from a closed set.
:::

::: answer chk:eucd-cuts
1. The $x$-axis separates $\mathbb{R}^2$ into the open half-planes $y > 0$ and $y < 0$. So it cuts $\mathbb{R}^2$, for example between $(0, 1)$ and $(0, -1)$. The set $\mathbb{Z}^2$ does not cut $\mathbb{R}^2$. Each of its points is open and closed in $\mathbb{Z}^2$, so $\operatorname{ind} \mathbb{Z}^2 = 0$, and @prop:eucd-plane-cuts applies with $G = \mathbb{R}^2$.
2. Step 1 joins two points of a disc that lie outside $M$. So we need the points $z_i$ outside $M$, to apply Step 1 in each disc $B_i$. The set $B_i \cap B_{i+1}$ is open and not empty, and $M$ has empty interior by @prop:eucd-interior. So $B_i \cap B_{i+1}$ has a point outside $M$.
3. Yes. Take the points $0$ and $w = (\sqrt{2}, 0)$, which lie outside $M$. Let $C$ be a continuum through them. The map $z \mapsto \lvert z \rvert$ sends $C$ onto a connected subset of $\mathbb{R}$ that contains $0$ and $\sqrt{2}$, so onto a set that contains $1$. So $C$ meets the circle of radius $1$, which lies in $M$. This does not contradict @prop:eucd-plane-cuts: the set $M$ is a countable union of closed circles, so $\operatorname{ind} M \le 1$ by @thm:indd-sum, and $\operatorname{ind} M = 1$ since $M$ contains a circle.
:::

::: answer chk:eucd-infinite
1. Yes, and its dimension is $5$. For each set $S \subseteq \mathbb{N}$ with five elements, let $E_S$ be the set of the points $s$ with $s_j = 0$ for $j \notin S$. It is closed in $Q$, and it is a copy of $I^5$. There are countably many sets $S$, and the sets $E_S$ cover the given set $Y$. So $Y$ is countable-dimensional, and $\operatorname{ind} Y \le 5$ by the sum theorem (@thm:indd-sum). Since $I_5 \subseteq Y$, @lem:indd-subspace gives $\operatorname{ind} Y = 5$.
2. The last step. The sets $L_i \cap Q_f$ have the finite intersection property, but $Q_f$ is not compact, so @thm:tcpt-fip does not apply. Indeed $c_n \to c$, and $c \notin Q_f$.
3. No. The map $t \mapsto (1, t_1, t_2, \dots)$ sends $Q$ onto $B_1$, and it halves all distances. So it is a homeomorphism of $Q$ onto $B_1$. If $A_1 \cup B_1$ were countable-dimensional, then so would be its subspace $B_1$, by part 2 of @lem:eucd-zero-pieces, and so would be $Q$. This contradicts @thm:eucd-hilbert-cube.
:::

::: answer chk:eucd-next
1. No. A copy $T'$ of the letter in $\mathbb{R}$ would be compact and connected, so it would be a segment $[a, b]$, as for the circle. A segment minus one point has at most two components. But the letter minus the common end point $p$ is the union of three disjoint connected sets, each open in the rest, so it has three components. A homeomorphism keeps the number of components of the complement of a point.
2. A subset of $\mathbb{R}^m$ has $\operatorname{ind} \le m$, by @lem:indd-subspace and @thm:eucd-fundamental. A copy of $X$ in $\mathbb{R}^m$ would have $\operatorname{ind} = \infty$, since $\operatorname{ind}$ is a topological property.
:::

## Exercises

::: solution exr:eucd-sphere
Let $\varphi \colon I^{n+1} \to D^{n+1}$ be the homeomorphism of @lem:eucd-cube-ball. It maps $\partial I^{n+1}$ onto $S^n$, so its restriction is a homeomorphism of $\partial I^{n+1}$ onto $S^n$.

The set $\partial I^{n+1}$ is the union of the $2n + 2$ faces $\{ x_i = 0 \}$ and $\{ x_i = 1 \}$. Each face is closed, and it is a copy of $I^n$ by the map that deletes the coordinate $x_i$. So each face has dimension $n$ by @thm:eucd-fundamental. The set $\partial I^{n+1}$ is metric, so it is normal, and the countable sum theorem (@thm:covd-countable-sum) gives $\dim \partial I^{n+1} \le n$. A face is closed in $\partial I^{n+1}$, so @prop:covd-closed gives $\dim \partial I^{n+1} \ge n$. Hence $\dim S^n = \dim \partial I^{n+1} = n$.
:::

::: solution exr:eucd-open-sets
Let $x \in U$. The set $U$ contains a ball $B(x, \rho)$, and so a closed cube $C$ about $x$, a copy of $I^n$. By @lem:indd-subspace and @thm:eucd-fundamental,
$$ n = \operatorname{ind} C \le \operatorname{ind} U \le \operatorname{ind} \mathbb{R}^n = n . $$
So $\operatorname{ind} U = n$, and in the same way $\operatorname{ind} V = m$. A homeomorphism carries the open sets and the boundaries of one space to those of the other, so homeomorphic spaces have the same small inductive dimension. Since $n \ne m$, the sets $U$ and $V$ are not homeomorphic.
:::

::: solution exr:eucd-no-interior
1. By @prop:eucd-interior, $\dim F = n$ only when $F$ has interior points, and $\dim F \le n$ always. So $\dim F \le n - 1$. The proof does not use that $F$ is closed.
2. Let $W \subseteq \overline{U} \setminus U$ be open in $\mathbb{R}^n$, and suppose that $W \ne \varnothing$. Take $w \in W$. Since $w \in \overline{U}$, the open set $W$ about $w$ meets $U$. But $W \cap U = \varnothing$. So the boundary has empty interior, and its dimension is at most $n - 1$ by part 1.
3. For $n \ge 2$, take the hyperplane $F = \mathbb{R}^{n-1} \times \{ 0 \}$. It is closed, and it contains no ball. It is a copy of $\mathbb{R}^{n-1}$, so $\dim F = n - 1$ by @thm:eucd-fundamental. For $n = 1$, take a point, of dimension $0$.
:::

::: solution exr:eucd-book
*A book.* Let $\theta_j = 2 \pi j / k$ for $j = 1, \dots, k$, and let
$$ P_j = \{ (s, \, r \cos \theta_j, \, r \sin \theta_j) : s, r \in I \} . $$
The map $(s, r) \mapsto (s, r \cos \theta_j, r \sin \theta_j)$ is continuous and injective on the compact set $I^2$, so $P_j$ is a copy of $I^2$ (@thm:tcpt-homeomorphism). Let $E = I \times \{ 0 \} \times \{ 0 \}$, the image of the side $r = 0$. A common point of $P_j$ and $P_l$ has $r \cos \theta_j = r' \cos \theta_l$ and $r \sin \theta_j = r' \sin \theta_l$. The norms give $r = r'$. If $r > 0$, then $\theta_j = \theta_l$, so $j = l$. So $P_j \cap P_l = E$ for $j \ne l$.

*Dimension.* The book $X$ is compact. It is a union of $k$ closed copies of $I^2$, so $\dim X \le 2$ by @thm:covd-countable-sum, and $\dim X \ge 2$ by @prop:covd-closed.

*No splitting.* Suppose that $X = M_1 \cup M_2$ with $M_1$ and $M_2$ closed and proper and $\dim (M_1 \cap M_2) \le 0$. Fix a page $P_j$. It is the union of the closed sets $P_j \cap M_1$ and $P_j \cap M_2$. Their intersection is closed in $M_1 \cap M_2$, so its dimension is at most $0$ by @prop:covd-closed. The page is a Cantor-manifold, by @prop:eucd-cube-cantor. By @prop:eucd-cantor-unions, one of the two sets is not proper, so $P_j \subseteq M_1$ or $P_j \subseteq M_2$.

Since $M_1 \ne X$, some page $P_b$ does not lie in $M_1$, so $P_b \subseteq M_2$. In the same way some page $P_a$ does not lie in $M_2$, so $P_a \subseteq M_1$. Then $a \ne b$, and $E = P_a \cap P_b \subseteq M_1 \cap M_2$. The segment $E$ is closed and has dimension $1$, so $\dim (M_1 \cap M_2) \ge 1$ by @prop:covd-closed. This contradiction and @prop:eucd-cantor-unions show that $X$ is a $2$-dimensional Cantor-manifold.
:::

::: solution exr:eucd-avoid
1. The set $M$ is a separable metric space, and $n - 1 \ge 0$. By part 2 of @thm:indd-decomposition, $M = Z_1 \cup \dots \cup Z_n$ with $\operatorname{ind} Z_i \le 0$. By @lem:indd-subspace each $Z_i$, as a subspace of $I^n$, has $\operatorname{ind} Z_i \le 0$. By @lem:indd-separation in the separable metric space $I^n$, there is a partition $L_i$ between $A_i$ and $B_i$ with $L_i \cap Z_i = \varnothing$. Each point of $M$ lies in some $Z_i$, so it is not on $L_i$. Hence $L_1 \cap \dots \cap L_n \cap M = \varnothing$.
2. If $\operatorname{ind} I^n \le n - 1$, part 1 applies to $M = I^n$. It gives partitions $L_i$ with $L_1 \cap \dots \cap L_n = \varnothing$, against @thm:eucd-faces. So $\operatorname{ind} I^n \ge n$.
3. The set $R$ of these points is the union of the sets $\{ x \in I^n : x_i = q \}$ for $i = 1, \dots, n$ and rational $q \in I$. They are countably many and closed. Each is a copy of $I^{n-1}$, or a point when $n = 1$, so each has $\operatorname{ind} \le n - 1$. By the sum theorem (@thm:indd-sum), $\operatorname{ind} R \le n - 1$. Part 1 then gives partitions between the opposite faces whose common points all have only irrational coordinates.
:::

::: solution exr:eucd-open-covers
Let $(U_1, \dots, U_k)$ be a finite open cover of $I^n$ by sets of diameter less than $1$. The cube is metric, so it is normal (@thm:sax-metric-normal). By @lem:ury-shrinking there is an open cover $(V_1, \dots, V_k)$ with $\overline{V_i} \subseteq U_i$; this is the step from part 2 to part 3 in the proof of @lem:covd-shrink-order. The closed sets $F_i = \overline{V_i}$ cover $I^n$. Each has diameter at most $\operatorname{diam} U_i < 1$. A point in $r$ of the sets $F_i$ lies in the same $r$ sets $U_i$, so the order of $(U_i)$ is at least the order of $(F_i)$. By @cor:eucd-small-covers, the order of $(F_i)$ is at least $n$.
:::

::: solution exr:eucd-skeleton
1. The faces of $\Delta^m$ with at most $n + 1$ vertices form a finite simplicial complex $K$, and $\lvert K \rvert$ is the $n$-skeleton. Its largest simplices have $n + 1$ vertices, since $n \le m$. By the part on polyhedra of @thm:eucd-fundamental, $\dim \lvert K \rvert = n$.
2. The map $t \mapsto (t_1, \dots, t_m)$ is an affine bijection of $H$ onto $\mathbb{R}^m$, with the inverse $u \mapsto (1 - u_1 - \dots - u_m, u_1, \dots, u_m)$. So it is a homeomorphism, and it carries open sets of $H$ to open sets of $\mathbb{R}^m$. If the skeleton had an interior point in $H$, its image would have an interior point in $\mathbb{R}^m$, and its dimension would be $m$ by @prop:eucd-interior. But its dimension is $n < m$.
:::

::: solution exr:eucd-brick-order
Take $x = 0$. Then $Z_i(\tau) = [- s_i(\tau) - 1, - s_i(\tau)] \cap \mathbb{Z}$. Let $o$ be the tail of zeros. For it, $s_i(o) = 0$ and $Z_i(o) = \{ -1, 0 \}$. So by induction from $i = n$ down, the tail of zeros lies in each $T_{i+1}$, and it branches. The proof of @lem:eucd-bricks shows that at most one tail of $T_{i+1}$ branches. So exactly one tail branches, and each other tail has exactly one extension. Distinct tails have distinct extensions, so $\lvert T_i \rvert = \lvert T_{i+1} \rvert + 1$. With $\lvert T_{n+1} \rvert = 1$ we get $\lvert T_1 \rvert = n + 1$. So the origin lies in exactly $n + 1$ bricks, and the brick cover has order exactly $n$.

For $n = 2$, the set $Z_2 = \{ -1, 0 \}$. For $k_2 = 0$ we get $s_1 = 0$ and $Z_1 = \{ -1, 0 \}$. For $k_2 = -1$ the parity is $1$, so $s_1 = \frac12$ and $Z_1 = [-\frac32, -\frac12] \cap \mathbb{Z} = \{ -1 \}$. The bricks are
$$ B_{(-1, 0)} = [-1, 0] \times [0, 1], \qquad B_{(0, 0)} = [0, 1] \times [0, 1], \qquad B_{(-1, -1)} = [-\tfrac12, \tfrac12] \times [-1, 0] . $$
:::

::: solution exr:eucd-rn-separation
Suppose that $\mathbb{R}^n \setminus L = U \cup W$ with $U$ and $W$ open, disjoint and nonempty. Take $u \in U$ and $w \in W$, and an integer $m$ so large that both lie in the cube $C = [-m, m]^n$. Then $C \setminus L$ is the union of $C \cap U$ and $C \cap W$. These sets are open in $C$, disjoint, and nonempty. So the closed set $L \cap C$ separates $C$. It is closed in the normal space $L$, so $\dim (L \cap C) \le \dim L \le n - 2$ by @prop:covd-closed. The cube $C$ is a copy of $I^n$, so it is a Cantor-manifold by @prop:eucd-cube-cantor, and no such set separates it. This contradiction proves the claim.

The space $\mathbb{R}^n$ is not compact, and a Cantor-manifold is a compactum by @def:eucd-cantor-manifold. So $\mathbb{R}^n$ is not a Cantor-manifold, although no small closed set separates it.
:::

::: solution exr:eucd-countable-cut
Let $x \ne y$ be points outside $M$, and put $e = y - x$. Each map $\gamma_h \colon I \to \mathbb{R}^2$ is continuous, so $\gamma_h(I)$ is a continuum (@thm:tcon-image). It contains $x = \gamma_h(0)$ and $y = \gamma_h(1)$.

Two of these arcs meet only at $x$ and $y$. Suppose that $\gamma_h(s) = \gamma_{h'}(s')$. The components along $e$ give $s \lvert e \rvert^2 = s' \lvert e \rvert^2$, so $s = s'$. The components along $e^\perp$ give $h s (1 - s) = h' s (1 - s)$. So $h = h'$, or $s \in \{ 0, 1 \}$.

So each point of $M$ lies on at most one arc, since it differs from $x$ and $y$. The set $M$ is countable, so at most countably many arcs meet it. There are uncountably many numbers $h$, so some arc $\gamma_h(I)$ misses $M$. It is a continuum in $\mathbb{R}^2 \setminus M$ through $x$ and $y$. So $M$ cuts $\mathbb{R}^2$ between no two points.
:::

::: solution exr:eucd-triple-compute
1. The cells are the closed squares of side $1 / N$, and $F_c$ is the union of the cells of colour $c$. A point inside a cell lies in no other cell, so it lies in one set $F_c$. A point inside an edge, but not at a vertex, lies in exactly two cells, so it lies in at most two sets. So a point in three sets is a vertex of the grid.
2. `FourSets` builds the cover with $N = 6$, and `TestFourSets` checks it. The triple points are the grid vertices $(2, 3)$ and $(4, 3)$, that is, $(\frac13, \frac12)$ and $(\frac23, \frac12)$. The vertex $(4, 3)$ lies in the sets of the colours $0, 1, 3$, which are $F_1, F_2, F_4$. The groups of the four colours are $1, 2, 1, 0$, as in @ex:eucd-four-sets. The order is $2$.
3. With the seed `rand.NewPCG(2027, 6)`, the test prints "least number of triple points 1; fully labelled triangles from 1 to 33". These are exact values for this seed. So each cover had a triple point, as @thm:eucd-lebesgue demands. `Label` gives the vertex $t$ the least $j$ with $t_j > 0$ and $\psi(t) \in K_j$. The KKM condition of the proof says that such a $j$ exists, and it lies in the carrier of $t$. So this is a Sperner labelling, and by @thm:pean-sperner the number of fully labelled triangles is odd.
:::

::: solution exr:eucd-q-open
1. Let $t \in V$, and choose $\varepsilon > 0$ with $B(t, \varepsilon) \subseteq V$. Choose $k$ with $2^{-k} < \varepsilon$, and let
$$ P = \{ s \in Q : s_j = t_j \text{ for } j \le k \} . $$
For $s \in P$ we get $d(s, t) \le \sum_{j > k} 2^{-j} = 2^{-k} < \varepsilon$, so $P \subseteq V$. The map $x \mapsto (t_1, \dots, t_k, x_1, \dots, x_n, 0, 0, \dots)$ sends $I^n$ into $P$. As for $\iota_n$, the distance of two images lies between $2^{-k-n} \lVert x - y \rVert_\infty$ and $\lVert x - y \rVert_\infty$. So it is a homeomorphism of $I^n$ onto its image.
2. Let $\sigma(s) = (s_{k+1}, s_{k+2}, \dots)$ for $s \in P$. It is a bijection of $P$ onto $Q$, and $d(\sigma(s), \sigma(s')) = 2^k d(s, s')$ for $s, s' \in P$. So $\sigma$ is a homeomorphism, and $P \subseteq V$ is a copy of $Q$. If $V$ were countable-dimensional, then so would be $P$ by part 2 of @lem:eucd-zero-pieces, and so would be $Q$. This contradicts @thm:eucd-hilbert-cube.
:::

::: solution exr:eucd-separating-set
By @thm:indd-coincidence, $\operatorname{ind} X = n$. Since $\operatorname{ind} X \le n - 1$ fails, there are a point $x$ and an open set $V \ni x$ such that no open $U$ with $x \in U \subseteq V$ has $\operatorname{ind} \partial U \le n - 2$ (@def:indd-ind). Each smaller open set $V' \ni x$ has the same property. The space $X$ has a point $y \ne x$, since a point has dimension $0$. So we may shrink $V$ to lie in the ball $B(x, r)$ with $r = \frac12 d(x, y)$. Then $y \notin \overline{V}$.

Since $\operatorname{ind} X \le n$, there is an open $U$ with $x \in U \subseteq V$ and $\operatorname{ind} \partial U \le n - 1$. By the choice of $V$, $\operatorname{ind} \partial U = n - 1$. Let $L = \partial U = \overline{U} \setminus U$, a closed set. Then $X \setminus L$ is the union of the disjoint open sets $U$ and $X \setminus \overline{U}$. The first contains $x$, and the second contains $y$. So $L$ separates $X$. By the text after @def:eucd-cut, it cuts $X$ between $x$ and $y$. Finally $L$ is a compactum, so $\dim L = \operatorname{ind} L = n - 1$ by @thm:indd-coincidence.
:::

::: solution exr:eucd-all-dimensions
Put $X_n = X$. Suppose that $X_k$ is closed in $X$ with $\dim X_k = k \ge 1$. It is a compactum. By @exr:eucd-separating-set it contains a closed set $L$ with $\dim L = k - 1$. This set is closed in $X$, and we put $X_{k-1} = L$. After $n$ steps we have all the sets $X_n, X_{n-1}, \dots, X_0$. For $k = 0$ a single point serves as well.
:::

::: solution exr:eucd-mazurkiewicz-three
*Step A: a continuum across the cube.* Let $Z \subseteq I^3$ with $\operatorname{ind} Z \le 1$. By part 2 of @thm:indd-decomposition, $Z = Z_2 \cup Z_3$ with $\operatorname{ind} Z_2 \le 0$ and $\operatorname{ind} Z_3 \le 0$. By @lem:indd-separation in $I^3$, there are partitions $L_2$ between $A_2$ and $B_2$ and $L_3$ between $A_3$ and $B_3$ with $L_2 \cap Z_2 = \varnothing$ and $L_3 \cap Z_3 = \varnothing$. Put $K = L_2 \cap L_3$. It is closed in $I^3$, so it is a compactum, and $K \cap Z = \varnothing$.

We claim that some component of $K$ meets $A_1$ and $B_1$. If not, @lem:eucd-components gives $K = K_A \cup K_B$ with $K_A$ and $K_B$ disjoint and closed, $A_1 \cap K \subseteq K_A$ and $B_1 \cap K \subseteq K_B$. As in the proof of @lem:eucd-square-continuum, the sets $A' = A_1 \cup K_A$ and $B' = B_1 \cup K_B$ are closed and disjoint. The set $L' = \{ z : d(z, A') = d(z, B') \}$ is a partition between $A_1$ and $B_1$ that misses $A' \cup B' \supseteq K$. So $L' \cap L_2 \cap L_3 = \varnothing$, against @thm:eucd-faces for $n = 3$. The component is closed in $K$, so it is a continuum in $I^3 \setminus Z$ that meets $A_1$ and $B_1$.

*Step B: two points in a ball.* Let $B \subseteq \mathbb{R}^3$ be an open ball, and let $x \ne y$ be points of $B \setminus M$. Put $e = y - x$, and choose vectors $e'$ and $e''$ such that $e, e', e''$ are pairwise orthogonal and $\lvert e' \rvert = \lvert e'' \rvert = \lvert e \rvert$. For $\delta > 0$ let
$$ \lambda(s, t, u) = x + s \, e + \delta \, s (1 - s) \bigl( (2t - 1) \, e' + (2u - 1) \, e'' \bigr) . $$
It is continuous, $\lambda(A_1) = \{ x \}$ and $\lambda(B_1) = \{ y \}$. The point $\lambda(s, t, u)$ lies within $\frac{\sqrt{2}}{4} \delta \lvert e \rvert$ of the point $x + s e$. So for small $\delta$ the image lies in $B$. On $J = (0, 1) \times I^2$ the components of $\lambda(s, t, u) - x$ along $e, e', e''$ are
$$ s \lvert e \rvert^2 , \qquad \delta s (1 - s)(2t - 1) \lvert e \rvert^2 , \qquad \delta s (1 - s)(2u - 1) \lvert e \rvert^2 . $$
From them we read $s$, then $t$ and $u$, by continuous formulas. So $\lambda$ maps $J$ homeomorphically onto $\lambda(J)$. The set $Z = \lambda^{-1}(M)$ lies in $J$, and it is a copy of a subset of $M$, so $\operatorname{ind} Z \le 1$ by @lem:indd-subspace. Step A gives a continuum $C_0 \subseteq I^3 \setminus Z$ that meets $A_1$ and $B_1$. Its image $\lambda(C_0)$ is a continuum in $B \setminus M$ through $x$ and $y$.

*Step C: a chain of balls.* Since $\operatorname{ind} M \le 1 < 3$, the set $M$ has empty interior by @prop:eucd-interior. Step 2 of the proof of @prop:eucd-plane-cuts now works word for word with balls in place of discs and Step B in place of Step 1.
:::

::: solution exr:eucd-lean-finite
The set `S` is finite, so the subtype is a `Finite` type, by `Set.Finite.to_subtype`. A subspace of a metric space is a T1 space, and Mathlib has the instance that a finite T1 space is discrete. It also has the instance that a discrete space is a `ZeroDimensionalSpace`. The lemma `zeroDimensionalSpace_def'` says that `ZeroDimensionalSpace X` is the same as `HasSmallInductiveDimensionLE X 0`. All these names are those of Mathlib [@mathlib2026].

```lean
import Mathlib

example (S : Set (EuclideanSpace ℝ (Fin 2))) (hS : S.Finite) :
    HasSmallInductiveDimensionLE S 0 := by
  have : Finite S := hS.to_subtype
  have : DiscreteTopology S := inferInstance
  exact zeroDimensionalSpace_def'.mp inferInstance
```
:::
