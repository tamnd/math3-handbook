---
title: Solutions
---

## Check yourself

::: answer chk:zara-opening
1. The sum $\sum_j \binom{c_j}{2}$ is at most 21. For seven columns with 21 ones the least value of this sum is $7 \cdot 3 = 21$, and it occurs only if any two $c_j$ differ by at most 1. Since the mean is 3, all $c_j$ are 3.
2. By @prop:zara-wide with $m = 3$ it is $10 + 3 = 13$.
3. It is the largest number of edges of a bipartite graph with 5 vertices in each class and no $K_{3,3}$.
:::

::: answer chk:zara-matrix
1. It gives $16 \cdot 4 + 16 = 80$.
2. In the count of the pairs $(S, j)$: a set $S$ of $s$ rows lies in at most $t - 1$ columns.
3. The bound for $z(100, 100; 2, 3)$ is $\sqrt 2 \cdot 1000 + 100 \approx 1514.2$. The bound for $z(100, 100; 3, 2)$ is $100 \cdot 100^{2/3} + 200 \approx 2354.4$. The two functions are equal, since we can exchange rows and columns. So $z(100, 100; 3, 2) \le 1514$.
:::

::: answer chk:zara-reiman
1. $\frac{31}{2} (1 + \sqrt{121}) = 186$. It is met, since $31 = 5^2 + 5 + 1$ and 5 is a prime.
2. The Cauchy-Schwarz inequality: every line has the same number of points. The count of pairs: every two points are on exactly one line, and not only on at most one.
3. For $q = 2$ it is $\frac{1}{2} \cdot 2 \cdot 9 = 9 = \operatorname{ex}(7, C_4)$. So the formula of Füredi also holds here, although his theorem asks for $q > 13$.
:::

::: answer chk:zara-norm-graph
1. $N(1 + \sqrt 2) = 1 - 2 = -1 = 4$. The inverse of 4 modulo 5 is 4, so the inverse of $1 + \sqrt 2$ is $4 (1 - \sqrt 2) = 4 + \sqrt 2$. Check: $(1 + \sqrt 2)(4 + \sqrt 2) = 6 + 5 \sqrt 2 = 1$.
2. It needs that $N(X) = 0$ only for $X = 0$. So we may divide by $A_3 + X$ and by $A_i - A_3$, and the coefficient $N(Q)$ of $z^2$ is not zero.
3. It has $125 - 25 = 100$ vertices, with degrees 24 and 23.
:::

::: answer chk:zara-even-cycles
1. By @lem:zara-ab-paths the graph must be bipartite with the two colors as classes. The chord $v_0 v_3$ joins an even and an odd number, so this is possible. The colors alternate, and there are 2 such colorings.
2. The edges at $V_i$ go only to $V_{i-1}$ and $V_{i+1}$. Also $F$ is bipartite, so part 2 of @lem:zara-dense applies and a path of even length has both ends in the same level.
3. For $k = 2$ it gives $16 \, n^{3/2}$. The bound of @thm:tur-kst is $\frac{1}{2} n^{3/2} + \frac{n}{2}$, which is much smaller.
:::

::: answer chk:zara-wenger
1. It has 50 vertices and 125 edges. The bound for $n = 25$ is $\frac{25}{2} (1 + \sqrt{97}) \approx 135.6$, so 135.
2. Vectors $\gamma(z)$ with more than $k$ different values $z$ are dependent, so the steps of a longer cycle can cancel although some directions occur only once.
3. It has no $C_6$, since $3 \le 5$, and no $C_4$. But it has a $C_8$, so its girth is 8.
:::

::: answer chk:zara-exponents
1. The graph contains $C_4$, so the exponent is at least $\frac{3}{2}$ if it exists. It is a subgraph of $K_{3,3}$, so it is at most $\frac{5}{3}$.
2. A graph without $K_{4,7}$ has no $K_{4,t}$, so $\operatorname{ex}(n, K_{4,t}) \ge \operatorname{ex}(n, K_{4,7})$. The upper bound of @thm:tur-kst has the exponent $2 - \frac{1}{4}$ for every $t \ge 4$.
3. The graph $H$ is not bipartite, so its exponent is 2.
:::

::: answer chk:zara-unit-distances
1. The vectors are $(3, 4)$, $(4, 3)$, $(3, -4)$, $(4, -3)$ and their negatives, since $(5, 0)$ is too long for the grid. Each direction gives $2 \cdot 1 = 2$ pairs, together 8.
2. The corners of a square with side 1.
3. Four points with all six distances 1 do not fit into the plane: for two points at distance 1 there are only two points at distance 1 from both, and these have the distance $\sqrt 3$. The proposition does not show it, since $K_4$ has only 4 vertices and contains no $K_{2,3}$.
:::

::: answer chk:zara-computing
1. All three columns are equal, so there is one class. The next row has its ones at the start and shares at most one column with 111, so it is 100 or 000.
2. The first level gives 2 ones and costs nothing. The second level gives 2 ones and costs 2 pairs. In the third level a one costs 2 pairs, and 2 pairs are left, so there is 1 more. The bound is 5.
3. $\binom{100}{3} = 161\,700$.
:::

## Exercises

::: solution exr:zara-four
1. The rows $1100$, $1010$, $1001$, $0111$ have $2 + 2 + 2 + 3 = 9$ ones. Two of the first three rows share only the first column, and each of them shares one column with the last row.
2. The numbers $c_j$ of ones in the columns have the sum 9, and $\sum_j \binom{c_j}{2} \le \binom{4}{2} = 6$. The most equal choice $3, 2, 2, 2$ gives $3 + 1 + 1 + 1 = 6$. In every other choice two of the numbers differ by at least 2. Then a move of a one from the larger column to the smaller one makes the sum smaller. So the other sums are larger than 6.
3. The sum is exactly 6, so each pair of rows occurs in exactly one column. Let the column with 3 ones have them in the rows $a, b, c$, and let $d$ be the last row. The pairs $ad$, $bd$, $cd$ are left for the other three columns. So the matrix is determined up to the order of rows and columns.
:::

::: solution exr:zara-thirteen
1. The bound is $13 \sqrt{13} + 13 \approx 59.87$, so 59. The bound of @thm:zara-reiman is $\frac{13}{2} (1 + \sqrt{49}) = 52$, and it is the true value, since there is a plane of order 3.
2. The bound is $2^{1/3} \cdot 13 \cdot 13^{2/3} + 2 \cdot 13 \approx 1.25992 \cdot 71.8741 + 26 \approx 116.56$, so 116.
:::

::: solution exr:zara-squares-seven
1. The squares are $1, 4, 9 = 2$, so $1, 2, 4$. The nonresidues are $3, 5, 6$.
2. $(2 + \sqrt 3)(1 + 2 \sqrt 3) = 2 + 6 + 5 \sqrt 3 = 1 + 5 \sqrt 3$. The norm of $2 + \sqrt 3$ is $4 - 3 = 1$, so the inverse is the conjugate $2 - \sqrt 3 = 2 + 6 \sqrt 3$. The norm of $1 + 2 \sqrt 3$ is $1 - 12 = -11 = 3$, and the norm of the product is $1 - 75 = -74 = 3 = 1 \cdot 3$.
3. Here $2 = 3^2$. So $(3 + \sqrt 2)(3 - \sqrt 2) = 9 - 2 = 0$, and $3 + \sqrt 2$ has no inverse.
:::

::: solution exr:zara-norm-nine
1. $N(1 + 2 \sqrt 2) = 1 + 4 = 2$. The inverse is $(1 - 2 \sqrt 2)/2 = 2 (1 + \sqrt 2) = 2 + 2 \sqrt 2$. Check: $(1 + 2 \sqrt 2)(2 + 2 \sqrt 2) = 2 + 8 + 6 \sqrt 2 = 1$.
2. Let $g = 1 + \sqrt 2$. Then $g^2 = 3 + 2 \sqrt 2 = 2 \sqrt 2$, $g^3 = 2 \sqrt 2 + 4 = 1 + 2 \sqrt 2$, $g^4 = 8 = 2$. So $g^5 = 2 + 2 \sqrt 2$, $g^6 = \sqrt 2$, $g^7 = 2 + \sqrt 2$ and $g^8 = 1$. All 8 nonzero elements occur. The even powers have the norm 1, and the odd powers have the norm 2.
:::

::: solution exr:zara-six
*Lower bound.* Take a point of the Fano plane and a line through it. The point has 3 ones in its row, and the line has 3 ones in its column, and one of these ones is common. After the deletion $21 - 3 - 3 + 1 = 16$ ones stay in 6 rows and 6 columns.

*Upper bound.* Let a matrix with 17 ones be given. The most equal choice for the 6 columns is five columns with 3 ones and one with 2. So $\sum_j \binom{c_j}{2} \ge 5 \cdot 3 + 1 = 16$. But there are only $\binom{6}{2} = 15$ pairs of rows. So a pair of rows occurs twice, and there is a rectangle. The same holds for more than 17 ones.
:::

::: solution exr:zara-order-three
1. Let $P$ be a point. Each of the other $q^2 + q$ points is on exactly one line through $P$, and each line through $P$ has $q$ of these points. For $q \ge 1$ this gives $(q^2 + q)/q = q + 1$ lines through $P$. For $q = 0$ there is one point and one line. Two different lines cannot share two points, since two points are on only one line. Let $L \ne M$ be lines. If all points of $M$ were on $L$, then $M = L$, since both have $q + 1$ points. So $M$ has a point $P$ that is not on $L$. The $q + 1$ points of $L$ are joined to $P$ by $q + 1$ lines, and they are different, since a line with two points of $L$ is $L$ itself. So they are all the lines through $P$. One of them is $M$, so $M$ meets $L$.
2. The differences of two elements of $\{0, 1, 3, 9\}$ are $\pm 1, \pm 3, \pm 9, \pm 2, \pm 8, \pm 6$. Modulo 13 these are $1, 12, 3, 10, 9, 4, 2, 11, 8, 5, 6, 7$, so each nonzero number occurs exactly once. Let $x \ne y$ be two points. There is exactly one pair $(a, b)$ of elements of $\{0, 1, 3, 9\}$ with $x - y = a - b$. The points are both in the set for $i$ if and only if $i = x - a = y - b$ for such a pair. So exactly one set contains both. There are $13 = 3^2 + 3 + 1$ points and as many sets with 4 points, and the matrix has $13 \cdot 4 = 52$ ones.
3. Delete a point and a line through it. By part 1 the row and the column have 4 ones each, with one in common. So $52 - 4 - 4 + 1 = 45$ ones stay.
:::

::: solution exr:zara-k23
1. Two vertices have at most 2 common neighbors. So with the degrees $d_v$ we get $\sum_v \binom{d_v}{2} \le 2 \binom{n}{2}$. Let $e = e(G)$. By the Cauchy-Schwarz inequality $\sum_v d_v^2 \ge 4 e^2/n$, and $\sum_v d_v = 2e$. So $\frac{4 e^2}{n} - 2e \le 2 n (n - 1)$, that is, $e^2 - \frac{n}{2} e - \frac{n^2 (n - 1)}{2} \le 0$. The larger root is
$$ \frac{1}{2} \left( \frac{n}{2} + \sqrt{\frac{n^2}{4} + 2 n^2 (n - 1)} \right) = \frac{n}{4} \left( 1 + \sqrt{8n - 7} \right) . $$
2. For $n = 4$ the bound is $1 + 5 = 6$, the number of edges of $K_4$, and $K_4$ has too few vertices for $K_{2,3}$. The rook's graph has degree 6, so it has $16 \cdot 6/2 = 48$ edges, and the bound is $4 (1 + 11) = 48$. Two cells in the same row have the other two cells of the row as their common neighbors, and two cells in the same column behave in the same way. Two cells in different rows and columns have the other two corners of their rectangle in common. So the graph has no $K_{2,3}$.
:::

::: solution exr:zara-paths
We use induction on $n$. If $n \le k$, then $e \le \binom{n}{2} \le \frac{(k-1) n}{2}$. Let $n > k$, and let the claim be true for smaller graphs. If $G$ is not connected, add the bounds for its components. Let $G$ be connected. For $k = 1$ there is no edge at all, so let $k \ge 2$ and $n \ge 3$.

Suppose first that a vertex $v$ has degree at most $\frac{k-1}{2}$. Delete it. The rest has at most $\frac{(k-1)(n-1)}{2}$ edges, and the claim follows.

Suppose now that all degrees are at least $\frac{k}{2}$. Let $v_0 v_1 \dots v_\ell$ be a longest path. It has $\ell \le k - 1$ edges, and $\ell \ge 2$, since $G$ is connected with at least 3 vertices. All neighbors of $v_0$ and of $v_\ell$ are on the path. Let $I$ be the set of the $i$ with $0 \le i \le \ell - 1$ such that $v_0 v_{i+1}$ is an edge, and $J$ the set of these $i$ such that $v_i v_\ell$ is an edge. Then $\lvert I \rvert + \lvert J \rvert \ge \frac{k}{2} + \frac{k}{2} = k > \ell$, so there is an $i$ in both. Then $v_0 v_{i+1} v_{i+2} \dots v_\ell v_i v_{i-1} \dots v_0$ is a cycle through all $\ell + 1$ vertices of the path. Since $\ell + 1 \le k < n$ and $G$ is connected, an edge joins the cycle to a vertex outside. Start there and go around the cycle: this path has $\ell + 1$ edges, a contradiction.

For equality take $n/k$ disjoint copies of $K_k$. A path stays in one copy, so it has at most $k - 1$ edges, and the number of edges is $\frac{n}{k} \binom{k}{2} = \frac{(k-1) n}{2}$.
:::

::: solution exr:zara-trees
1. Order the vertices of $T$ as $x_0, x_1, \dots, x_k$ such that each $x_i$ with $i \ge 1$ has exactly one neighbor among the earlier ones. Place $x_0$ at any vertex. When $x_i$ comes, its earlier neighbor is at a vertex $v$ with at least $k$ neighbors. At most $i - 1 \le k - 1$ of these are used, since $v$ itself is one of the $i$ used vertices. So there is a free neighbor for $x_i$.
2. Let $G$ have $n$ vertices and at least $(k - 1) n$ edges. By part 1 of @lem:zara-dense with $a = k - 1 > 0$ it has a subgraph in which each degree is at least $k$. This subgraph contains $T$.
3. The complete graph $K_k$ has all degrees $k - 1$, and it has fewer vertices than $T$.
:::

::: solution exr:zara-loops
1. The condition is $N(2A) = a^2$. For each of the $p - 1$ values $a$ the number $a^2$ is not zero, so by @lem:zara-norm there are $p + 1$ elements $X$ with $N(X) = a^2$. Each has the form $X = 2A$ for exactly one $A$. This gives $(p - 1)(p + 1) = p^2 - 1$ vertices.
2. By the proof of @thm:zara-norm-graph the degree of a vertex is $p^2 - 1$, and it is one less for a vertex with a loop. So the sum of the degrees is $(p^3 - p^2)(p^2 - 1) - (p^2 - 1) = (p^2 - 1)(p^3 - p^2 - 1)$. Half of it is $\frac{1}{2} \cdot 8 \cdot 17 = 68$ for $p = 3$ and $\frac{1}{2} \cdot 48 \cdot 293 = 7032$ for $p = 7$.
:::

::: solution exr:zara-eight-cycle
1. The vectors $\gamma(z)$ and $\gamma(w)$ are independent, so the four points are different. From each point to the next one the step is $t \, \gamma(z)$, $s \, \gamma(w)$, $-t \, \gamma(z)$, $-s \, \gamma(w)$. So two consecutive points are on a line with an allowed direction. The two lines with the direction $\gamma(z)$ are different, since $s \, \gamma(w)$ is not a multiple of $\gamma(z)$. The same holds for the other two lines. So there are four different points and four different lines, and they form a $C_8$.
2. Let a $C_8$ have the steps $t_1 \gamma(z_1), \dots, t_4 \gamma(z_4)$. By the proof of @thm:zara-wenger, which needs $4 \le k$ here, each value among the $z_i$ occurs at least twice, and neighbors differ. So $z_1 = z_3$ and $z_2 = z_4$ with $z_1 \ne z_2$, and the sums $t_1 + t_3$ and $t_2 + t_4$ are 0. So the points form a parallelogram as in part 1. We choose a first point in $p^k$ ways, $(z_1, z_2)$ in $p (p - 1)$ ways and $(t_1, t_2)$ in $(p - 1)^2$ ways. Each $C_8$ occurs 8 times: with 4 first points and 2 directions of travel. So there are $\frac{1}{8} p^{k+1} (p - 1)^3$ cycles.
:::

::: solution exr:zara-rhombus
1. The points $a$ and $c$ are both at distance 1 from $b$ and from $d$. So they are the two common points of the circles with radius 1 around $b$ and $d$. The figure of the two circles does not change if we turn it by half a turn around the midpoint of $bd$. This turn exchanges $b$ and $d$, and it exchanges $a$ and $c$, since no common point is the midpoint: otherwise $a = c$ would be the only common point. So the midpoints of $ac$ and $bd$ are equal, which says $a + c = b + d$.
2. Choose the vectors one after the other. If the $2^{j}$ sums of the first $j$ vectors are different, then $v_{j+1}$ must not be a difference of two of these sums. This excludes finitely many vectors, and there are infinitely many vectors of length 1. The sums for $S$ and for $S \cup \{i\}$ with $i \notin S$ have the distance 1. There are $k \, 2^{k-1} = \frac{1}{2} n \log_2 n$ such pairs.
:::

::: solution exr:zara-forest
1. *Lower bound.* If a vertex of $H$ has degree at least 2, then a graph with $\lfloor n/2 \rfloor$ disjoint edges has no $H$. Otherwise $H$ has two disjoint edges, and a star with $n - 1 \ge \lfloor n/2 \rfloor$ edges has no $H$. *Upper bound.* Since $H$ has at least two edges, $h \ge 3$. Add edges between the components of $H$ until it is a tree $T$ with $h$ vertices and $k = h - 1 \ge 2$ edges. A graph without $H$ has no $T$, so by @exr:zara-trees it has fewer than $(k - 1) n = (h - 2) n$ edges.
2. *Lower bound.* Let $n \ge s$. Take $s - 1$ vertices and join each of them to all other vertices. Every edge meets one of the $s - 1$ vertices, so there are no $s$ disjoint edges. There are at least $(s - 1)(n - s + 1)$ edges. *Upper bound.* Let $G$ have no $s$ disjoint edges, and take the largest possible number $m \le s - 1$ of disjoint edges. Let $U$ be the set of their $2m$ ends. No edge joins two vertices outside $U$. Let $ab$ be one of the $m$ edges. If $a$ and $b$ have different neighbors $a'$ and $b'$ outside $U$, then $aa'$ and $bb'$ in place of $ab$ give $m + 1$ disjoint edges, a contradiction. So one of $a$, $b$ has no neighbor outside $U$, or both have the same single neighbor there. In both cases at most $n + 1$ edges go from $a$ and $b$ to the outside. So $e(G) \le \binom{2m}{2} + m (n + 1) \le \binom{2s}{2} + (s - 1)(n + 1)$. After division by $n$ both bounds tend to $s - 1$.
3. A graph has no star with $s$ edges if and only if all degrees are at most $s - 1$. So $\operatorname{ex}(n, H) \le \frac{(s-1) n}{2}$. For $n = js + i$ with $0 \le i < s$ take $j$ disjoint copies of $K_s$, which have $j \binom{s}{2} \ge \frac{(s-1)(n - s)}{2}$ edges. So the limit is $\frac{s-1}{2}$. The forest of part 2 has the same number of edges, but its limit is twice as large.
:::

::: solution exr:zara-unit-four-thirds
1. The sum over all circles of the number of points of $P$ on the circle is $2U$. Leave out the circles with at most two points. This loses at most $2n$ from the sum. On each other circle join consecutive points by arcs. A circle with $j \ge 3$ points gives $j$ arcs between different pairs, so there are at least $2U - 2n$ arcs. Two points are on at most two circles with radius 1, so each pair is joined by at most two arcs. Keep one arc for each pair that is joined. These at least $U - n$ arcs are the edges of a graph on $P$. Two circles have at most two common points, so there are at most $2 \binom{n}{2} \le n^2$ crossing pairs of edges. As in @exr:altr-unit-circles, the crossing number of the graph is at most this number.
2. Let $m \ge U - n$ be the number of edges. If $m < 4n$, then $m \le 4 n^{4/3}$. If $m \ge 4n$, then @thm:altr-crossing-lemma gives $\frac{m^3}{64 n^2} \le n^2$, so $m \le (64 n^4)^{1/3} = 4 n^{4/3}$. In both cases $U \le 4 n^{4/3} + n \le 5 n^{4/3}$.
3. The square of the distance between a point of the first kind and a point of the second kind is $\frac{1}{2} (\cos^2 \alpha + \sin^2 \alpha) + \frac{1}{2} (\cos^2 \beta + \sin^2 \beta) = 1$. Take $\lfloor n/2 \rfloor$ points of the first kind and $\lceil n/2 \rceil$ of the second kind. This gives $\lfloor n/2 \rfloor \lceil n/2 \rceil = \lfloor n^2/4 \rfloor$ pairs.
:::

::: solution exr:zara-theta
Let $G$ have $n$ vertices and at least $30 \, n^{4/3}$ edges, and suppose that it has no $\theta_{3,3}$. A bipartite subgraph with at least half of the edges has at least $15 \, n^{1/3} \cdot n$ edges. By part 1 of @lem:zara-dense it has a subgraph $G'$ with all degrees larger than $\delta = 15 \, n^{1/3}$. Take the levels from a vertex $x$ of $G'$.

1. Suppose there are at least $3 (\lvert V_1 \rvert + \lvert V_2 \rvert)$ edges between $V_1$ and $V_2$. By @lem:zara-dense a subgraph $D$ of this graph has all degrees at least 4. Let $y \in V_1$ be a vertex of $D$, and let $b_1, b_2, b_3 \in V_2$ be neighbors of $y$ in $D$. Each $b_i$ has at least 3 neighbors in $V_1$ other than $y$. So we can choose different $a_1, a_2, a_3 \ne y$ such that $a_i$ is adjacent to $b_i$. The three paths $x a_i b_i y$ form a $\theta_{3,3}$, a contradiction.
2. Suppose that $v \in V_3$ has neighbors $b_1, b_2, b_3 \in V_2$ with three different parents $a_1, a_2, a_3$. Then the paths $x a_i b_i v$ form a $\theta_{3,3}$.
3. Suppose there are at least $6 (\lvert V_2 \rvert + \lvert V_3 \rvert)$ edges between $V_2$ and $V_3$. For each $v \in V_3$ keep only the edges to the neighbors with one of the at most two parents, the one that gives more edges. At least $3 (\lvert V_2 \rvert + \lvert V_3 \rvert)$ edges stay, so there is a subgraph $D$ with all degrees at least 4. Let $y \in V_2$ be a vertex of $D$ with the parent $a$, and let $v_1, v_2, v_3 \in V_3$ be neighbors of $y$ in $D$. All neighbors of $v_i$ in $D$ have the same parent as $y$, that is, $a$. Each $v_i$ has at least 3 neighbors in $D$ other than $y$, so we can choose different $b_1, b_2, b_3 \ne y$ such that $b_i$ is adjacent to $v_i$. The paths $a b_i v_i y$ form a $\theta_{3,3}$, a contradiction.
4. Let $m = n^{1/3} \ge 1$, so $\delta = 15m$. We have $\lvert V_1 \rvert > \delta$. The edges at $V_1$ give $\delta \lvert V_1 \rvert < \lvert V_1 \rvert + 3 (\lvert V_1 \rvert + \lvert V_2 \rvert)$, so $\lvert V_2 \rvert > \frac{\delta - 4}{3} \lvert V_1 \rvert \ge \lvert V_1 \rvert$. The edges at $V_2$ give $\delta \lvert V_2 \rvert < 3 (\lvert V_1 \rvert + \lvert V_2 \rvert) + 6 (\lvert V_2 \rvert + \lvert V_3 \rvert) \le 12 \lvert V_2 \rvert + 6 \lvert V_3 \rvert$, so $\lvert V_3 \rvert > \frac{\delta - 12}{6} \lvert V_2 \rvert$. Since $15m - 12 \ge 3m$ and $15m - 4 \ge 11m$, we get $\lvert V_3 \rvert > \frac{3m}{6} \cdot \frac{11m}{3} \cdot 15m > m^3 = n$. This is impossible.
:::

::: solution exr:zara-girth-deletion
1. The mean number of edges is $p \binom{n}{2}$, which is $\frac{1}{2} n^{1 + b}$ up to a factor that tends to 1. By @prop:altr-short-cycles the mean number of cycles of length $2k$ is $\frac{1}{4k} n^{2kb}$ up to such a factor. The second is smaller for large $n$ if $2kb < 1 + b$, that is, if $b < \frac{1}{2k-1}$, and also for $b = \frac{1}{2k-1}$, since $\frac{1}{4k} < \frac{1}{2}$. If $b > \frac{1}{2k-1}$, then the quotient of the number of cycles and the number of edges tends to infinity. The method removes one edge for each cycle, so its bound for the edges that stay is negative. For $n^{1 + 1/k}$ edges we need $b = \frac{1}{k}$, which is larger than $\frac{1}{2k-1}$ for $k \ge 2$. So the best exponent that the method gives is $1 + \frac{1}{2k-1}$.
2. Suppose that the graph has at least $(n^{1/k} + 1) n$ edges. By @lem:zara-dense it has a subgraph with all degrees larger than $n^{1/k} + 1$. Take the levels $V_i$ from a vertex $x$ of this subgraph. Let $0 \le i \le k - 1$. An edge inside $V_i$ would give a cycle of length at most $2i + 1 \le 2k$. A vertex of $V_{i+1}$ with two neighbors in $V_i$ would give a cycle of length at most $2i + 2 \le 2k$. So each vertex of $V_i$ has at most one neighbor in $V_{i-1}$, none in $V_i$, and more than $n^{1/k}$ in $V_{i+1}$, and different vertices of $V_i$ have different neighbors in $V_{i+1}$. So $\lvert V_{i+1} \rvert > n^{1/k} \lvert V_i \rvert$, and $\lvert V_k \rvert > n$. This is a contradiction.
:::

::: solution exr:zara-equality-graph
1. The adjacency matrix of $G$ has $2 e(G) = \frac{n}{2} (1 + \sqrt{4n - 3})$ ones and no rectangle. By @thm:zara-reiman it is the incidence matrix of a projective plane. So each two rows share exactly one column, which says that each two vertices have exactly one common neighbor. All columns have the same number $q + 1$ of ones, so all degrees are equal.
2. For $n = 1$ the bound is $\frac{1}{2}$, so equality is not possible, and for $n = 2$ the two vertices have no common neighbor. Let $n \ge 3$. By part 1 the graph $G$ is a friendship graph, and @thm:srg-friendship says that it is a windmill graph: some triangles that share one vertex. If there are two or more triangles, then the common vertex has degree at least 4 and the others have degree 2. All degrees are equal, so there is one triangle. For $K_3$ the bound is $\frac{3}{4} (1 + 3) = 3$, and equality holds.
3. The entry of $M^2 = M M^{\mathsf T}$ for two rows is the number of columns that they share. So $M^2 = J + qI$, where $J$ is the matrix of ones and $n = q^2 + q + 1$. The vector of ones is an eigenvector of $M$ with the eigenvalue $q + 1$. Every eigenvector $v$ that is orthogonal to it has $Jv = 0$, so $M^2 v = qv$ and its eigenvalue is $\sqrt q$ or $-\sqrt q$. So the trace of $M$ is $q + 1 + j \sqrt q$ for a whole number $j$. The trace is a whole number and $\sqrt q$ is irrational, so $j = 0$. The trace is the number of ones on the diagonal, so this number is $q + 1$.
4. Replace the ones on the diagonal by zeros. The result is the adjacency matrix of a graph without $C_4$. The number of edges is $\frac{1}{2} \left( (q + 1)(q^2 + q + 1) - (q + 1) \right) = \frac{1}{2} q (q + 1)^2$. For a prime $q$ and the matrix of the polarity from @thm:tur-polarity this is the polarity graph.
:::

::: solution exr:zara-triples
The function `Triples` of the package counts them. Of the $\binom{100}{3} = 161\,700$ triples, 44 620 have no common neighbor, 37 832 have one and 79 248 have two. The check: 24 vertices have degree 23 and 76 have degree 24, so there are $24 \binom{23}{3} + 76 \binom{24}{3} = 42\,504 + 153\,824 = 196\,328$ pairs of a vertex and three of its neighbors. This is $37\,832 + 2 \cdot 79\,248$.

With $N(A - B) = ab$ no vertex has a loop, so all 100 vertices have the degree 24, and there are 1200 edges in place of 1188. Now 43 300 triples have no common neighbor, 34 400 have one and 84 000 have two. The check is $100 \binom{24}{3} = 202\,400 = 34\,400 + 2 \cdot 84\,000$. Again no triple has three.
:::

::: solution exr:zara-lean
For part 1, write the condition for each of the nine rectangles as $M_{ij} + M_{ij'} + M_{i'j} + M_{i'j'} \le 3$. Each entry is in 4 of the 9 rectangles. So the sum of the nine conditions is $4S \le 27$ for the number $S$ of ones, and $S \le 6$. The tactic `omega` finds this.

```lean
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.LinearAlgebra.Matrix.Notation
import Mathlib.Tactic.NormNum

/-- A matrix of zeros and ones with 3 rows and 3 columns and without a rectangle
has at most 6 ones. -/
example (M : Matrix (Fin 3) (Fin 3) ℕ) (h01 : ∀ i j, M i j ≤ 1)
    (h : ∀ i i' j j', i < i' → j < j' →
      ¬ (M i j = 1 ∧ M i j' = 1 ∧ M i' j = 1 ∧ M i' j' = 1)) :
    ∑ i, ∑ j, M i j ≤ 6 := by
  have key : ∀ i i' j j', i < i' → j < j' → M i j + M i j' + M i' j + M i' j' ≤ 3 := by
    intro i i' j j' hi hj
    have := h i i' j j' hi hj
    have := h01 i j
    have := h01 i j'
    have := h01 i' j
    have := h01 i' j'
    omega
  have a := fun i i' hi => key i i' 0 1 hi (by decide)
  have b := fun i i' hi => key i i' 0 2 hi (by decide)
  have c := fun i i' hi => key i i' 1 2 hi (by decide)
  have := a 0 1 (by decide)
  have := a 0 2 (by decide)
  have := a 1 2 (by decide)
  have := b 0 1 (by decide)
  have := b 0 2 (by decide)
  have := b 1 2 (by decide)
  have := c 0 1 (by decide)
  have := c 0 2 (by decide)
  have := c 1 2 (by decide)
  simp only [Fin.sum_univ_three]
  omega

/-- Six ones are possible. -/
example : ∃ M : Matrix (Fin 3) (Fin 3) ℕ, (∀ i j, M i j ≤ 1) ∧
    (∀ i i' j j', i < i' → j < j' →
      ¬ (M i j = 1 ∧ M i j' = 1 ∧ M i' j = 1 ∧ M i' j' = 1)) ∧
    ∑ i, ∑ j, M i j = 6 :=
  ⟨!![1, 1, 0; 0, 1, 1; 1, 0, 1], by simp [Fin.forall_fin_succ], by simp [Fin.forall_fin_succ],
    by simp [Fin.sum_univ_three]⟩
```

For part 2, there are $\binom{n}{2}^2$ rectangles, and each entry is in $(n - 1)^2$ of them. So $(n - 1)^2 S \le 3 \binom{n}{2}^2$, that is, $S \le \frac{3}{4} n^2$. This is far from the order $n^{3/2}$. For $n = 3$ it gives 6 after rounding, but for $n = 4$ it gives 12, and the truth is 9.
:::
