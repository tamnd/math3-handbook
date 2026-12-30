---
title: Solutions
---

## Check yourself

::: answer chk:lpcx-opening
1. The two vertices differ in the coordinates $1$ and $2$, so their distance is $2$.
2. A vertex at distance $k$ from $0$ has exactly $k$ entries $1$, so there are $\binom{d}{k}$ of them.
3. The square has $n - d = 4 - 2 = 2$. The walk $0, e_1, \mathbf{1}, e_2$ visits each vertex once and has $3$ edges. So the distance can be smaller than the length of a long walk.
:::

::: answer chk:lpcx-faces
1. Number the rows $1$ to $4$. The square has $I = \emptyset$. The edges $x_1 = 0$, $x_2 = 0$, $x_1 = 1$, $x_2 = 1$ have $\{ 1 \}$, $\{ 2 \}$, $\{ 3 \}$, $\{ 4 \}$. The vertices $(0, 0)$, $(1, 0)$, $(0, 1)$, $(1, 1)$ have $\{ 1, 2 \}$, $\{ 2, 3 \}$, $\{ 1, 4 \}$, $\{ 3, 4 \}$.
2. The minimum of $c^{\mathsf T} x$ on $P$ is attained only if $c_2 = 0$ and $c_1 \ge 0$. For $c = 0$ the face is $P$, and for $c = (t, 0)$ with $t > 0$ it is the line $x_1 = 0$. With the empty face these are all faces. $P$ has no vertex, since it contains lines.
3. The vector $p = (2 - 3t, t, 1 + 2t)$ is $(2, 0, 1)$ for $t = 0$ and $(0, \frac23, \frac73)$ for $t = \frac23$, the two ends of the segment of optimal prices.
:::

::: answer chk:lpcx-hoffman
1. The single rows give $\sigma_{\min} = 1$ and $\sqrt 2$. For both rows, $M M^{\mathsf T} = \bigl[\begin{smallmatrix} 1 & 1 \\ 1 & 2 \end{smallmatrix}\bigr]$ has the smallest eigenvalue $(3 - \sqrt 5)/2$, so $\sigma_{\min} = (\sqrt 5 - 1)/2$. So $H(A) = 2/(\sqrt 5 - 1) = (1 + \sqrt 5)/2 \approx 1.618$.
2. The nearest point of $P$ is $0$, so $d(x, P) = 5$. Also $(A x - b)_+ = (3, 4)$ has the norm $5$. Here $H(A) = 1$, and the bound holds with equality.
3. $H(A)$ is a maximum over all sets $J$ of independent rows. For each $b$, the proof uses one such $J$, and the maximum covers all of them.
:::

::: answer chk:lpcx-bits
1. $\operatorname{size}(-3/4) = 1 + \lceil \log_2 4 \rceil + \lceil \log_2 5 \rceil = 1 + 2 + 3 = 6$, and $\operatorname{size}(8) = 1 + \lceil \log_2 9 \rceil + \lceil \log_2 2 \rceil = 1 + 4 + 1 = 6$.
2. The entries $2$, $3$ and $5$ have the sizes $4$, $4$ and $5$. So $\operatorname{size}(A) = 2 + 8 = 10$, $\operatorname{size}(b) = 1 + 5 = 6$ and $L = 16$. Then $L_0 = 3 + 3 + 4 = 10 = L - 2 m (n + 1)$, and $\sigma_1 = 10$, since there is one row.
3. The set of $u \ge 0$ with $A'^{\mathsf T} u = 0$ is a cone. If $b'^{\mathsf T} u < 0$, then $u / (-b'^{\mathsf T} u)$ is in the cone and has $b'^{\mathsf T} u = -1$.
:::

::: answer chk:lpcx-ellipsoid
1. $E = E(1, 4)$, so $z = 1$ and $Q = 4$. Then $b = 4/\sqrt 4 = 2$, $z' = 1 - 1 = 0$ and $Q' = 1$. So $E' = [-1, 1]$, which is the half $\{ x \in E : x \le 1 \}$.
2. For $n = 2$ the ratio is $\frac23 \sqrt{4/3} \approx 0.770$, below $e^{-1/6} \approx 0.846$. For $n = 3$ it is $\frac34 \cdot \frac98 = \frac{27}{32} \approx 0.844$, below $e^{-1/8} \approx 0.882$.
3. The line has volume $0$. In the proof, the method must stop because the set in all the ellipsoids has a positive volume, and the volumes of the ellipsoids go to $0$. Without $\varepsilon$ no ball lies in the solution set, so this argument gives no bound on the number of steps.
:::

::: answer chk:lpcx-diameter
1. Take $0 \le x_1 \le 3$, $x_2 \ge 0$, $x_2 \ge 2 - 2 x_1$ and $x_2 \ge 2 x_1 - 4$. The vertices $(0, 2)$, $(1, 0)$, $(2, 0)$, $(3, 2)$ form a path, and the two ends are at distance $3 = n - 2$.
2. In a polygon, $R_k(u)$ has $2 + 2k$ edges as long as these do not meet. So $\lvert R_2(u) \rvert = 6 \le 7$ and $\lvert R_3(u) \rvert = 8 > 7$, and $k_u = 2$.
3. Each two vertices are adjacent, so $\delta(P) = 1$. Also $\dim P = d$, and $P$ has $n = d + 1$ facets, so $n - d = 1$. Both bounds of @prop:lpcx-zero-one hold, and the second one with equality.
:::

::: answer chk:lpcx-spindles
1. No. For a spindle, each of the $6$ edges contains $u$ or $v$. But at most $4$ edges contain $u$ or $v$, since each vertex lies in two edges.
2. Exactly the $4$ pairs $u$, $\mathbf{1} - u$. Each facet $x_j = 0$ or $x_j = 1$ contains one of them. If $u$ and $w$ agree in a coordinate $j$, then the facet $x_j = u_j$ contains both.
3. All four. The only linear relation of $a_1, \dots, a_4$ is a multiple of $a_1 + a_2 - a_3 - a_4 = 0$, with no zero coefficient. So each three of them are independent, and $I_u \setminus \{ g \}$ has rank $3$ for each $g$.
:::

::: answer chk:lpcx-strongly-polynomial
1. The method needs $k - 1 = 9$ cuts.
2. Yes. The matrix of a transportation problem has the entries $0$ and $\pm 1$, so $\operatorname{size}(A) \le 4 m n$, as in @ex:lpcx-network. The number of operations does not depend on the supplies and the costs.
3. Each pivot moves along an edge, so a pivot rule needs at least $\delta(u, w)$ pivots from $u$ to an optimal $w$. Other algorithms, such as interior methods, do not walk on edges, so the diameter does not bound their steps.
:::

## Exercises

::: solution exr:lpcx-triangle-faces
1. The faces are the empty set, $T$, the three edges and the three vertices. The face $T$ comes from $c = 0$ and has $I = \emptyset$. The edge on $x_1 = 0$ comes from $c = (1, 0)$, that on $x_2 = 0$ from $(0, 1)$, and that on $x_1 + x_2 = 1$ from $(-1, -1)$; they have $I = \{ 1 \}$, $\{ 2 \}$, $\{ 3 \}$. The vertex $0$ comes from $(1, 1)$ and has $\{ 1, 2 \}$. The vertex $e_1$ comes from $(-1, 1)$, with the values $0, -1, 1$ at $0, e_1, e_2$, and has $\{ 2, 3 \}$. The vertex $e_2$ comes from $(1, -1)$ and has $\{ 1, 3 \}$.
2. $T$ has $\dim 2 = 2 - 0$. Each edge has one tight row, so $\dim 1 = 2 - 1$. Each vertex has two independent tight rows, so $\dim 0 = 2 - 2$.
3. A linear function on $T$ takes its minimum at a vertex, with the values $0$, $c_1$, $c_2$ at $0$, $e_1$, $e_2$. If $0$ is the only minimizer, then $c_1 > 0$ and $c_2 > 0$. Conversely, then $c^{\mathsf T} x > 0$ for each $x \in T \setminus \{ 0 \}$, since $x \ge 0$ and $x \ne 0$.
:::

::: solution exr:lpcx-partition
1. On the set, $x_1 \le 3$. The points with $x_1 = 3$ satisfy $x_2 \le 1$ by the first two rows. So the optimal points are $(3, x_2)$ with $0 \le x_2 \le 1$. The dual asks for $p \ge 0$ with $p_1 + p_2 + p_3 \ge 1$ and $p_1 + 3 p_2 \ge 0$ that minimizes $4 p_1 + 6 p_2 + 3 p_3$. The point $p = (0, 0, 1)$ has the value $3$, so it is optimal. Complementary slackness holds for each optimal pair (@prop:lpsx-complementary-slackness). With $x = (3, \frac12)$ and $w = (\frac12, \frac32, 0)$ it gives $p_1 = p_2 = 0$, and then the value $3$ gives $p_3 = 1$. So $p = (0, 0, 1)$ is the only optimal price.
2. The point $(3, \frac12)$ has $x_1, x_2, w_1, w_2 > 0$. Each optimal point has $w_3 = 0$, and $p_3 = 1 > 0$. So $B = \{ x_1, x_2, w_1, w_2 \}$ and $N = \{ w_3 \}$.
3. The pair $x = (3, \frac12)$, $p = (0, 0, 1)$ is strictly complementary. The pair $x = (3, 0)$, $p = (0, 0, 1)$ is not: $x_2 = 0$, and the dual row of $x_2$ has the slack $p_1 + 3 p_2 - 0 = 0$.
:::

::: solution exr:lpcx-size
1. The sizes are $\operatorname{size}(1) = 3$, $\operatorname{size}(-2) = 4$, $\operatorname{size}(\frac12) = 1 + 1 + 2 = 4$, $\operatorname{size}(3) = 4$ and $\operatorname{size}(0) = 1 + 0 + 1 = 2$. So $\operatorname{size}(A) = 4 + 3 + 4 + 4 + 3 = 18$, $\operatorname{size}(b) = 2 + 4 + 2 = 8$ and $L = 26$. Then $L_0 = L - 2 m (n + 1) = 26 - 12 = 14$.
2. Multiply the second row by $2$ to get $x_1 + 2 x_2 \le 0$. The determinant of the integer matrix is $4$, and Cramer's rule gives the vertex $(6, -3)/4 = (\frac32, -\frac34)$. So $\alpha = (6, -3)$ and $\beta = 4$, far below $2^{14}$, and $2^{-14} < \frac34 < \frac32 < 2^{14}$.
:::

::: solution exr:lpcx-polygon
1. Each edge is a facet and a segment, so it has two vertices. Each vertex $v$ lies in two edges at least, since its tight rows have rank $2$ and each row is an edge. Distinct edges at $v$ have distinct other ends. So $v$ has two neighbors at least. Suppose that $v$ has three neighbors $w_1, w_2, w_3$, and put $r_k = w_k - v$. No $r_k$ is a positive multiple of another, since two edges that share a segment are equal. If two of them are opposite, then $v$ is inside a segment in $P$. If they lie in no closed half plane through $0$, then $v$ is inside a disc in $P$. In both cases $v$ is not a vertex. Otherwise, after renaming, $r_3 = \alpha r_1 + \beta r_2$ with $\alpha, \beta > 0$. For small $\varepsilon > 0$ the point $v + \varepsilon r_3$ is the midpoint of $v + 2 \varepsilon \alpha r_1$ and $v + 2 \varepsilon \beta r_2$ in $P$. The edge $[v, w_3]$ is the set of minimizers of some $c$, so both points minimize $c$. But $v + 2 \varepsilon \alpha r_1$ is not on the line through $v$ and $w_3$. This is a contradiction, so each vertex has exactly two neighbors. The graph is connected by @lem:lpcx-connected, so it is a cycle, and it has $n$ edges, so it has $n$ nodes. On a cycle with $n$ nodes, two nodes $k$ steps apart along the cycle have the distance $\min(k, n - k)$, and the largest value is $\lfloor n/2 \rfloor$.
2. $\lfloor n/2 \rfloor = n - 2$ holds for $n = 3$ and $n = 4$ only, since $\lfloor n/2 \rfloor < n - 2$ for $n \ge 5$. So bounded polygons with $n \ge 5$ edges do not attain $\Delta(2, n) = n - 2$; the unbounded polygon of @chk:lpcx-diameter does.
:::

::: solution exr:lpcx-product
1. On $P \times Q$, $c^{\mathsf T} x + d^{\mathsf T} y$ is smallest exactly when $x$ minimizes $c^{\mathsf T} x$ on $P$ and $y$ minimizes $d^{\mathsf T} y$ on $Q$. Both minima are attained on polytopes. So the face of $(c, d)$ is $F \times G$, where $F$ is the face of $c$ and $G$ that of $d$, and each such product arises. The affine hull of $F \times G$ is the product of the affine hulls, so the dimensions add.
2. A vertex is a face of dimension $0$, so it is $\{ u \} \times \{ v \}$ with vertices $u$ and $v$. An edge has dimension $1$, so it is $\{ u \} \times E$ for an edge $E$ of $Q$, or $E \times \{ v \}$ for an edge $E$ of $P$.
3. Each edge of $G(P \times Q)$ changes one of the two components along an edge. So a walk from $(u, v)$ to $(u', v')$ has at least $\delta(u, u') + \delta(v, v')$ edges. A shortest walk in $P$ followed by a shortest walk in $Q$ attains this. Taking the largest values gives $\delta(P \times Q) = \delta(P) + \delta(Q)$. A facet $F \times G$ has dimension $p + q - 1$, so $F$ is a facet of $P$ and $G = Q$, or $F = P$ and $G$ is a facet of $Q$. So there are $n_P + n_Q$ facets. Then $n - d$ adds, and so does $\delta$: the cube $[0, 1]^d$ is a product of $d$ segments with $\delta = n - d = 1$ each.
:::

::: solution exr:lpcx-hoffman-box
1. The rows $e_i$ and $-e_i$ are dependent. So an independent set $J$ holds at most one of them for each $i$, and the rows of $A_J$ are distinct orthonormal vectors. Then $\lVert A_J^{\mathsf T} \mu \rVert = \lVert \mu \rVert$, so $\sigma_{\min}(A_J) = 1$ for each $J$, and $H(A) = 1$.
2. The nearest point of $P$ to $x$ is the clipped point with the entries $\min(\max(x_i, l_i), u_i)$, since the problem splits into $n$ problems in one variable. Its distance to $x$ is the root of $\sum_i ((x_i - u_i)_+^2 + (l_i - x_i)_+^2) = \lVert (A x - b)_+ \rVert^2$.
:::

::: solution exr:lpcx-farkas-infeasible
1. If $c = A^{\mathsf T} y_0$ with $y_0 \ge 0$, take $y_1 \ge 0$ with $A^{\mathsf T} y_1 = 0$ and $b^{\mathsf T} y_1 < 0$ from @cor:cvxs-farkas-inequalities. Then $y = y_0 + t y_1$ has $y \ge 0$, $A^{\mathsf T} y = c$ and $b^{\mathsf T} y \le \delta$ for large $t$. The converse is clear. So the equivalence holds for $c$ in the cone of the rows, and it does not hold for the other $c$.
2. Take the rows $x_1 \le -1$, $-x_1 \le 0$, $x_2 \le 0$ and $-x_2 \le 0$. The first two exclude each other. The rows of $A$ are $\pm e_1$ and $\pm e_2$, and their cone is $\mathbb{R}^2$.
:::

::: solution exr:lpcx-strict-pair
1. The objective is $-(x_1 + x_2) \ge -1$ on the feasible set, with equality when $w = 0$. So the optimal vertices are $(1, 0, 0)$ and $(0, 1, 0)$, and the value is $-1$. The dual is $\max y$ with $y \le -1$, $y \le -1$ and $y \le 0$. So $y = -1$ is its only optimal point, and $s = c - A^{\mathsf T} y = (0, 0, 1)$.
2. At $(1, 0, 0)$ we have $x_2 = 0$ and $s_2 = 0$, and at $(0, 1, 0)$ we have $x_1 = s_1 = 0$. Since $y$ is unique, neither vertex is part of a strictly complementary pair. The midpoint $(\frac12, \frac12, 0)$ with $s = (0, 0, 1)$ has $x + s > 0$.
3. By @thm:lpcx-goldman-tucker take a strictly complementary pair $x^*$, $y^*$. For $j \in N$, some optimal $y$ has $s_j > 0$, so complementary slackness gives $x_j = 0$ for each optimal $x$. So $x^*_j = 0$ and $s^*_j > 0$ for $j \in N$. Now let $x$ be optimal with $x_j > 0$ for $j \in B$. Then $x + s^* > 0$, so $x$, $y^*$ is strictly complementary. Conversely, let $x$, $y$ be strictly complementary. For $j \in B$ some optimal $x'$ has $x'_j > 0$, so $s_j = 0$, and $x_j > 0$ follows.
:::

::: solution exr:lpcx-small-delta
1. By @thm:lpcx-diameter, $\Delta(2, n) = n - 2$, which is $0, 1, 2, 3, 4$ for $n = 2, \dots, 6$. The polyhedron of @chk:lpcx-diameter attains $3$ for $n = 5$.
2. Part (1) of @lem:lpcx-recursion gives $\Delta(3, 4) \le \Delta(2, 3) = 1$ and $\Delta(3, 5) \le \Delta(2, 4) = 2$. A tetrahedron has $4$ facets and two adjacent vertices, so $\Delta(3, 4) = 1$. The prism of a triangle and a segment has $5$ facets, and by @exr:lpcx-product its diameter is $1 + 1 = 2$. So $\Delta(3, 5) = 2$.
3. The cube $[0, 1]^3$ has $6$ facets and diameter $3$. @thm:lpcx-diameter gives $\Delta(3, 6) \le 3^{\log_2 3} \approx 5.70$, and a diameter is an integer.
:::

::: solution exr:lpcx-half-ball
1. Here $z = 0$, $Q = I$ and $b = -e_1$. So $z' = e_1/(n + 1)$ and $Q' = \frac{n^2}{n^2 - 1} (I - \frac{2}{n + 1} e_1 e_1^{\mathsf T})$. The vector $e_1$ is an eigenvector with the eigenvalue $\frac{n^2}{n^2 - 1} \cdot \frac{n - 1}{n + 1} = \frac{n^2}{(n + 1)^2}$, and the other $e_i$ have $\frac{n^2}{n^2 - 1}$. So the semi-axes are $\frac{n}{n + 1}$ along $e_1$ and $\frac{n}{\sqrt{n^2 - 1}}$ along the others. By the lemma, $E'$ contains $B^+$.
2. Let the semi-axes be $a$ along $e_1$ and $a_2, \dots, a_n$. The point $e_1$ on the boundary gives $(1 - z)^2 / a^2 = 1$, so $a = 1 - z$. The points $(0, y)$ with $\lVert y \rVert = 1$ give $z^2/a^2 + \sum_i y_i^2 / a_i^2 = 1$ for all such $y$. So all $a_i$ equal one number $\beta$ with $\beta^2 = 1/(1 - z^2/(1 - z)^2) = (1 - z)^2/(1 - 2z)$. The volume is $\omega_n a \beta^{n - 1} = \omega_n (1 - z)^n (1 - 2z)^{-(n - 1)/2}$.
3. Put $g(z) = n \ln(1 - z) - \frac{n - 1}{2} \ln(1 - 2z)$. Then
$$ g'(z) = -\frac{n}{1 - z} + \frac{n - 1}{1 - 2z} = \frac{(n + 1) z - 1}{(1 - z)(1 - 2z)} , $$
which is negative for $z < 1/(n + 1)$ and positive after. So the volume is smallest at $z = 1/(n + 1)$. There $a = \frac{n}{n + 1}$ and $\beta^2 = \frac{n^2}{(n + 1)^2} \cdot \frac{n + 1}{n - 1} = \frac{n^2}{n^2 - 1}$, as in part (1).
:::

::: solution exr:lpcx-random-walks
1. The test `TestRandomPolytopes` builds the systems with the seed of the test. Add a `t.Logf` line to print the numbers. The $20$ polytopes have $14$ to $22$ vertices and $9$ to $13$ facets, since some of the $20$ rows are redundant.
2. The diameters are far below $n - 3$:

| $n$ | polytopes | diameters | $n - 3$ |
| --- | --- | --- | --- |
| $9$ | $2$ | $4, 4$ | $6$ |
| $10$ | $3$ | $4, 4, 5$ | $7$ |
| $11$ | $9$ | $4$ twice, $5$ seven times | $8$ |
| $12$ | $5$ | $5$ each | $9$ |
| $13$ | $1$ | $5$ | $10$ |

This agrees with the theorem of Klee that the Hirsch bound holds in dimension $3$ [@santos2012, Section 1].

3. `Distances` is a breadth-first search. It takes each node from a queue once and looks at its neighbors once, so it costs $O(V + E)$. `Diameter` runs it from each node, so it costs $O(V (V + E))$.
:::

::: solution exr:lpcx-transportation
1. The equations give $x_{2 j} = 1 - x_{1 j}$, and then the second row sum is $n - k$ when the first one is $k$. The conditions $x_{1 j} \ge 0$ and $x_{2 j} \ge 0$ say $0 \le y_j \le 1$. So the map is a bijection onto $S$ with the affine inverse $y \mapsto (y, \mathbf{1} - y)$, and it keeps faces and the graph.
2. Write $S$ with the rows $-y_j \le 0$, $y_j \le 1$, and $\sum_j y_j \le k$ and $-\sum_j y_j \le -k$. If $y \in S$ has two entries in $(0, 1)$, say $y_i$ and $y_l$, then the tight rows vanish on $e_i - e_l$, so they have rank at most $n - 1$ and $y$ is no vertex. If $y$ has one such entry, then $\sum_j y_j$ is not an integer, which is false. So each vertex is a $0/1$ vector with $k$ entries $1$. Conversely, at $y_U$ the rows $y_j \le 1$ for $j \in U$ and $-y_j \le 0$ for $j \notin U$ are tight, and they have rank $n$.
3. At $y_U$ and $y_{U'}$, the common tight rows are $y_j \le 1$ for $j \in U \cap U'$, $-y_j \le 0$ for $j \notin U \cup U'$, and the two rows of the sum. Let $r = \lvert U \setminus U' \rvert = \lvert U' \setminus U \rvert \ge 1$. The unit rows miss the $2r$ coordinates of $U \triangle U'$, and the sum row adds $1$ to the rank. So the rank is $n - 2r + 1$, and by @prop:lpcx-faces it is $n - 1$ exactly when $r = 1$.
4. Each edge exchanges one element of $U$ for one outside, so it changes $\lvert U \setminus U' \rvert$ by at most $1$. So $\delta(y_U, y_{U'}) \ge r$. Exchanging one element of $U \setminus U'$ for one of $U' \setminus U$ at each step reaches $U'$ in $r$ steps. The largest $r$ is $\min(k, n - k)$, so $\delta(T) = \min(k, n - k)$.
:::

::: solution exr:lpcx-hoffman-rate
1. Expand $\lVert x_{k + 1} - p \rVert^2 = \lVert x_k - p \rVert^2 - 2 r a_i^{\mathsf T} (x_k - p) + r^2$. Since $a_i^{\mathsf T} p \le b_i$, we have $a_i^{\mathsf T} (x_k - p) \ge a_i^{\mathsf T} x_k - b_i = r$. So the right side is at most $\lVert x_k - p \rVert^2 - r^2$.
2. Take $p$ as the point of $P$ nearest to $x_k$ (@thm:cvxs-projection). Then part (1) gives $d(x_{k + 1}, P)^2 \le d(x_k, P)^2 - r^2$. Each entry of $(A x_k - b)_+$ is at most $r$, so @thm:lpcx-hoffman gives $d(x_k, P)^2 \le H(A)^2 m r^2$. Together, $d(x_{k + 1}, P)^2 \le (1 - 1/(m H(A)^2)) \, d(x_k, P)^2$. A single row $a_i$ has $\sigma_{\min} = \lVert a_i \rVert = 1$, so $H(A) \ge 1$, and the factor lies in $[0, 1)$.
:::

::: solution exr:lpcx-kalai-kleitman
Put $f(d, n) = n^{\log_2 d + 2}$. We use induction on $n$. For $d = 1$, $\Delta(1, n) \le 1 \le f(1, n)$, and for $n = d$, $\Delta(d, d) = 0$. Let $2 \le d < n$. If $n < 2d$, part (1) of @lem:lpcx-recursion gives $\Delta(d, n) \le f(d - 1, n - 1) \le f(d, n)$. Let $d \le \lfloor n/2 \rfloor$, so $n \ge 4$ and $\log_2 n \ge 2$. Then $f(d, \lfloor n/2 \rfloor) \le (n/2)^{\log_2 d + 2} = f(d, n)/(4d)$ and
$$ f(d - 1, n - 1) \le f(d, n) \, n^{\log_2 (1 - 1/d)} = f(d, n) \Bigl( 1 - \frac1d \Bigr)^{\log_2 n} \le f(d, n) \Bigl( 1 - \frac2d + \frac{1}{d^2} \Bigr) . $$
Part (2) and the induction give $\Delta(d, n) \le f(d, n) (1 - \frac2d + \frac{1}{d^2} + \frac{1}{2d}) + 2$. Now $\frac{1}{d^2} \le \frac{1}{2d}$ for $d \ge 2$, so $1 - \frac2d + \frac{1}{d^2} + \frac{1}{2d} \le 1 - \frac1d$, and the bound is at most $f(d, n) - f(d, n)/d + 2$. Finally $f(d, n) \ge n^2 \ge 4 d^2 \ge 2d$, so $f(d, n)/d \ge 2$, and $\Delta(d, n) \le f(d, n)$.
:::

::: solution exr:lpcx-three-spindle
1. Take an irredundant system, so $I_u = I(u)$ and $I_v = I(v)$ partition the rows. Let $x$ be a vertex other than $u$ and $v$, and put $J_u = I(x) \cap I_u$ and $J_v = I(x) \cap I_v$. If $A_{J_u}$ had rank $3$, then $A_{J_u} z = b_{J_u}$ would have one solution, but $x$ and $u$ both solve it. So $J_u$ and likewise $J_v$ have rank at most $2$. Their union $I(x)$ has rank $3$, so one of them has rank $2$, say $J_u$. Then $I(x) \cap I(u) = J_u$ has rank $2 = 3 - 1$, and $x$ and $u$ are adjacent by @prop:lpcx-faces.
2. If $u$ and $v$ are adjacent, the length is $1$. Else let $U$ be the set of $u$ and its neighbors. $G(P)$ is connected (@lem:lpcx-connected), so a walk from $u$ to $v$ leaves $U$ by an edge $[a, w]$ with $a \in U$ and $w \notin U$. By part (1), $w = v$ or $w$ is adjacent to $v$. So $\delta(u, v) \le 1 + 1 + 1 = 3$. The spindle of @ex:lpcx-step-example attains $3$.
3. For $d = 4$ the ranks of $J_u$ and $J_v$ can be $2$ and $2$, so neither has rank $d - 1 = 3$. Santos calls the polar form of part (2) an easy exercise and reports that all $4$-spindles have length at most $4$ [@santos2012, Sections 1 and 3].
:::

::: solution exr:lpcx-common-facet
1. Take an irredundant system. By @prop:lpcx-facets its rows are the $n$ facets. A vertex has tight rows of rank $d$, so it lies in $d$ facets at least. Since $d + d > n$, two vertices share a facet.
2. Put $k = 2d - n$. For $j < k$ we have $n - j < 2(d - j)$ and $d - j \ge n - d + 1 \ge 2$, so part (1) of @lem:lpcx-recursion applies to $(d - j, n - j)$. Applied $k$ times, it gives $\Delta(d, n) \le \Delta(d - k, n - k) = \Delta(n - d, 2n - 2d)$.
3. In the cube $[0, 1]^d$ with $n = 2d$, the vertices $0$ and $\mathbf{1}$ share no facet.
:::

::: solution exr:lpcx-decision
1. A linear function on a nonempty polytope attains its largest value at a vertex $v$. By @lem:lpcx-vertex-bits, $v = \alpha/\beta$ with $\lvert \alpha_j \rvert, \lvert \beta \rvert < 2^{L_0}$. Write $c_j = p_j/q_j$, so $\lvert p_j \rvert, q_j < 2^{\operatorname{size}(c_j)}$. Then $c^{\mathsf T} v$ has the denominator $\lvert \beta \rvert \prod_j q_j < 2^{L_0 + \operatorname{size}(c)}$. Also $\lvert c^{\mathsf T} v \rvert \le \sum_j \lvert p_j \rvert \lvert v_j \rvert < 2^{L_0} \, n \max_j 2^{\operatorname{size}(c_j)} \le 2^{L_0} 2^{\operatorname{size}(c)}$, since $\operatorname{size}(c) = n + \sum_j \operatorname{size}(c_j)$.
2. Two distinct fractions with denominators below $2^K$ differ by more than $2^{-2K}$. Start with $\mathrm{lo} = -2^K$ and $\mathrm{hi} = 2^K$, so $\mathrm{lo} \le w^* < \mathrm{hi}$. Test $t = (\mathrm{lo} + \mathrm{hi})/2$: the system has a solution if and only if $t \le w^*$. Replace $\mathrm{lo}$ or $\mathrm{hi}$ by $t$. After $3K + 1$ tests, $\mathrm{hi} - \mathrm{lo} = 2^{-2K}$, so $t_1 = \mathrm{lo} > w^* - 2^{-2K}$. Each vertex value below $w^*$ is below $w^* - 2^{-2K}$, so it is below $t_1$.
3. Do the steps of part (2) of the proof of @thm:lpcx-khachiyan on the system $A x \le b$, $c^{\mathsf T} x \ge t_1$, but turn only the rows of $A$ into equations. At the end, $R = \{ x \in P : A_J x = b_J, \ c^{\mathsf T} x \ge t_1 \}$ is not empty, and $R \cap \{ a_i^{\mathsf T} x = b_i \} = \emptyset$ for $i \notin J$. The face $P_J$ of $P$ is a polytope that meets $R$. Let $z$ be a vertex of $P_J$ that maximizes $c^{\mathsf T} x$ on $P_J$. It is a vertex of $P$ by @prop:lpcx-faces, and $c^{\mathsf T} z \ge t_1$, so $c^{\mathsf T} z = w^*$ by part (2), and $z \in R$. A row $i \notin J$ tight at $z$ would put $z$ into an empty set. So $I(z) = J$, $A_J$ has rank $n$, and Gaussian elimination on $A_J x = b_J$ gives $z$. There are $3K + 1 + m$ tests. Each $t$ is a fraction with the denominator $2^{3K + 1}$ at most and absolute value at most $2^K$, so $\operatorname{size}(t) = O(K)$. Each system has the bit size at most $2L + \operatorname{size}(c) + \operatorname{size}(t) + n + 1$. With $K \le L + \operatorname{size}(c)$, all is polynomial.
:::

::: solution exr:lpcx-klee-walkup
Hint. The point $\frac{1}{100} \mathbf{1}$ satisfies all rows strictly, so the dimension is $4$. At $0$ the four rows $x \ge 0$ are tight, so $0$ is a vertex. All four other rows are tight at $(1, 1, 8, 8)$, which is a vertex as well, and no row is tight at both. The direction $e_3$ has $a_i^{\mathsf T} e_3 \le 0$ for each row, so the polyhedron is unbounded. For the facets, find for each row a point where it is the only tight row, and use part (2) of @prop:lpcx-facets.

Solution with the package. `TestKleeWalkup` finds $15$ vertices, the $4$ extreme rays $(0, 1, 6, 3)$, $(1, 0, 3, 6)$, $e_3$ and $e_4$, and $8$ facets. Breadth-first search gives the diameter $5$, and the only pair at distance $5$ is $0$ and $(1, 1, 8, 8)$. The proof that no walk of $4$ edges joins them is this finite search over the graph. The bound of @thm:lpcx-diameter is $(8 - 4)^{\log_2 4} = 16 \ge 5$. The polyhedron breaks only the bound $n - d = 4$ for unbounded polyhedra. The conjecture of Hirsch for polytopes is not touched, since the polyhedron is unbounded.
:::

::: solution exr:lpcx-lean-duality
```lean
import Mathlib

open Matrix

variable {m n : Type*} [Fintype m] [Fintype n]

theorem lpcx_gap (A : Matrix m n ℝ) (b : m → ℝ) (c x : n → ℝ) (y : m → ℝ)
    (hx : A *ᵥ x = b) : (c - Aᵀ *ᵥ y) ⬝ᵥ x = c ⬝ᵥ x - b ⬝ᵥ y := by
  rw [sub_dotProduct, mulVec_transpose, ← dotProduct_mulVec, hx, dotProduct_comm y b]

theorem lpcx_weak_duality (A : Matrix m n ℝ) (b : m → ℝ) (c x : n → ℝ) (y : m → ℝ)
    (hx : A *ᵥ x = b) (hx0 : 0 ≤ x) (hy : Aᵀ *ᵥ y ≤ c) : b ⬝ᵥ y ≤ c ⬝ᵥ x := by
  have h : 0 ≤ (c - Aᵀ *ᵥ y) ⬝ᵥ x :=
    Finset.sum_nonneg fun j _ => mul_nonneg (sub_nonneg.mpr (hy j)) (hx0 j)
  rw [lpcx_gap A b c x y hx] at h
  linarith

theorem lpcx_slackness (A : Matrix m n ℝ) (b : m → ℝ) (c x : n → ℝ) (y : m → ℝ)
    (hx : A *ᵥ x = b) (hx0 : 0 ≤ x) (hy : Aᵀ *ᵥ y ≤ c) (heq : c ⬝ᵥ x = b ⬝ᵥ y) (j : n) :
    x j = 0 ∨ (c - Aᵀ *ᵥ y) j = 0 := by
  have h0 : (c - Aᵀ *ᵥ y) ⬝ᵥ x = 0 := by
    rw [lpcx_gap A b c x y hx, heq, sub_self]
  have hterm : ∀ i ∈ Finset.univ, 0 ≤ (c - Aᵀ *ᵥ y) i * x i :=
    fun i _ => mul_nonneg (sub_nonneg.mpr (hy i)) (hx0 i)
  have hj := (Finset.sum_eq_zero_iff_of_nonneg hterm).mp h0 j (Finset.mem_univ j)
  rcases mul_eq_zero.mp hj with h | h
  · exact Or.inr h
  · exact Or.inl h
```

In `lpcx_gap`, `sub_dotProduct` splits the left side. Then `mulVec_transpose` and `dotProduct_mulVec` move $A$ from $y$ to $x$, and `hx` turns $A x$ into $b$. In the other two theorems the dot product is a sum of the products $s_j x_j \ge 0$. The lemma `Finset.sum_nonneg` gives weak duality. The lemma `Finset.sum_eq_zero_iff_of_nonneg` says that a sum of nonnegative terms is $0$ only if each term is $0$.
:::
