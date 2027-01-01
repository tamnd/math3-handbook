---
title: Solutions
---

## Check yourself

::: answer chk:covd-opening
1. The points on an edge between two bricks, other than the corners inside the wall, and the corners on the outer edge of the wall where two bricks meet. A corner of a brick inside the wall lies in three bricks.
2. One or two. The point $x$ lies in $[k/N, (k+1)/N]$ exactly when $Nx - 1 \le k \le Nx$. For $x = k/N$ with $0 < k < N$ there are two such $k$, and for the other points there is one.
3. Yes. At the line between two rows, the corners of the lower row lie at $x \in \mathbb{Z} + a$ and those of the upper row at $x \in \mathbb{Z} + a \pm \tfrac14$. So no corner of one row meets a corner of the other. A point on the line then lies in at most three squares.
:::

::: answer chk:covd-definition
1. The point $1$ lies in $[0, 1]$ and $[1, 2]$, the point $2$ in $[1, 2]$ and $[2, 3]$, and no point lies in all three sets. So the order is $1$. In the second family each point of $[0, 1]$ lies in the members with all three indices, so the order is $2$.
2. A refinement of order at most $-1$ has no point in any member. It is a cover, so $X$ has no points.
3. The cover $\{ I \}$ is its own refinement of order $0$. It proves nothing. We need a cover with no member equal to $I$.
:::

::: answer chk:covd-sums
1. The set $K_i$ must be closed, so that part 5 of @lem:covd-shrink-order applies. An intersection of a decreasing sequence of open sets is in general neither open nor closed. An intersection of closed sets is closed.
2. In the claim. A neighbourhood $O$ of $x$ meets only finitely many $F_\gamma$, so there is a largest such $\gamma$ below $\alpha_0$. Near $x$ the intersection $U'_s$ agrees with the open set $U_{\alpha_1, s}$. Without this, an intersection over infinitely many steps need not be open, and the point $x$ could drop out of all the sets.
3. Take $F_0 = \{ 0 \}$ and $F_m = \{ 1/m \}$. Each is a closed point, of dimension $0$. The family is not locally finite, since each neighbourhood of $0$ contains all $1/m$ for large $m$. The countable sum theorem still gives $\dim X = 0$.
:::

::: answer chk:covd-beta
1. Their complements are $\overline{X \setminus U}$ and $\overline{X \setminus V}$. By the intersection formula, $\overline{X \setminus U} \cap \overline{X \setminus V} = \overline{(X \setminus U) \cap (X \setminus V)} = \overline{\varnothing} = \varnothing$. So the two open sets cover $\beta X$.
2. Yes, $E = X \cap [0, \tfrac12]$ is closed in $X$. No. The closure of $E$ in $\beta X$ is closed in a compact space, so it is compact. The set $E$ is not compact: the open sets $(1/m, \tfrac12]$ of $E$ for $m \ge 3$ cover it, and no finitely many of them do. So the closure contains points of $\beta X \setminus X$.
:::

::: answer chk:covd-partitions
1. The point $\{ \tfrac12 \}$, the point $\{ \tfrac13 \}$, and the interval $[\tfrac13, \tfrac23]$, whose complement is the union of the disjoint open sets $[0, \tfrac13) \ni 0$ and $(\tfrac23, 1] \ni 1$. The empty set is not a partition, since $[0, 1]$ is connected.
2. Let $y \in S^n$ and $z = y - c$. For each $i$, $y_i \le 1$ gives $z_i/(1 - c_i) \le 1$, and $y_i \ge -1$ gives $-z_i/(1 + c_i) \le 1$. At an index with $y_i = \pm 1$ one of these is $1$. So $\mu_c(z) = 1$ and $\rho_c(y) = c + z = y$.
3. The map $g$ only approximates $G$, so $g \ne f$ on $A$ in general, and $\rho_c \circ g$ need not extend $f$. The function $\lambda$ returns to $G = f$ on $A$, and it keeps $h$ away from $c$ elsewhere.
:::

::: answer chk:covd-dowker
1. A point $x \in (k, k + 1)$ lies in $U_k$ and $U_{k+1}$ and in no other closure $[s - 1, s + 1]$, so it lies only in $F_{\{ k, k+1 \}}$. The integer $k$ lies in $U_k$ only, and in the closures of $U_{k-1}$, $U_k$, $U_{k+1}$. So the nonempty sets are $F_{\{ k, k+1 \}} = [k, k + 1]$, $F_{\{ k \}} = \{ k \}$ and $F_{\{ k - 1, k, k + 1 \}} = \{ k \}$, for $k \in \mathbb{Z}$.
2. A neighbourhood that meets only the $W_t$ with $t$ in a finite set $T_0$ meets only the $W'_s$ with $s \in s(T_0)$. The cover $(U_s)$ is arbitrary, for example all open intervals of $\mathbb{R}$, and only the refinement is locally finite.
3. Fact 2 needs only that each point lies in finitely many $U_s$. Fact 4 needs local finiteness, and @lem:covd-locfin-shrink needs the closed cover $(F_T)$ to be locally finite.
:::

::: answer chk:covd-epsilon-maps
1. Its only fibre is $[0, 1]$, of diameter $1$. So it is an ε-map exactly for $\varepsilon > 1$.
2. Two points of one ball of radius $\varepsilon/3$ have distance less than $2\varepsilon/3$, so a fibre has diameter at most $2\varepsilon/3 < \varepsilon$. With radius $\varepsilon$ we would only get diameter at most $2 \varepsilon$.
3. With the intervals $J_1 = [0, \tfrac12)$, $J_2 = (\tfrac13, \tfrac56)$, $J_3 = (\tfrac23, 1]$, the point $(\tfrac25, \tfrac25)$ lies in $J_a \times J_b$ for $a, b \in \{ 1, 2 \}$, four boxes.
:::

::: answer chk:covd-examples
1. The set $\mathbb{R}$ with the discrete topology, or the Sorgenfrey line, has dimension $0$. The line $\mathbb{R}$ with its usual topology has dimension $1$.
2. The theorem needs closed sets. Neither $\mathbb{Q}$ nor $\mathbb{R} \setminus \mathbb{Q}$ is closed in $\mathbb{R}$, and $\mathbb{R} \setminus \mathbb{Q}$ is not a countable union of closed sets of $\mathbb{R}$ (Section 4.3).
:::

::: answer chk:covd-next
1. The sets $(x - r, x + r) \cap [0, 1]$ with $r > 0$. The boundary of such a set in $[0, 1]$ is $\{ x - r, x + r \} \cap [0, 1]$, at most two points, a set of dimension $0$ when it is nonempty. It is nonempty when $r$ is small, since $[0, 1]$ is connected.
:::

## Exercises

::: solution exr:covd-finite
In a $T_1$ space points are closed, so in a finite $T_1$ space each set is a finite union of closed points, and it is closed. So each set is also open, and $X$ is discrete. It is normal, since disjoint closed sets are open. The open sets $\{ x \}$ refine each open cover, with order $0$. As $X \ne \varnothing$, $\dim X = 0$.

In $S$ the only open set that contains $0$ is $S$. So each open cover contains $S$, and $\{ S \}$ is an open refinement of order $0$. The space is connected: its open sets are $\varnothing$, $\{ 1 \}$ and $S$, and $\{ 1 \}$ is not closed. The point $1$ is not closed, so $S$ is not $T_1$. In this volume normal spaces are $T_1$, so $S$ is not normal, and @def:covd-dim does not apply to it.
:::

::: solution exr:covd-discrete
A discrete space is $T_1$, and each set is open and closed, so it is normal. Its one point sets refine each open cover, with order $0$, so $\dim X = 0$ when $X \ne \varnothing$.

Let $X$ be compact Hausdorff with a base of clopen sets, so $X$ is normal (@thm:sax-compact-normal). Let $(U_1, \dots, U_k)$ be a finite open cover. Each point has a clopen neighbourhood inside some $U_i$, and by compactness finitely many of them, $C_1, \dots, C_r$, cover $X$. Put $D_j = C_j \setminus (C_1 \cup \dots \cup C_{j-1})$. Each $D_j$ is clopen, as a finite Boolean combination of clopen sets. The $D_j$ are pairwise disjoint, they cover $X$, and $D_j \subseteq C_j$ lies in some $U_i$. The nonempty $D_j$ form a finite open refinement of order $0$. So $\dim X = 0$ when $X \ne \varnothing$.
:::

::: solution exr:covd-circle
The circle is a compact metric space, so it is normal. The half circles $A^+ = S^1 \cap \{ v \ge 0 \}$ and $A^- = S^1 \cap \{ v \le 0 \}$ are closed. The map $(u, v) \mapsto u$ sends each of them homeomorphically onto $[-1, 1]$, as a continuous bijection from a compact space onto a Hausdorff space (@thm:tcpt-homeomorphism). So $\dim A^\pm = 1$ by @ex:covd-interval and @exr:covd-invariance. The sum theorem (@thm:covd-countable-sum) gives $\dim S^1 \le 1$, and @prop:covd-closed gives $\dim S^1 \ge \dim A^+ = 1$.
:::

::: solution exr:covd-invariance
Let $\dim Y \le n$, and let $(U_i)$ be a finite open cover of $X$. The sets $h(U_i)$ form a finite open cover of $Y$, with a finite open refinement $(W_j)$ of order at most $n$. The sets $h^{-1}(W_j)$ are open, cover $X$, and $h^{-1}(W_j) \subseteq U_i$ when $W_j \subseteq h(U_i)$. A point $x$ lies in $h^{-1}(W_j)$ exactly when $h(x) \in W_j$, so the order is the same. Hence $\dim X \le \dim Y$, and $h^{-1}$ gives the converse.

Each map from a discrete space is continuous, so the identity $\mathbb{R}_d \to \mathbb{R}$ is a continuous bijection. But $\dim \mathbb{R}_d = 0$ by @exr:covd-discrete and $\dim \mathbb{R} = 1$ by @ex:covd-line. So a continuous bijection can raise the dimension, and the identity map in the other direction is not continuous.
:::

::: solution exr:covd-rationals
Both spaces are metric, so they are normal. Let $Z$ be one of them, and let $(U_1, \dots, U_k)$ be a finite open cover of $Z$, with $U_i = O_i \cap Z$ for open sets $O_i$ of $\mathbb{R}$.

For each $z \in Z$ choose $i$ with $z \in U_i$ and an interval $(a, b) \ni z$ inside $O_i$ with $a, b \notin Z$. For $Z = \mathbb{R} \setminus \mathbb{Q}$ take $a, b$ rational. For $Z = \mathbb{Q}$ take $a = z - \sqrt{2}/m$ and $b = z + \sqrt{2}/m$ for a large $m$; these ends are irrational. As $a, b \notin Z$, the set $(a, b) \cap Z = [a, b] \cap Z$ is open and closed in $Z$. Only countably many such sets occur: for $\mathbb{R} \setminus \mathbb{Q}$ there are countably many intervals with rational ends, and $\mathbb{Q}$ is countable. Write them $C_1, C_2, \dots$, each inside some $U_i$, and put $D_j = C_j \setminus (C_1 \cup \dots \cup C_{j-1})$. These sets are clopen, pairwise disjoint, they cover $Z$, and each lies in some $U_i$.

Now group them. For each $j$ choose $i(j)$ with $D_j \subseteq U_{i(j)}$, and put $V_i = \bigcup \{ D_j : i(j) = i \}$. The $V_i$ are open, pairwise disjoint, they cover $Z$, and $V_i \subseteq U_i$. The nonempty $V_i$ form a finite open refinement of order $0$, so $\dim Z = 0$.
:::

::: solution exr:covd-finite-union
Let $n = \max_j \dim F_j$. Each $F_j$ is closed in the normal space $X$, so it is normal. The sum theorem (@thm:covd-countable-sum), with the last set repeated, gives $\dim X \le n$. Each $F_j$ is a closed subspace, so $\dim F_j \le \dim X$ by @prop:covd-closed, and $n \le \dim X$. If some $\dim F_j$ is infinite, @prop:covd-closed gives $\dim X = \infty$ as well.

The sets must be closed. With $F_1 = \mathbb{Q}$ and $F_2 = \mathbb{R} \setminus \mathbb{Q}$ we have $\dim F_1 = \dim F_2 = 0$ by @exr:covd-rationals, and $\dim \mathbb{R} = 1$.
:::

::: solution exr:covd-zero-dim
Let $\dim X = 0$, and let $A$ and $B$ be disjoint closed sets. Then $(X \setminus B, X \setminus A)$ is an open cover. By part 3 of @lem:covd-shrink-order it has an open shrinking $(V_1, V_2)$ of order $0$, so $V_1 \cap V_2 = \varnothing$ and $V_1 \cup V_2 = X$. Then $C = V_1 = X \setminus V_2$ is clopen. As $V_2 \subseteq X \setminus A$, we get $A \subseteq C$, and $C = V_1 \subseteq X \setminus B$.

Conversely, assume the condition. Let $(A_1, B_1)$ be a pair of disjoint closed sets, and $C$ a clopen set with $A_1 \subseteq C$ and $C \cap B_1 = \varnothing$. Then $L = \varnothing$ is a partition between $A_1$ and $B_1$, with $X \setminus L = C \cup (X \setminus C)$. So @thm:covd-partitions with $n = 0$ gives $\dim X \le 0$, and $\dim X = 0$ since $X \ne \varnothing$.
:::

::: solution exr:covd-graph
The space $\lvert K \rvert$ is metric, so it is normal (@thm:sax-metric-normal). Each closed simplex is compact, so it is closed. The closed simplices cover $\lvert K \rvert$. They form a locally finite family. Let $t \in \lvert K \rvert$.

1. If $t$ lies inside the edge $\{ u, v \}$, put $r = \min(t_u, t_v) > 0$. A point $t'$ with $d(t, t') < r$ has $t'_u > 0$ and $t'_v > 0$, so its carrier is $\{ u, v \}$. The ball $B(t, r)$ meets only $\lvert \{ u \} \rvert$, $\lvert \{ v \} \rvert$ and $\lvert \{ u, v \} \rvert$.
2. If $t$ is the vertex $v$, a point $t'$ with $d(t, t') < 1$ has $\lvert 1 - t'_v \rvert < 1$, so $t'_v > 0$. A closed simplex that meets $B(t, 1)$ then contains $v$. There are finitely many such simplices, since $v$ lies on finitely many edges.

A closed edge is homeomorphic to $[0, 1]$, by the map $t \mapsto t_v$ of @lem:covd-polyhedron, and a vertex is a point. So each closed simplex has dimension at most $1$, and @cor:covd-locfin-sum gives $\dim \lvert K \rvert \le 1$. A closed edge has dimension $1$, so @prop:covd-closed gives $\dim \lvert K \rvert = 1$.
:::

::: solution exr:covd-open-stars
1. A point $t$ lies in $\operatorname{St} v$ exactly when $t_v > 0$, so it lies in as many open stars as its carrier has vertices. The carrier is a simplex. So no point lies in more open stars than a simplex has vertices. Conversely, if $\sigma$ has $p + 1$ vertices, its barycentre, with $t_v = 1/(p + 1)$ for $v \in \sigma$, lies in $p + 1$ open stars. So the order is the largest number of vertices of a simplex, minus one.
2. Each open star is open in $\lvert N(\mathcal{U}) \rvert$, and $\varphi$ is continuous (@thm:pcpt-nerve-map), so the sets $\varphi^{-1}(\operatorname{St} s)$ are open. They cover $X$, since some coordinate of $\varphi(x)$ is positive. By part 3 of @thm:pcpt-nerve-map, $\varphi^{-1}(\operatorname{St} s) \subseteq U_s$. A simplex of the nerve is a set of members with a common point, so it has at most $n + 1$ vertices. By part 1 a point of $\lvert N(\mathcal{U}) \rvert$ then lies in at most $n + 1$ open stars. Hence a point $x$ lies in at most $n + 1$ sets $\varphi^{-1}(\operatorname{St} s)$.
:::

::: solution exr:covd-open-union
By @lem:ury-shrinking there is an open cover $(V_j)$ of $X$ with $\overline{V_j} \subseteq G_j$, where the bar is the closure in $X$. Put $F_j = \overline{V_j}$. Then $F_j$ is closed in $X$, so it is a normal subspace, and the sets $F_j$ cover $X$. Also $F_j = F_j \cap G_j$ is closed in $G_j$, and the topology of $F_j$ as a subspace of $G_j$ is its topology as a subspace of $X$. By @prop:covd-closed in the normal space $G_j$, $\dim F_j \le \dim G_j \le n$. The sum theorem (@thm:covd-countable-sum) gives $\dim X \le n$.
:::

::: solution exr:covd-grid-compute
For $m = 3$ the program gives the grid orders $1, 3, 7, 15$ and the brick orders $1, 2, 3, 4$ for $n = 1, 2, 3, 4$. The tests `TestGridOrder` and `TestBrickOrder` check both lists.

By hand for the grid: a point $x$ lies in the open interval $(k - 1, k + 1)$ exactly when $\lvert x - k \rvert < 1$. If $x$ is not an integer this holds for two integers $k$, and otherwise for one. So a point lies in at most $2^n$ open cubes, and a point with no integer coordinate, such as $(\tfrac12, \dots, \tfrac12)$, lies in $2^n$ of them. The order is $2^n - 1$.

For the bricks in the plane: a point inside a row lies in at most two bricks of the row. A point on the line between two rows lies in at most two bricks of each row. The upper row is shifted by $\tfrac12$, so a corner of the lower row lies inside an edge of one brick of the upper row. The same holds for a corner of the upper row. So no point lies in more than three bricks, and a corner lies in three. The order is $2$. The program finds the largest set of bricks that meet two by two. Such boxes have a common point, by Helly's theorem on the line in each coordinate: finitely many intervals that meet two by two have a common point. For the proof, let $J$ be an interval whose left end is largest and $J'$ one whose right end is smallest. At equal ends, an open end counts as larger on the left and as smaller on the right. Then each interval contains $J \cap J'$, which is not empty.
:::

::: solution exr:covd-epsilon-compacta
Let $(U_1, \dots, U_k)$ be a finite open cover of $X$, with a Lebesgue number $\lambda$ (@thm:cpt-lebesgue-number). The lemma applies, since $X$ is sequentially compact (@thm:cpt-sequential-equivalence). Let $f \colon X \to Y_\lambda$ be a λ-map. As $X$ is compact and $Y_\lambda$ is Hausdorff, $f$ is a closed map (@thm:tcpt-homeomorphism). So $Y = f(X)$ is closed in $Y_\lambda$, and $\dim Y \le n$ by @prop:covd-closed. The rest is the second half of the proof of @thm:covd-epsilon-maps, word for word. The sets $O_i = Y \setminus f(X \setminus U_i)$ are open, they cover $Y$ because each fibre lies in some $U_i$, and $f^{-1}(O_i) \subseteq U_i$. The preimages of a finite open refinement of $(O_i)$ of order at most $n$ form a finite open refinement of $(U_i)$ of order at most $n$. So $\dim X \le n$.
:::

::: solution exr:covd-product-polyhedra
1. Give $\lvert K \rvert \times \lvert L \rvert$ the distance $\max(d, d)$. It is a metric space, so it is normal, and it is compact. It is the union of the finitely many compact, so closed, sets $\lvert \sigma \rvert \times \lvert \tau \rvert$. As in @lem:covd-polyhedron, $\lvert \sigma \rvert$ is homeomorphic to the closed set $D_p \subseteq [0, 1]^p$ and $\lvert \tau \rvert$ to $D_q \subseteq [0, 1]^q$, with $p \le n$ and $q \le m$. So $\lvert \sigma \rvert \times \lvert \tau \rvert$ is homeomorphic to the closed set $D_p \times D_q$ of $[0, 1]^{p+q}$ (@prop:spq-product-closure), and its dimension is at most $p + q \le n + m$ by @cor:covd-cube and @prop:covd-closed. The sum theorem gives $\dim (\lvert K \rvert \times \lvert L \rvert) \le n + m$.
2. The map $f \times g$ is continuous. Its fibre over $(u, v)$ is $f^{-1}(u) \times g^{-1}(v)$. In the distance $\max(d_X, d_Y)$ its diameter is the larger of the diameters of $f^{-1}(u)$ and $g^{-1}(v)$, so it is less than $\varepsilon$.
3. Let $\dim X \le n$ and $\dim Y \le m$. By @thm:covd-epsilon-maps there are ε-maps $f$ and $g$ into polyhedra $\lvert K \rvert$ and $\lvert L \rvert$ of dimensions at most $n$ and $m$. By part 2, $f \times g$ is an ε-map into the compactum $\lvert K \rvert \times \lvert L \rvert$, of dimension at most $n + m$ by part 1. By @exr:covd-epsilon-compacta, $\dim (X \times Y) \le n + m$. Part 1 uses @cor:covd-cube, which this chapter proves with @prop:covd-product. So this route reduces the product theorem for compacta to the cubes, but it does not replace the proof by partitions.
:::

::: solution exr:covd-sorgenfrey
1. The space $\mathbb{R}_{\ell}$ is normal (@sec:sax-normal). An interval $[a, b)$ is open, and it is closed, since its complement is the union of the open sets $(-\infty, a)$ and $[b, \infty)$. Let $(U_1, \dots, U_k)$ be a finite open cover. For each $x$ choose $b_x > x$ with $[x, b_x)$ inside some $U_i$. As $\mathbb{R}_{\ell}$ is a Lindelöf space (@prop:sax-sorgenfrey), countably many of these intervals, $C_1, C_2, \dots$, cover it. The sets $D_j = C_j \setminus (C_1 \cup \dots \cup C_{j-1})$ are clopen, pairwise disjoint, they cover $\mathbb{R}_{\ell}$, and each lies in some $U_i$. Grouping them by a chosen $U_i$, as in the solution of @exr:covd-rationals, gives a finite open refinement of order $0$. So $\dim \mathbb{R}_{\ell} = 0$.
2. Let $W$ be the union of the open intervals $(x, b_x)$ of $\mathbb{R}$, for $x \in Z$. The line $\mathbb{R}$ is second countable, so $W$ is a Lindelöf space (@thm:sax-second-countable), and countably many intervals $(x, b_x)$ cover $W$. Let $E$ be the set of the $x \in Z$ with $x \notin W$. For $x < y$ in $E$ we have $y \notin (x, b_x)$, so $y \ge b_x$, and the intervals $(x, b_x)$ with $x \in E$ are pairwise disjoint. Each contains a rational number, so $E$ is countable. The countably many sets $[x, b_x) \cap Z$ chosen for $W$, together with those for $x \in E$, cover $Z$. So $Z$ is a Lindelöf space. It is regular, as a subspace of a regular space (@prop:sax-products), so it is normal (@thm:sax-lindelof-normal). The sets $[x, b_x) \cap Z$ are clopen in $Z$, and part 1 applies word for word in $Z$. So $\dim Z = 0$.
:::

::: solution exr:covd-ostrand
Let $\dim X \le n$, and let $(U_1, \dots, U_k)$ be a finite open cover. Let $(W_1, \dots, W_r)$ be a finite open refinement of order at most $n$, and for each $t$ choose $s(t)$ with $W_t \subseteq U_{s(t)}$. Let $(\varphi_1, \dots, \varphi_r)$ be a partition of unity dominated by $(W_t)$ (@thm:ury-partition), so $\varphi_t(x) > 0$ implies $x \in W_t$. For a nonempty set $T \subseteq \{ 1, \dots, r \}$ put
$$ O_T = \{ x : \varphi_t(x) > 0 \text{ and } \varphi_t(x) > \varphi_u(x) \text{ for all } t \in T, \ u \notin T \} . $$
We check three facts.

1. $O_T$ is open, as a finite intersection of the open sets $\{ \varphi_t > 0 \}$ and $\{ \varphi_t > \varphi_u \}$. Also $O_T \subseteq W_t$ for each $t \in T$.
2. If $T \ne T'$ and $\lvert T \rvert = \lvert T' \rvert$, then $O_T \cap O_{T'} = \varnothing$. Choose $t \in T \setminus T'$ and $t' \in T' \setminus T$. On $O_T$ we have $\varphi_t > \varphi_{t'}$, and on $O_{T'}$ we have $\varphi_{t'} > \varphi_t$.
3. Each $x$ lies in $O_{P(x)}$, where $P(x) = \{ t : \varphi_t(x) > 0 \}$. This set is nonempty since the values have sum $1$, and $\varphi_t(x) > 0 = \varphi_u(x)$ for $t \in P(x)$ and $u \notin P(x)$. Also $x \in W_t$ for each $t \in P(x)$, so $\lvert P(x) \rvert \le n + 1$.

For $i = 1, \dots, n + 1$ and $s = 1, \dots, k$ put
$$ V_{i, s} = \bigcup \{ O_T : \lvert T \rvert = i, \ s(\min T) = s \} . $$
These sets are open, and $V_{i, s} \subseteq W_{\min T} \subseteq U_s$ by fact 1. For fixed $i$, the sets $V_{i, s}$ and $V_{i, s'}$ with $s \ne s'$ are unions of sets $O_T$ for different sets $T$ of size $i$, so they are disjoint by fact 2. By fact 3 a point $x$ lies in $V_{i, s}$ for $i = \lvert P(x) \rvert$ and $s = s(\min P(x))$. So the sets $V_{i, s}$ cover $X$.

Conversely, let the families exist for each finite open cover. The sets $V_{i, s}$, indexed by the pairs $(i, s)$, form a finite open refinement of $(U_s)$. A point lies in at most one set of each family, so in at most $n + 1$ of the sets. So the order is at most $n$, and $\dim X \le n$.
:::

::: solution exr:covd-order-lean
One direction: let $s$ have $n + 2$ elements, and let $x$ lie in all $U_i$ with $i \in s$. Then $s$ is a subset of the set of the indices of the members that contain $x$, and this set has at most $n + 1$ elements. The other: if $x$ lies in more than $n + 1$ members, a subset of $n + 2$ of them has $x$ in its intersection. This proof compiled with Mathlib on server3, with no errors.

```lean
import Mathlib

open Classical in
theorem covd_order_iff {ι X : Type*} [Fintype ι] (U : ι → Set X) (n : ℕ) :
    (∀ x, (Finset.univ.filter (fun i => x ∈ U i)).card ≤ n + 1) ↔
      ∀ s : Finset ι, s.card = n + 2 → (⋂ i ∈ s, U i) = ∅ := by
  constructor
  · intro h s hs
    ext x
    simp only [Set.mem_iInter, Set.mem_empty_iff_false, iff_false]
    intro hx
    have hsub : s ⊆ Finset.univ.filter (fun i => x ∈ U i) := by
      intro i hi
      simp [hx i hi]
    have h1 := Finset.card_le_card hsub
    have h2 := h x
    omega
  · intro h x
    by_contra hlt
    push_neg at hlt
    obtain ⟨t, ht, htc⟩ :=
      Finset.exists_subset_card_eq (s := Finset.univ.filter (fun i => x ∈ U i))
        (n := n + 2) (by omega)
    have he := h t htc
    have hx : x ∈ ⋂ i ∈ t, U i := by
      simp only [Set.mem_iInter]
      intro i hi
      have := ht hi
      simpa using this
    rw [he] at hx
    exact hx
```
:::
