---
title: Solutions
---

## Check yourself

::: answer chk:mpol-opening
1. The formula gives $x_{ab} = \frac12 (1 - \frac13 - \frac13 + \frac13) = \frac13$, and all six other values are $\frac13$. The point is the mixture of the second, the third and the fourth matching with the weights $\frac13$.
2. The cost is $3 - (p + q + r)$. At the corner $(1, 1, 1)$ it is 0. This corner is the perfect matching $\{ad, be, cf\}$, so both minima are 0.
3. The cut consists of this edge $e$. So $x_e \ge 1$, and with the equation at one end $x_e = 1$. The edge is in each perfect matching.
4. The set of all seven vertices is odd, and no edge leaves it. Its inequality is $0 \ge 1$. This holds for any edges.
:::

::: answer chk:mpol-bipartite
1. They are $\begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$ and $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ with the weights $\frac12$. There are no other $2 \times 2$ permutation matrices, and only the first one has a 1 at the place 11. So the mixture is unique.
2. The count gives at least $16 - 7 = 9$. A corner is a permutation matrix, which has 12 zeros.
3. The corners are the matchings: the empty one, the three single edges, and $\{12, 34\}$. As points they are 0, the three unit vectors and $(1, 0, 1)$.
4. For $\theta \le \frac12$ all vertices of $A$ are in $C_\theta$, and no vertex of $B$, since $\frac12 > 1 - \theta$ is false. For $\theta > \frac12$ it is the other way round. So the two sides are the covers that occur, each with two vertices.
:::

::: answer chk:mpol-edmonds
1. The induction needs that $G_1$ and $G_2$ both have fewer vertices than $G$. If $U$ has only one vertex, shrinking $U$ changes nothing, and $G_2 = G$.
2. No. It is the midpoint of the two perfect matchings of the cycle. No value is 0, and there is no odd set with $3 \le \lvert U \rvert \le 1$. So we are in Case 3, but this case needs a corner: the four equations have only the rank 3.
3. Two triangles without an edge between them, with $\frac12$ on each edge.
4. In Case 2, for the point $x^1$: its inequalities are those of the odd subsets of $U$. In Case 3 the odd cycles are excluded by such an inequality.
:::

::: answer chk:mpol-matching
1. Let the triangle be $a, b, c$. The inequality is $x_{ab} + x_{ac} + x_{bc} \le 1$. The fourth edge does not occur in it.
2. Take $z_V = 1$ and all other numbers 0. Each edge lies in $V$, and the value is $\frac{5 - 1}{2} = 2$. A matching with two edges exists.
3. No. Then $\lvert W \rvert = 2 \lvert A \rvert$ is even.
4. Take $z_U = 1$ for both triangles, or $z_V = 1$. The value is 2 in both cases, and there is a matching with two edges. No $y_v$ is positive, so $A$ is empty. The graph has one component with five vertices, and the formula gives $\frac{5 + 0 - 1}{2} = 2$.
:::

::: answer chk:mpol-facets
1. $K_8$ has $7 \cdot 5 \cdot 3 = 105$ perfect matchings, and 15 of them contain the edge 12. So 90 are on the facet.
2. The parts are $\{1\}$, $\{2, 3\}$, $\{4, 5\}$ and $\{6\}$. The matching $\{12, 34, 56\}$ has only 34 in $\delta(U)$ and all three edges in $\delta(W)$.
3. There are three: $x_{12} \ge 0$, $x_{23} \ge 0$ and $x_{12} + x_{23} \le 1$. The last one belongs to the vertex 2, whose two neighbors are not adjacent.
4. The polytope is a point, with the dimension 0, but $\binom22 - 2 = -1$. The two vertices have the same equation. The proof needs three vertices to show that the equations are independent.
:::

::: answer chk:mpol-t-join
1. The path over $a$ has the weight $\frac23$ and the path over $b$ the weight $\frac13$.
2. For $c \ge 0$ the length of a shortest path from $s$ to $t$ is the minimum of $cx$ over all $x \ge 0$ with $x(\delta(U)) \ge 1$ for each set $U$ that contains $s$ and not $t$. A $T$-join with $T = \{s, t\}$ contains such a path.
3. Exactly if the number of the leaves is even. Then each $T$-cut contains an edge, since the tree is connected. If the number is odd, there is no $T$-join, and the system has no solution.
4. The system of @thm:mpol-edmonds for the perfect matchings.
:::

::: answer chk:mpol-separation
1. The path from 0 to 5 in the tree has the edges 01, 12, 24 and 45, and these four split $T$. Their labels are 10, 4, 8, 4. A smallest cut has the capacity 4, in tenths, for example with the set $\{0, 1\}$.
2. A Gomory-Hu tree is made of smallest cuts between two vertices, and flows find them only for capacities that are not negative. A point with a negative value is separated by $x_e \ge 0$.
3. Yes: then each cut has at least the value 1. The other direction is false. The perfect matching $\{12, 34\}$ of $K_4$ has the value 0 on the cut of $\{1, 2\}$, so its tree has a label 0.
4. The tree has $n - 1$ edges and at least two leaves. The edge at a leaf has the cut of one vertex, which has the value 1. So at most $n - 3$ edges can give a violated cut.
:::

::: answer chk:mpol-extension
1. Corner $j$ has the distance 1 from the opposite side and 0 from the two others. So $S$ is the identity matrix with three rows, up to the order. Its rank is 3, so its nonnegative rank is 3 too.
2. Use the 15 perfect matchings: $x = \sum_M \lambda_M \chi^M$, $\sum_M \lambda_M = 1$, and $\lambda_M \ge 0$. These are 15 inequalities.
3. At most 6, the number of the sides. The two rows have an entry 1 where the other one has 0, for the eight corners.
4. The points $(1, 1, 0)$ and $(0, 2, 1)$.
:::

::: answer chk:mpol-computing
1. It is a corner of the program, and it lies in $\operatorname{PM}(G)$. A mixture of two or more perfect matchings is no corner.
2. Without row 1 and column 2 only $B_{21} = 8$ is left. So the number is $4 \cdot 8 / 4 = 8$. It is even, and 12 is not in the lightest matching.
3. Then $\det B = 4 - 4 = 0$. The two matchings have the same weight, and their terms cancel.
4. No. After the last round all odd cut inequalities hold, so the point is a corner of $\operatorname{PM}(G)$.
:::

## Exercises

::: solution exr:mpol-quarter
Take the four rotations: $P_k$ has its ones at the places $(i, j)$ with $j - i \equiv k \pmod 4$, for $k = 0, 1, 2, 3$. Each place belongs to exactly one of them, so the matrix is $\frac14 (P_0 + P_1 + P_2 + P_3)$. A mixture of three permutation matrices has at most $3 \cdot 4 = 12$ positive entries, and we need 16.
:::

::: solution exr:mpol-fractional-triangle
At a corner three independent constraints are tight (@prop:cvxs-extreme-active). If all three sums are 1, then $x = (\frac12, \frac12, \frac12)$. Otherwise some $x_i = 0$, say $x_3 = 0$. The rest is $x_1, x_2 \ge 0$, $x_1 + x_2 \le 1$ and $x_1, x_2 \le 1$. This is a triangle with the corners $(0, 0)$, $(1, 0)$ and $(0, 1)$. A corner of $P$ with $x_3 = 0$ is a corner of this triangle. So the only other candidates are 0 and the three unit vectors. All five points are in $P$, and at each of them three independent constraints are tight.
:::

::: solution exr:mpol-five-cycle
The inequality is $x_1 + \dots + x_5 \le 2$. The corner with $\frac12$ on each edge has the sum $\frac52$. On the face are the five matchings with two edges. Number the edges along the cycle. The matchings are $\{i, i + 2\}$, with the numbers modulo 5. Let $a_i + a_{i+2} = \beta$ hold for all of them. Then $a_{i+4} = \beta - a_{i+2} = a_i$ for each $i$. Steps of 4 modulo 5 reach all edges, so all $a_i$ are equal. Hence only the multiples of the blossom inequality are tight on the face, and it is a facet.
:::

::: solution exr:mpol-square-slack
With the sides and corners in order,
$$ S = \begin{pmatrix} 0 & 0 & 1 & 1 \\ 1 & 0 & 0 & 1 \\ 1 & 1 & 0 & 0 \\ 0 & 1 & 1 & 0 \end{pmatrix} . $$
The first and the third row have the sum $(1, 1, 1, 1)$, and so have the second and the fourth. So the rank is at most 3, and the first three rows are independent. By @thm:mpol-yannakakis the nonnegative rank is the extension complexity of the square. It is at most 4, the number of the sides. If it were at most 3, the square would be the shadow of a polytope with at most three inequalities besides equations, by the argument of Section 6.8. Such a polytope has the dimension at most 2 and at most three corners, but the square has four.
:::

::: solution exr:mpol-neighbors
Each vertex has one edge of $M$ and one of $N$. So $M \cup N$ consists of the common edges and of cycles with edges of $M$ and $N$ in turn. As $M \ne N$, there is at least one cycle.

Let there be exactly one cycle $C$. Give the cost 0 to each edge of $M \cup N$ and the cost 1 to all others. The perfect matchings of cost 0 lie in $M \cup N$. They contain the common edges and one of the two perfect matchings of $C$. So they are $M$ and $N$. The points of $\operatorname{PM}(G)$ with $cx = 0$ form a face, and it is the hull of these two matchings.

Let there be two cycles $C$ and $D$ or more. Then $M' = M \mathbin{\triangle} C$ and $N' = N \mathbin{\triangle} C$ are perfect matchings, and $\chi^{M'} + \chi^{N'} = \chi^M + \chi^N$. They are different from $M$ and $N$ because of $D$. If the segment were a face, it would contain $\chi^{M'}$, since the midpoint of $\chi^{M'}$ and $\chi^{N'}$ is on it. But $\chi^{M'}$ is a corner of the polytope, and the only corners of the segment are its ends.
:::

::: solution exr:mpol-birkhoff-count
<<<<<<< HEAD
A doubly stochastic matrix is known when the block of its first $n - 1$ rows and first $n - 1$ columns is known: the last column follows from the rows, and the last row from the columns. So the map that keeps only the $(n-1) \times (n-1)$ block is injective on $D_n$, and it respects mixtures. By @thm:cvxs-caratheodory the block of a matrix $A \in D_n$ is a mixture of at most $(n-1)^2 + 1$ blocks of permutation matrices. The same mixture of the full permutation matrices is a doubly stochastic matrix with the block of $A$, so it is $A$.
=======
A doubly stochastic matrix is known when its first $n - 1$ rows and columns are known: the last column follows from the rows, and the last row from the columns. So the map that keeps only the $(n-1) \times (n-1)$ block is injective on $D_n$, and it respects mixtures. By @thm:cvxs-caratheodory the block of a matrix $A \in D_n$ is a mixture of at most $(n-1)^2 + 1$ blocks of permutation matrices. The same mixture of the full permutation matrices is a doubly stochastic matrix with the block of $A$, so it is $A$.
>>>>>>> origin/main
:::

::: solution exr:mpol-regular
Put $x_e = \frac1r$. Then $x \ge 0$, and $x(\delta(v)) = 1$ for each $v$. For each odd set $U$ we have $x(\delta(U)) = \lvert \delta(U) \rvert / r \ge 1$. By @thm:mpol-edmonds $x$ is a mixture of perfect matchings. For each edge $e$ the weights of the matchings with $e$ have the sum $x_e = \frac1r > 0$. So at least one perfect matching contains $e$. (The number of the vertices must be even: for an odd number the cut of $V$ is empty.)
:::

::: solution exr:mpol-cubic
Three edges at each vertex give $3n = 2m$, so $n$ is even. Let $U$ be odd. The degrees in $U$ have the sum $3 \lvert U \rvert = 2 \lvert E[U] \rvert + \lvert \delta(U) \rvert$. So $\lvert \delta(U) \rvert$ is odd. It is not 1, because then the only edge of the cut would be a bridge. So it is at least 3. Now @exr:mpol-regular with $r = 3$ gives the claim, with the point $x_e = \frac13$. Parallel edges are allowed.
:::

::: solution exr:mpol-half-integral
Let $x$ be a corner. Look at the graph $G^+$ of the edges with $x_e > 0$, and at a component of $G^+$ with $k$ vertices and $l$ edges. All its values are positive, so the tight constraints that fix them are the $k$ equations of its vertices. They must have the rank $l$ (@prop:cvxs-extreme-active). So $l \le k$. If the component is bipartite, its equations are dependent: the sums of the two sides are equal. Then $l \le k - 1$, and it is a tree. If it is not bipartite, it is connected and contains a cycle, so $l = k$.

If a vertex of the component has only one edge $uv$ in $G^+$, then $x_{uv} = 1$. So $u$ and $v$ have no other edge in $G^+$, and the component is this edge. If each vertex has at least two edges, then $2l \ge 2k$. So $l = k$, each vertex has exactly two edges, and the component is a cycle. It is not bipartite, so it is odd. Along the cycle the values are $t, 1 - t, t, \dots$, and since the length is odd, $t = 1 - t = \frac12$.
:::

::: solution exr:mpol-two-forms
1. Add the equations over $U$. Each edge inside $U$ counts twice and each edge of the cut once: $\lvert U \rvert = 2 x(E[U]) + x(\delta(U))$. So $x(\delta(U)) \ge 1$ means the same as $2 x(E[U]) \le \lvert U \rvert - 1$.
2. Now only $2 x(E[U]) + x(\delta(U)) \le \lvert U \rvert$ holds. So $x(\delta(U)) \ge 1$ implies the blossom inequality. The other direction is false: $x = 0$ satisfies each blossom inequality, but no odd cut inequality.
:::

::: solution exr:mpol-edge-cover
1. Let $F$ be an edge cover. The edges of $F$ that meet $U$ cover the vertices of $U$, and each one covers at most two of them. So there are at least $\lvert U \rvert / 2$ of them, and since $\lvert U \rvert$ is odd, at least $(\lvert U \rvert + 1)/2$. These edges are in $E[U]$ or in $\delta(U)$. The inequalities stay true for mixtures.
2. The integer points of the system are the vectors of the edge covers, so by @cor:pldy-right-system we show that each corner $x$ is an integer point. Let $F$ be the set of the edges with $0 < x_e < 1$, and let $F$ be nonempty. If $F$ contains a cycle, its length is even, and we can add $\varepsilon$ and $-\varepsilon$ in turn, as in @thm:mpol-bipartite. If not, take a longest path in $F$. Its end $u$ has exactly one edge in $F$, so $x(\delta(u))$ is not an integer, and it is greater than 1. The same holds at the other end. So we can add $\varepsilon$ and $-\varepsilon$ in turn along the path, with either sign. In both cases $x$ is a midpoint of two other solutions, and no corner.
3. For the triangle the system is $0 \le x_i \le 1$, $x_i + x_j \ge 1$ for each pair, and $x_1 + x_2 + x_3 \ge 2$ from $U = V$. The conditions for pairs follow from the last one with $x_k \le 1$. Put $y_i = 1 - x_i$. The system becomes $y \ge 0$ and $y_1 + y_2 + y_3 \le 1$, since then also $y_i \le 1$. Its corners are 0 and the unit vectors. So the corners $x$ are the set of all three edges and the three sets of two edges, and these are all edge covers. Without the set $V$ the point $(\frac12, \frac12, \frac12)$ is a corner.
:::

::: solution exr:mpol-rank-side
If $S = TW$ with $r$ columns in $T$, the rank of $S$ is at most $r$. This gives the first inequality. For the second one write $S = S \cdot I_q$ and $S = I_p \cdot S$ with identity matrices. All factors are nonnegative. In @thm:mpol-yannakakis the rows belong to the inequalities and the columns to the points. Take one row for each facet and one column for each corner. Then $\operatorname{xc}(P)$ is at most the number of the facets and at most the number of the corners. (For a polytope with positive dimension each facet inequality is tight somewhere, as the theorem asks. An equation gives two rows with the entries 0.)
:::

::: solution exr:mpol-isolation
Fix the weights of all elements besides $e$. Let $p$ be the smallest weight of a set of $\mathcal{F}$ without $e$, and let $p'$ be the smallest weight of the rest $A \setminus \{e\}$ of a set $A \in \mathcal{F}$ with $e$. If one of the two kinds of sets does not exist, $e$ is never in doubt. Otherwise the lightest sets with $e$ weigh $p' + w_e$ and those without $e$ weigh $p$. They are equal only for $w_e = \alpha_e = p - p'$. Call $e$ *doubtful* if $w_e = \alpha_e$. The number $\alpha_e$ depends only on the other weights, and $w_e$ is independent of them. So $e$ is doubtful with a probability of at most $\frac{1}{2m}$.

If two different sets $A$ and $B$ both have the smallest weight, one of them has an element $e$ that the other one does not have. Then a lightest set with $e$ and a lightest set without $e$ have the same weight, and $e$ is doubtful. So the probability of two lightest sets is at most the sum over all elements, $m \cdot \frac{1}{2m} = \frac12$.
:::

::: solution exr:mpol-join-from-matching
As in the proof of @thm:mpol-t-join we only have to show that a solution $x$ is above a mixture of $T$-joins. Some $N$ exists, since $x$ has finitely many entries. Let $d(v)$ be the number of the edges at $v$ in $G$. A vertex without edges is not in $T$, because its cut is empty, and its set $C_v$ is empty. For all others put $D = \lvert C_v \rvert$. This is $N d(v) \ge 4$, plus 1 if $v \in T$.

1. Let $M$ be a perfect matching of $G'$. The vertices of $C_v$ that are not covered by a copy of an edge are paired within $C_v$. So the number of the copies in $M$ that end in $C_v$ has the parity of $\lvert C_v \rvert$. As $N$ is even, it is odd exactly if $v \in T$. Let $J$ be the set of the edges $e$ of $G$ with an odd number of copies in $M$. Then the degree of $v$ in $J$ is odd exactly if $v \in T$, so $J$ is a $T$-join.
2. Let $\varepsilon = \max_e x_e / N \le \frac1{16}$. The edges inside $C_v$ must give the sum $b_p = 1 - x_e/N$ to an end $p$ of a copy of $e$, and $b_{v^*} = 1$. All these numbers are between $1 - \varepsilon$ and 1. Let $b$ be their average, and give the edge $pq$ the value $\alpha + \beta_p + \beta_q$ with
$$ \alpha = \frac{b}{D - 1}, \qquad \beta_p = \frac{b_p - b}{D - 2} . $$
The numbers $\beta_p$ have the sum 0. So the sum at $p$ is $(D - 1) \alpha + (D - 1) \beta_p - \beta_p = b + (b_p - b) = b_p$. Each value is at least $\frac{1 - \varepsilon}{D - 1} - \frac{2 \varepsilon}{D - 2}$. As $D \ge 4$, we have $\frac{1}{D-2} \le \frac{3/2}{D - 1}$, so the value is at least $\frac{1 - 4 \varepsilon}{D - 1} > 0$.
3. Let $W$ be an odd set of $G'$. Suppose first that some $C_v$ has at least two vertices in $W$ and at least two outside. At least $2 (D - 2)$ of its edges are in the cut, so the cut has at least the value
$$ \frac{2 (D - 2)(1 - 4 \varepsilon)}{D - 1} \ge \frac43 \cdot \frac34 = 1 . $$
Otherwise $W$ splits a set $C_v$ only in such a way that a single vertex $p$ is on one side. The edges of $C_v$ at $p$ have the sum $b_p \ge 1 - \varepsilon$. If two sets are split, the cut has at least the value $2 - 2 \varepsilon \ge 1$. If no set is split, then $W$ is the union of the sets $C_u$ with $u \in U$ for some $U \subseteq V$. Its parity is that of $\lvert U \cap T \rvert$. So this number is odd, and the cut has the value $x(\delta(U)) \ge 1$. Let finally exactly one set $C_v$ be split, with the single vertex $p$. Replace $W$ by its complement if necessary, so that $p \in W$ and the rest of $C_v$ is outside. (The cut stays the same.) If $p = v^*$, the value is at least $b_p = 1$. Let $p$ be an end of a copy of $e = uv$. The edges in $C_v$ give $1 - x_e / N$. If the other end of this copy is outside $W$, the copy adds $x_e / N$. If it is in $W$, then all of $C_u$ is in $W$, and the $N - 1$ other copies of $e$ are in the cut. In both cases the value is at least 1.

For the last case note that all copies of $e$ end in $C_u$ and in $C_v$, and only $p$ lies in $W$ on the side of $v$. So the new point $x'$ is in $\operatorname{PM}(G')$, by @thm:mpol-edmonds. Here $G'$ has an even number of vertices, since otherwise the set of all vertices would be a union of sets $C_u$, and part 3 for $U = V$ would give $0 \ge 1$. Write $x' = \sum_M \lambda_M \chi^M$, and let $J_M$ be the $T$-join of $M$. The sum of $x'$ over the copies of $e$ is $x_e$, and it is the average number of the copies of $e$ in $M$. This number is at least 1 for $e \in J_M$. So $\sum_M \lambda_M \chi^{J_M} \le x$.
:::

::: solution exr:mpol-tree-extension
*Each tree has a solution.* Let $H$ be a spanning tree and $x = \chi^H$. For a vertex $k$ and an edge $ij$ of $H$ put $\lambda_{kij} = 1$ if $j$ is the next vertex after $i$ on the path in $H$ from $i$ to $k$, and $\lambda_{kij} = 0$ otherwise. For edges outside $H$ both numbers are 0. For an edge $ij$ of $H$ exactly one of its ends is nearer to $k$. So $\lambda_{kij} + \lambda_{kji} = 1 = x_{ij}$. Each $i \ne k$ has exactly one next vertex, and $k$ has none. So all equations hold. The set of all $x$ that belong to a solution is convex, so it contains the spanning tree polytope.

*Each solution is in the polytope.* Let $(x, \lambda)$ be a solution. We check the system of @thm:spst-tree-polytope. First $x \ge 0$. Let $U$ be a nonempty set of vertices, and choose $k \in U$. Then
$$ x(E[U]) = \sum_{ij \in E[U]} (\lambda_{kij} + \lambda_{kji}) \le \sum_{i \in U} \sum_j \lambda_{kij} = \lvert U \rvert - 1 . $$
In the middle the sum over $j$ runs over all neighbors of $i$, and it is 1 for $i \ne k$ and 0 for $i = k$. For $U = V$ no term is added, so $x(E) = n - 1$.

The inequalities are $\lambda \ge 0$. There are $n \cdot 2 \lvert E \rvert \le n^2 (n - 1)$ of them.
:::

::: solution exr:mpol-general-facets
A sum of two valid inequalities is tight only where both are tight. So if it gives a facet, both of them are tight on this facet. By the uniqueness each of them is then a multiple of the sum. This is the rule of the hint.

1. The points 0 and $\chi^{\{f\}}$ for the $\lvert E \rvert - 1$ edges $f \ne e$ are on the face, and they are affinely independent.
2. *Enough.* Let $ax = \beta$ hold for all matchings on the face, that is, for all matchings that cover $v$. A single edge $f$ at $v$ gives $a_f = \beta$. Let $g = pq$ be an edge that is not at $v$. If some neighbor $u$ of $v$ is not $p$ or $q$, then $\{uv\}$ and $\{uv, g\}$ are both on the face, and $a_g = 0$. Such a $u$ exists if $v$ has three neighbors, or two that are not adjacent, or if $uv$ is a component. So each equation of the face is a multiple of $x(\delta(v)) = 1$, and the face is a facet.

   *Necessary.* If $v$ has no edge, the face is empty. If $v$ has one neighbor $p$, and $p$ has more edges, then $x_{vp} \le 1$ is the sum of $x(\delta(p)) \le 1$ and $-x_g \le 0$ for the other edges $g$ at $p$. If $v$ has exactly two neighbors $p$ and $q$ and these are adjacent, then $x_{vp} + x_{vq} \le 1$ is the sum of the blossom inequality of the triangle and of $-x_{pq} \le 0$. By the rule none of them gives a facet.
3. Let the facet be the face of $x(E[U]) \le k$ with $k = \frac12(\lvert U \rvert - 1)$. Suppose that for some $p \in U$ the graph $G[U] - p$ has no perfect matching. Each matching on the face has $k$ edges in $E[U]$ and misses only one vertex of $U$ with them. This is never $p$. So $x(\delta(p)) \le 1$ is tight on the facet, and the two inequalities are the same up to a factor. Then the facet is given by a vertex, against the assumption. So $G[U]$ is factor-critical.

<<<<<<< HEAD
   A factor-critical graph is connected. For suppose that it has two or more components. Delete a vertex outside a component $K$. The rest has a perfect matching, so $\lvert K \rvert$ is even. This holds for each component, but $\lvert U \rvert$ is odd. Suppose now that $G[U] - p$ is not connected. It has a perfect matching, so its vertices can be divided into two nonempty even sets $A$ and $B$ without an edge between them. The edges of $E[U]$ are those of $E[A \cup \{p\}]$ and those of $E[B \cup \{p\}]$, and both sets are nonempty. The numbers fit too, since $\frac12 \lvert A \rvert + \frac12 \lvert B \rvert = k$. So the inequality is the sum of the blossom inequalities of $A \cup \{p\}$ and $B \cup \{p\}$, and it gives no facet.
=======
   A factor-critical graph is connected. For suppose that it has two or more components. Delete a vertex outside a component $K$. The rest has a perfect matching, so $\lvert K \rvert$ is even. This holds for each component, but $\lvert U \rvert$ is odd. Suppose now that $G[U] - p$ is not connected. It has a perfect matching, so its vertices can be divided into two nonempty even sets $A$ and $B$ without an edge between them. The edges of $E[U]$ are those of $E[A \cup p]$ and those of $E[B \cup p]$, and both sets are nonempty. The numbers fit too, since $\frac12 \lvert A \rvert + \frac12 \lvert B \rvert = k$. So the inequality is the sum of the blossom inequalities of $A \cup \{p\}$ and $B \cup \{p\}$, and it gives no facet.
>>>>>>> origin/main
4. Let $f \notin E[U]$. At most one end of $f$ is in $U$. Take a perfect matching $N$ of $H - p$, where $p$ is this end, or any vertex of $U$. Then $N$ and $N \cup \{f\}$ are both on the face, so $a_f = 0$. For the second claim let $N$ be a matching with $k$ edges in $H$ that misses $x$ and contains $pz$. Then $N' = (N \setminus \{pz\}) \cup \{px\}$ is a matching with $k$ edges too. From $a\chi^N = a\chi^{N'}$ we get $a_{pz} = a_{px}$.
5. Let $H'$ arise from $H$ when $p$ is split into $p'$ and $p''$. The edges at $p$ with one value $a_1$ go to $p'$, and all others go to $p''$. Both vertices have an edge, and $H - p$ is connected, so $H'$ is connected. It has $\lvert U \rvert + 1$ vertices, an even number.

   *$H'$ has no perfect matching.* If there were one, with the edges $p'x$ and $p''z$, then without $p'x$ it would be a matching of $H$ with $k$ edges that misses $x$ and contains $pz$. By part 4 the edges $px$ and $pz$ would have the same value.

   *Each vertex of $H'$ is missed by some matching with $k$ edges.* A perfect matching of $H - p$ misses $p'$ and $p''$. For $v \ne p$ a perfect matching of $H - v$ is a matching of $H'$ that misses $v$ and one of $p'$ and $p''$.

<<<<<<< HEAD
   So $\nu(H') = k$, and a largest matching leaves exactly two of the $\lvert U \rvert + 1$ vertices of $H'$ free. By @thm:gmat-tutte-berge there is a set $S$ of vertices of $H'$ with $\operatorname{odd}(H' - S) = \lvert S \rvert + 2$. If $S$ contains a vertex $v$, take a matching with $k$ edges that misses $v$. Each odd component of $H' - S$ has a vertex that is free or is matched to a vertex of $S$. At most $\lvert S \rvert - 1$ of them have such a partner, so at least three vertices are free. But only two are. So $S$ is empty, and $H'$ has two odd components. This contradicts that $H'$ is connected.
=======
   So $\nu(H') = k$, two less than $\lvert U \rvert + 1$ vertices are covered. By @thm:gmat-tutte-berge there is a set $S$ of vertices of $H'$ with $\operatorname{odd}(H' - S) = \lvert S \rvert + 2$. If $S$ contains a vertex $v$, take a matching with $k$ edges that misses $v$. Each odd component of $H' - S$ has a vertex that is free or is matched to a vertex of $S$. At most $\lvert S \rvert - 1$ of them have such a partner, so at least three vertices are free. But only two are. So $S$ is empty, and $H'$ has two odd components. This contradicts that $H'$ is connected.
>>>>>>> origin/main

   Hence all edges of $H$ at one vertex have the same value. As $H$ is connected, all its edges have the same value $a_1$. With part 4 the equation $ax = \beta$ is a multiple of $x(E[U]) = k$. So the face is a facet, and by the sums of the parts 1, 2, 3 and the system of @thm:mpol-matching-polytope there are no other facets.
:::

::: solution exr:mpol-forty-points
With `Points(40, seed)` and `Cheapest` of the package `matchpoly` we found:

| seed | first value | last value | rounds | inequalities per round | edges with $\frac12$ in round 1 |
| ---: | ---: | ---: | ---: | --- | ---: |
| 10 | 2101.5 | 2238 | 3 | 4, 2, 0 | 12 |
| 11 | 1839.5 | 2046 | 5 | 4, 2, 2, 2, 0 | 12 |
| 12 | 2216.5 | 2254 | 2 | 4, 0 | 12 |
| 13 | 1973.5 | 2029 | 3 | 4, 1, 0 | 12 |
| 14 | 1950 | 1973 | 2 | 2, 0 | 6 |
| 15 | 2010.5 | 2091 | 4 | 2, 2, 2, 0 | 6 |
| 19 | 2203 | 2203 | 1 | 0 | 0 |
| 20 | 1828.5 | 1945 | 3 | 4, 3, 0 | 12 |

The first value is up to about 10 percent below the last one. In the first round the edges with $\frac12$ form an even number of odd cycles, by @exr:mpol-half-integral. Here they are 6 or 12 edges in triangles, so two or four triangles. Each of them has an odd vertex set with the cut 0, and the search finds these sets first. The number of rounds depends on the points, and we do not bound it here.
:::

::: solution exr:mpol-lean-birkhoff
Mathlib writes the matrix as $\sum_\sigma w_\sigma P_\sigma$ with weights $w_\sigma \ge 0$ of the sum 1. So its cost is the average of the costs of the permutations. If all of them were larger than the average, the average would be larger than itself.

```lean
import Mathlib

open Finset

variable {n : Type*} [Fintype n] [DecidableEq n]

/-- The corners of the polytope of the doubly stochastic matrices. -/
example : Set.extremePoints ℝ (doublyStochastic ℝ n : Set (Matrix n n ℝ))
    = {σ.permMatrix ℝ | σ : Equiv.Perm n} :=
  extremePoints_doublyStochastic

/-- The cost of a permutation matrix is the cost of the permutation. -/
theorem cost_permMatrix (c : Matrix n n ℝ) (σ : Equiv.Perm n) :
    ∑ i, ∑ j, c i j * σ.permMatrix ℝ i j = ∑ i, c i (σ i) := by
  refine sum_congr rfl fun i _ => ?_
  simp [Equiv.Perm.permMatrix, PEquiv.toMatrix_apply, Equiv.toPEquiv_apply]

/-- Some plan with one job for each person costs at most as much as the table `M`. -/
theorem exists_perm_cost_le (c M : Matrix n n ℝ) (hM : M ∈ doublyStochastic ℝ n) :
    ∃ σ : Equiv.Perm n, ∑ i, c i (σ i) ≤ ∑ i, ∑ j, c i j * M i j := by
  obtain ⟨w, hw, hw1, rfl⟩ := exists_eq_sum_perm_of_mem_doublyStochastic hM
  have key : ∑ i, ∑ j, c i j * (∑ σ, w σ • σ.permMatrix ℝ) i j
      = ∑ σ, w σ * ∑ i, c i (σ i) := by
    simp_rw [← cost_permMatrix, Matrix.sum_apply, Matrix.smul_apply, smul_eq_mul, mul_sum]
    rw [sum_congr rfl fun i _ => sum_comm, sum_comm]
    exact sum_congr rfl fun σ _ => sum_congr rfl fun i _ => sum_congr rfl fun j _ => by ring
  rw [key]
  by_contra! h
  set K := ∑ σ, w σ * ∑ i, c i (σ i)
  have h1 : ∑ σ, w σ * K < ∑ σ, w σ * ∑ i, c i (σ i) := by
    obtain ⟨σ, hσ⟩ : ∃ σ, 0 < w σ := by
      by_contra! h0
      have : ∑ σ, w σ ≤ 0 := sum_nonpos fun σ _ => h0 σ
      linarith
    exact sum_lt_sum (fun σ _ => mul_le_mul_of_nonneg_left (h σ).le (hw σ))
      ⟨σ, mem_univ σ, mul_lt_mul_of_pos_left (h σ) hσ⟩
  rw [← sum_mul, hw1, one_mul] at h1
  exact lt_irrefl _ h1
```

The program compiles with the Mathlib of this book. It uses only the usual three axioms.
:::
