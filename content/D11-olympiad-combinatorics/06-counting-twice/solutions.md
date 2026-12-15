---
title: Solutions
---

## Check yourself

::: answer chk:dbc-twice
1. Count the pairs (student, club of the student). By students there are $30 \cdot 4 = 120$, and by clubs $8c$, so there are $c = 15$ clubs. With 7 members a club, $7c = 120$ has no integer solution, so this is impossible.
2. The third equation gives $r = \lambda (n - 1)/(k - 1) = 6/2 = 3$, and the first gives $m = nr/k = 21/3 = 7$. The Fano plane has 7 lines and each point on 3 of them.
3. The line in the direction $(1, 1)$ is $\{(0, 0), (1, 1), (2, 2)\}$, and the line in the direction $(1, 2)$ is $\{(0, 0), (1, 2), (2, 1)\}$. With the row and the column of $(0, 0)$, four lines pass through it, the value $r = 4$ of @ex:dbc-grid.
:::

::: answer chk:dbc-pairs
1. Nine points have $\binom{9}{2} = 36$ pairs, and each chosen set uses 3 of them, so $3m \le 36$ and $m \le 12$. The 12 lines of @ex:dbc-grid meet the bound.
2. For $x = 0, 1, \dots, 7$ the values are $21, 15, 11, 9, 9, 11, 15, 21$. The least is $9 = 3^2$, at $x = 3$ and $x = 4$.
3. Read the shaded cells of @fig:dbc-judges. The pairs with $J_1$ agree on 3, 4, 4 and 4 contestants, with $J_2$, $J_3$, $J_4$ and $J_5$. The pairs $J_2 J_3$, $J_2 J_4$ and $J_2 J_5$ agree on 3, 3 and 1. The pairs $J_3 J_4$, $J_3 J_5$ and $J_4 J_5$ agree on 2, 4 and 4. The total is $32$, and the largest value is $k = 4$.
:::

::: answer chk:dbc-weights
1. The identity has 4 fixed points. A permutation with exactly 3 fixed points would have to fix the fourth number too, so $p_4(3) = 0$. The 6 transpositions have 2 fixed points. The 8 cycles of length 3 have 1. The other 9 permutations, the 3 products of two transpositions and the 6 cycles of length 4, have none. So the values are $9, 8, 6, 0, 1$, with sum 24, and $\sum_k k \, p_4(k) = 8 + 12 + 0 + 4 = 24 = 4!$.
2. $p_4(2) = \binom{4}{2} D_2 = 6 \cdot 1 = 6$, since the only derangement of two numbers swaps them.
3. A cyclic order of $\{1, 2, 3\}$ in $2! = 2$ ways, and any permutation of $\{4, 5, 6\}$ in $3! = 6$ ways, so $12$ permutations.
:::

::: answer chk:dbc-graphs
1. By middles: each of the 8 vertices has $\binom{3}{2} = 3$ cherries, so 24. By ends: two corners of the cube at distance 2 differ in two places of their words, and they have 2 common neighbours, the two words that differ from each in one of those places. Each vertex has 3 vertices at distance 2, so there are $8 \cdot 3/2 = 12$ such pairs, giving $12 \cdot 2 = 24$. Adjacent pairs and pairs at distance 3 have no common neighbour.
2. By middles, $5 \binom{2}{2} = 5$. By ends, the 5 pairs at distance 2 along the cycle have one common neighbour each. The other 5 pairs are adjacent, and they have no common neighbour.
3. The bound is $\frac54 (1 + \sqrt{17}) \approx 6.4$, so at most 6 edges. Two triangles with one common vertex have 5 vertices and 6 edges. Each two vertices have at most one common neighbour, so there is no 4-cycle.
:::

::: answer chk:dbc-families
1. Level $k$ holds $\binom{4}{k}$ sets, each on $k! \, (4 - k)!$ chains, so the sets of the level lie on $\binom{4}{k} k! \, (4 - k)! = 4! = 24$ chains in all. A level is an antichain, and each chain passes through exactly one set of it.
2. Starting each order at 1, the six cyclic orders are $1234$, $1243$, $1324$, $1342$, $1423$, $1432$. The pair $\{1, 2\}$ is an arc of $1234$, $1243$, $1342$ and $1432$, where 1 and 2 are neighbours on the circle. That is 4 orders, and $2! \, 2! = 4$.
3. The three sets $\{1, 2\}$, $\{1, 3\}$, $\{2, 3\}$ meet in pairs, and no element lies in all three. Here $n = 2k$, and the family has $\binom{3}{1} = 3$ sets, the size of a star.
:::

## Exercises

::: solution exr:dbc-table
(a) The table is the incidence matrix of a system with $n = 9$, $k = 3$ and $\lambda = 1$. By the third equation of @prop:dbc-design, $r = \lambda (n - 1)/(k - 1) = 4$. Directly: fix a column $p$; the 8 other columns each share one row with $p$, and each row with a 1 in column $p$ serves 2 of them, so there are $8/2 = 4$ such rows.

(b) Number the point $(x, y)$ as $3x + y$. The rows are the lines $\{0, 1, 2\}$, $\{3, 4, 5\}$, $\{6, 7, 8\}$ (fixed $x$), $\{0, 3, 6\}$, $\{1, 4, 7\}$, $\{2, 5, 8\}$ (fixed $y$), $\{0, 4, 8\}$, $\{1, 5, 6\}$, $\{2, 3, 7\}$ (the direction $(1, 1)$) and $\{0, 5, 7\}$, $\{1, 3, 8\}$, $\{2, 4, 6\}$ (the direction $(1, 2)$). Put a 1 in each row at its three points. The test `TestGrid` of examples/D11/doublecount builds the same table and checks that each pair of columns shares exactly one row.
:::

::: solution exr:dbc-sum-sizes
(a) By sets, $A$ gives $\lvert A \rvert$ pairs. By elements, $i$ lies in the $2^{n-1}$ subsets that are $\{i\}$ together with any subset of the other $n - 1$ elements. So the sum is $n \, 2^{n-1}$.

(b) Count the pairs $(A, \{i, j\})$ with $i \ne j$ both in $A$. By sets, $A$ gives $\binom{\lvert A \rvert}{2}$. By pairs, each of the $\binom{n}{2}$ pairs lies in $2^{n-2}$ subsets. For $n = 3$ the sizes of the eight subsets are $0, 1, 1, 1, 2, 2, 2, 3$, with sum $12 = 3 \cdot 4$, and the values of $\binom{\lvert A \rvert}{2}$ add up to $1 + 1 + 1 + 3 = 6 = 3 \cdot 2$.
:::

::: solution exr:dbc-k33
(a) By middles, the 6 vertices of degree 3 give $6 \cdot 3 = 18$ cherries. By ends, two vertices on the same side have the 3 vertices of the other side as common neighbours, and there are $2 \binom{3}{2} = 6$ such pairs, giving 18. Two vertices on different sides have no common neighbour.

(b) The ends of a cherry are not adjacent, since the Petersen graph has no triangle. So the 30 cherries have their ends among the 30 pairs that are not adjacent. No pair ends two cherries, since that would make a 4-cycle. So each of the 30 pairs ends exactly one cherry, and has exactly one common neighbour.
:::

::: solution exr:dbc-triangles
(a) Count the pairs (triangle, edge of the triangle). By triangles there are $3T$. An edge $uv$ lies in one triangle for each common neighbour $w$ of $u$ and $v$, the triangle $uvw$.

(b) In $K_4$ each of the 6 edges has 2 common neighbours, so the sum is 12, and $K_4$ has $T = 4$ triangles. In the graph of @fig:dbc-cherries the edges $01$, $12$, $23$ and $03$ have one common neighbour each, the edge $02$ has two (1 and 3), and the other four edges have none. The sum is 6, and the graph has the two triangles $012$ and $023$.
:::

::: solution exr:dbc-judges-small
(a) By @prop:dbc-judges with $b = 3$ and $a = 4$, $k \ge 4 \cdot 2/6 = \frac43$, and $k$ is an integer, so $k \ge 2$.

(b) Give the four contestants the ratings (P, P, F), (P, F, P), (F, P, P) and (P, F, F) from the judges $J_1, J_2, J_3$. The pair $J_1 J_2$ agrees only on the first contestant, the pair $J_1 J_3$ only on the second, and the pair $J_2 J_3$ on the third and the fourth. So $k = 2$.
:::

::: solution exr:dbc-chains-between
(a) The chain adds 1 first, then 2 and 3 in some order, then 4 and 5 in some order. That gives $1! \cdot 2! \cdot 2! = 4$ chains.

(b) A maximal chain is an order of the $n$ elements. It passes through $A$ and $B$ exactly when the elements of $A$ come first, then those of $B \setminus A$, then the rest. The three blocks can be ordered in $\lvert A \rvert!$, $(\lvert B \rvert - \lvert A \rvert)!$ and $(n - \lvert B \rvert)!$ ways.
:::

::: solution exr:dbc-cycles-four
The identity has 4 cycles. The 6 transpositions have 3 cycles each. The 8 cycles of length 3 and the 3 products of two transpositions have 2 cycles each. The 6 cycles of length 4 have 1 cycle each. The numbers of permutations are $1 + 6 + 11 + 6 = 24$, and the cycles number $4 + 18 + 22 + 6 = 50$. Also $24 \bigl( 1 + \frac12 + \frac13 + \frac14 \bigr) = 24 + 12 + 8 + 6 = 50$.
:::

::: solution exr:dbc-second-moment
(a) By permutations, a permutation with $k$ fixed points gives $k(k - 1)$ ordered pairs $(i, j)$ of different fixed points. By pairs, the permutations that fix both $i$ and $j$ are the $(n - 2)!$ permutations of the other numbers, and there are $n(n - 1)$ ordered pairs. So the count is $n(n - 1)(n - 2)! = n!$.

(b) $\sum_k k^2 p_n(k) = \sum_k k(k - 1) p_n(k) + \sum_k k \, p_n(k) = n! + n! = 2 \cdot n!$, by (a) and @prop:dbc-fixed-points. Divide by $n!$: $\mathbb{E}[X^2] = 2$ and $\mathbb{E}[X] = 1$, so the variance is $2 - 1 = 1$.
:::

::: solution exr:dbc-steiner
Here $k = 3$ and $\lambda = 1$. The third equation of @prop:dbc-design gives $r = (n - 1)/2$, so $n$ is odd. The second gives $m = \binom{n}{2}/3 = n(n - 1)/6$, so 3 divides $n(n - 1)$, and $n$ leaves the remainder 0 or 1 when divided by 3. An odd $n$ with remainder 0 or 1 modulo 3 leaves the remainder 3 or 1 modulo 6. The Fano plane has $n = 7$, and the grid of @ex:dbc-grid has $n = 9$.
:::

::: solution exr:dbc-inversions
Let $\sigma'$ list the values of $\sigma$ in the opposite order, $\sigma'(i) = \sigma(n + 1 - i)$. The map $\sigma \mapsto \sigma'$ is a bijection, and it is its own inverse. A pair of positions is an inversion of exactly one of $\sigma$ and $\sigma'$, so $\operatorname{inv}(\sigma) + \operatorname{inv}(\sigma') = \binom{n}{2}$. Adding over all $\sigma$ counts each permutation twice, so $2 \sum_\sigma \operatorname{inv}(\sigma) = n! \binom{n}{2}$, and the average is $\frac12 \binom{n}{2} = n(n - 1)/4$.

In terms of a table: the rows are the permutations, the columns are the $\binom{n}{2}$ pairs $i < j$, and a cell holds 1 when the pair is an inversion. The swap of the values $\sigma(i)$ and $\sigma(j)$ shows that each column holds $n!/2$ ones.
:::

::: solution exr:dbc-mantel-sharp
(a) By @ex:dbc-mantel, $e \le n^2/4$. For odd $n$, $n^2/4$ is not an integer, and the largest integer below it is $(n^2 - 1)/4$.

(b) Split the vertices into parts of sizes $\lfloor n/2 \rfloor$ and $\lceil n/2 \rceil$, and join each vertex of one part to each vertex of the other. The graph is bipartite, so it has no triangle, and it has $\lfloor n/2 \rfloor \lceil n/2 \rceil = \lfloor n^2/4 \rfloor$ edges.

(c) Equality $e = n^2/4$ needs $\sum_v \deg(v)^2 = (\sum_v \deg(v))^2/n$. By @lem:dbc-convex this holds only when all degrees are equal, so each degree is $2e/n = n/2$.
:::

::: solution exr:dbc-ekr-star
(a) Each set of the star contains 1, so two sets of the star meet. The sets are $\{1\}$ together with a $(k - 1)$-subset of the other $n - 1$ elements, so there are $\binom{n-1}{k-1}$ of them.

(b) Two disjoint $k$-sets would need $2k$ different elements, more than $n$, so any two $k$-sets meet. There are $\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}$ of them, and $\binom{n-1}{k} \ge 1$ since $k \le n - 1$.

(c) For $n = 2k$, two $k$-sets are disjoint exactly when each is the complement of the other. So any family that holds one set from each pair (set, complement) is intersecting, with $\frac12 \binom{2k}{k} = \binom{2k-1}{k-1}$ sets. Take the star of 1, and replace $\{1, \dots, k\}$ by its complement $\{k + 1, \dots, 2k\}$. For $k \ge 2$ no element lies in all the sets, so the family is not a star.
:::

::: solution exr:dbc-intersecting-all
Pair each subset with its complement. This splits the $2^n$ subsets into $2^{n-1}$ pairs. A set and its complement do not meet, so an intersecting family holds at most one set of each pair. The family of all subsets that contain 1 is intersecting and has $2^{n-1}$ sets.
:::

::: solution exr:dbc-tournament
In a triple, the three games give the three players $0 + 1 + 2$ or $1 + 1 + 1$ wins inside the triple, since the wins add up to 3 and the possible lists are $(2, 1, 0)$ and $(1, 1, 1)$. So a triple that is not cyclic has exactly one player who beats the other two. Count the pairs ($v$, triple in which $v$ beats the other two). By players, $v$ is such a player for each pair of players that it beats, so the count is $\sum_v \binom{s_v}{2}$. By triples, each triple that is not cyclic counts once, and a cyclic triple not at all. So the triples that are not cyclic number $\sum_v \binom{s_v}{2}$, and the rest of the $\binom{n}{3}$ triples are cyclic.
:::

::: solution exr:dbc-random-judges
The bound is $k \ge a(b - 1)/(2b) = 20 \cdot 4/10 = 8$. In one run of 10000 random tables, the least value of $k$ was 10 and the average was about $13.4$, so random tables stay well above the bound. Your numbers depend on the random choices, but they should be close.

The ten columns with exactly two passes among the five judges give each pair of judges 4 agreements: 1 column where both pass, and $\binom{3}{2} = 3$ columns where both fail. Two copies of these ten columns make a table with $a = 20$ and $k = 8$, which meets the bound. In this table every column has $\binom{2}{2} + \binom{3}{2} = 4 = m^2$ agreeing pairs, and every pair of judges has the same number of agreements, so both inequalities of the proof are equalities.
:::

::: solution exr:dbc-imo1989
For each point $P$ of $S$ choose a circle with centre $P$ that passes through at least $k$ points of $S$. Count the triples $(P, \{A, B\})$ where $A \ne B$ are points of $S$ on the chosen circle of $P$.

By centres: each $P$ gives at least $\binom{k}{2}$ pairs, so there are at least $n \binom{k}{2}$ triples.

By pairs: if $A$ and $B$ lie on a circle with centre $P$, then $PA = PB$, and $P$ lies on the perpendicular bisector of $AB$. That line holds at most two points of $S$, since no three points of $S$ lie on a line. So each of the $\binom{n}{2}$ pairs gives at most 2 triples.

Together, $n \binom{k}{2} \le 2 \binom{n}{2}$, that is, $k(k - 1) \le 2(n - 1)$. So $k^2 - k - 2(n - 1) \le 0$, and
$$ k \le \frac12 + \sqrt{\frac14 + 2n - 2} < \frac12 + \sqrt{2n} . $$
:::

::: solution exr:dbc-sperner
(a) For $0 \le k \le n$, $\binom{n}{k} \le \binom{n}{\lfloor n/2 \rfloor}$. So each term of @thm:dbc-lym is at least $1/\binom{n}{\lfloor n/2 \rfloor}$, and $\lvert \mathcal{F} \rvert / \binom{n}{\lfloor n/2 \rfloor} \le 1$.

(b) For even $n$, $\binom{n}{k} < \binom{n}{n/2}$ when $k \ne n/2$. If $\lvert \mathcal{F} \rvert = \binom{n}{n/2}$ and some set of $\mathcal{F}$ had a size other than $n/2$, its term would exceed $1/\binom{n}{n/2}$, and the sum would exceed 1. So all the sets have size $n/2$, and there are $\binom{n}{n/2}$ of them, so $\mathcal{F}$ is the whole level.

(c) The level of size 1, $\{1\}, \{2\}, \{3\}$, and the level of size 2, $\{1, 2\}, \{1, 3\}, \{2, 3\}$. For odd $n$ both middle levels reach the bound.
:::

::: solution exr:dbc-balanced
The values $\binom{x}{2}$ for integers satisfy $\binom{x}{2} - \binom{x - 1}{2} = x - 1$. If $x_i \ge x_j + 2$, the replacement changes the sum by
$$ \Bigl( \binom{x_i - 1}{2} - \binom{x_i}{2} \Bigr) + \Bigl( \binom{x_j + 1}{2} - \binom{x_j}{2} \Bigr) = -(x_i - 1) + x_j = -(x_i - x_j - 1) < 0 . $$
It keeps the total $s$, and it lowers $\sum x_i^2$ by $2(x_i - x_j - 1) > 0$, a positive integer. So the replacements cannot go on forever, and they stop at integers that differ by at most 1, with a smaller or equal value of $\sum \binom{x_i}{2}$. Integers with the sum $qn + r$ that differ by at most 1 are $n - r$ copies of $q$ and $r$ copies of $q + 1$, and they give the right side.

In @ex:dbc-overlap, $s = 35 = 3 \cdot 10 + 5$, so $\sum \binom{x_p}{2} \ge 5 \binom{3}{2} + 5 \binom{4}{2} = 15 + 30 = 45$. Since $45 > 42$, the claim follows again, with more room.
:::

::: solution exr:dbc-bipartite-c4
Let the parts be $L$ and $R$, with $n$ vertices each, and let $e$ be the number of edges. Count the cherries with their middle in $R$. Their ends lie in $L$, and each pair of vertices of $L$ ends at most one of them, so $\sum_{v \in R} \binom{\deg(v)}{2} \le \binom{n}{2}$. The degrees in $R$ add up to $e$, with mean $d = e/n$. By @lem:dbc-convex, $n \binom{d}{2} \le \binom{n}{2}$, that is, $d^2 - d - (n - 1) \le 0$. So $d \le \frac12 (1 + \sqrt{4n - 3})$, and $e = nd \le \frac{n}{2} (1 + \sqrt{4n - 3})$.

For the Fano plane, $n = 7$ gives $\frac72 (1 + 5) = 21$. The incidence graph has 21 edges, one for each 1 of the table. Two lines meet in one point, so two vertices on the side of the lines have one common neighbour, and the graph has no 4-cycle.
:::

::: solution exr:dbc-max-cyclic
The numbers $s_v$ add up to $\binom{n}{2} = nm$, since each game gives one win, so their mean is $m$. By @lem:dbc-convex, $\sum_v \binom{s_v}{2} \ge n \binom{m}{2}$. So the cyclic triples number at most
$$ \binom{2m+1}{3} - (2m + 1) \frac{m (m - 1)}{2} = \frac{(2m + 1) m}{6} \bigl( 2(2m - 1) - 3(m - 1) \bigr) = \frac{(2m + 1) m (m + 1)}{6} = \frac{n (n^2 - 1)}{24} . $$
For $n = 5$ this is 5. Seat the players $0, \dots, 4$ around a circle, and let each player beat the next two. Each $s_v = 2$, so the count gives $10 - 5 \binom{2}{2} = 5$ cyclic triples.
:::

::: solution exr:dbc-unit-distances
Make a graph on the $n$ points, with an edge between two points at distance 1. Two different points $u$ and $w$ have at most two common neighbours, since a common neighbour lies on the circle of radius 1 about $u$ and on the circle of radius 1 about $w$. So the right side of @eq:dbc-cherries is at most $2 \binom{n}{2}$. With the mean degree $d = 2e/n$, @lem:dbc-convex gives $n \binom{d}{2} \le 2 \binom{n}{2}$, that is, $d^2 - d - 2(n - 1) \le 0$. So $d \le \frac12 (1 + \sqrt{8n - 7})$, and $e = nd/2$ gives the bound.
:::

::: solution exr:dbc-kst
Let $e$ be the number of edges and $d = 2e/n$ the mean degree. Count the pairs $(v, T)$ where $T$ is a set of $t$ neighbours of $v$.

By sets: the vertices $v$ with $T \subseteq N(v)$ are the common neighbours of $T$, and they lie outside $T$. There are at most $t - 1$ of them, or they would form a $K_{t,t}$ with $T$. So the count is at most $(t - 1) \binom{n}{t} \le (t - 1) \frac{n^t}{t!}$.

By vertices: the count is $\sum_v \binom{\deg(v)}{t}$. Let $h(x) = \max(x - t + 1, 0)^t$. For an integer $x \ge t - 1$, each of the $t$ factors of $x (x - 1) \cdots (x - t + 1)$ is at least $x - t + 1$, so $\binom{x}{t} \ge h(x)/t!$; for an integer $x < t - 1$ both sides are 0. The function $h$ is convex, as the increasing convex function $y \mapsto y^t$ on $y \ge 0$ applied to the convex function $\max(x - t + 1, 0)$. By Jensen's inequality, $\sum_v h(\deg(v)) \ge n \, h(d)$. So the count is at least $n \, h(d)/t!$.

Together, $n \, h(d) \le (t - 1) n^t$. If $d < t - 1$, then $e < \frac12 (t - 1) n$, and the bound holds. Otherwise $(d - t + 1)^t \le (t - 1) n^{t-1}$, so
$$ d \le (t - 1)^{1/t} n^{1 - 1/t} + (t - 1) , $$
and $e = nd/2$ gives the bound. For $t = 2$ it reads $e \le \frac12 n^{3/2} + \frac12 n$, a little weaker than @prop:dbc-no-c4.
:::
