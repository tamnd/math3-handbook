---
title: Solutions
---

## Check yourself

::: answer chk:trsp-opening
1. The steps are $5 + 4 + 4 + 8 + 4 + 6 + 5 + 6 = 42$ km.
2. Eight radii of 2 give $2 \cdot 16 = 32$ km.
3. The distance AB is 5, and the disks of A and B would need $4 + 2 = 6$. The same is true for AH.
4. It has 41, 42 or 43 km.
:::

::: answer chk:trsp-first
1. ABCD costs $3 + 3 = 6$, ACBD costs $5 + 3 = 8$, and ABDC costs 6. So ABCD and ABDC are the best ones.
2. The costs are written into the instance. If their numbers were too long, it would take more than polynomial time to write them down, and the test for Hamiltonian cycles would not be polynomial.
3. The tour is A, B, C, D, E. The step from C to D replaces C, B, D, and the step from D to E replaces D, A, E.
4. The best tour without its most expensive edge is a spanning tree, so $90 \le \frac{9}{10} \operatorname{opt}$ and $\operatorname{opt} \ge 100$. The doubled tree gives $\operatorname{opt} \le 180$.
:::

::: answer chk:trsp-christofides
1. Only the two ends of the path have an odd degree. The matching is the edge between them, and the algorithm returns the path, closed by this edge.
2. All leaves have the degree 1, and the center has the odd degree $n - 1$. So all $n$ vertices are in $S$, and $M$ has $n/2$ edges.
3. In both uses of @lem:trsp-shortcut: a shortcut from the Euler circuit to the tour can be more expensive, and the closed walk on $S$ can cost more than the best tour.
4. We have $150 \le (\frac32 - \frac{1}{100}) \operatorname{opt}$, so $\operatorname{opt} \ge 150 / 1.49 > 100.6$ km.
:::

::: answer chk:trsp-subtour
1. Yes. Each degree is $3 \cdot \frac23 = 2$. A cut with one vertex on a side has the value 2, and a cut with two vertices on each side has four edges and the value $\frac83$.
2. There are three tours on four vertices, and each pair is in two of them. The mixture with the weight $\frac13$ for each tour gives $\frac23$ to each pair.
3. No. It costs $18 + 20 = 38$, and the smallest cost with the degree equations only is 36.
4. For AC the sum is $3 + 3 = 6$. For DE it is $1 + 2 + 1 = 4$, for CD it is $3 + 1 + 1 = 5$, and for FG it is $2 + 3 + 1 = 6$. All four are equal to the distances.
:::

::: answer chk:trsp-milestone
1. A tour without one edge is a path, and this is a spanning tree. There are five such paths. Give each the weight $\frac15$. Each edge of the tour is in four of them, so it gets $\frac45$.
2. For $U = V$ the cut is empty, and $\frac12 x$ has the value 0 there. This is no violation, because $\lvert V \cap S \rvert = \lvert S \rvert$ is even and the system has no inequality for $V$.
3. We have $z_e = \frac34 \cdot \frac23 = \frac12$. A set with three vertices has three edges inside, so $z(E[U]) = \frac32 \le 2$.
4. We know $1250 \le \operatorname{opt} \le 1300$. The theorem says that the tour costs at most $1.49 \cdot 1250 = 1862.5$ km. This adds nothing here.
:::

::: answer chk:trsp-held-karp
1. The cheapest tree on the other seven towns has the edges BE, BH, DE, AB, BC, CF with 27 km. The two cheapest edges at G are GD and GF. The sum is $27 + 4 + 6 = 37$.
2. Not at all. Each one-tree has $n$ edges, so its new cost grows by $20 n$, and we subtract $20 n$ again.
3. With the price 3 at D and $-3$ at H, the edges CD and CH cost 8 and 6. The cheapest one-tree is EH, CF, CH, DE, GF, GD with $1 + 5 + 6 + 7 + 6 + 7 = 32$. The prices have the sum 0, so the bound is 32. It is better than 28, and we have a best tour after two rounds.
4. Yes. Let $n \ge 4$, and give a very high price $P$ to one town $v \neq s$ and the price 0 to all others. Then $v$ has the degree 1 in each cheapest one-tree. So $L(p) = c(B) - P$ for this one-tree $B$, and this is as negative as we like.
:::

::: answer chk:trsp-gap
1. Let $m_i$ be the middle vertex of $P_i$. The walk $a_1, m_1, b_1, b_3, m_3, b_3, b_2, m_2, a_2, a_3, a_1$ has 10 steps.
2. Let $U$ be a set of vertices. The sum of the degrees in $U$ is even. It counts each edge inside $U$ twice and each edge of $\delta(U)$ once. So $\lvert \delta(U) \rvert$ is even. The graph does not even have to be connected.
3. The path has the costs 1, 1, 1, 1, and the matching edge $v_0 v_4$ costs 2. The sum is $6 = 3k$. The best tour $v_0, v_2, v_4, v_3, v_1$ has five steps of the cost 1.
4. The condition $4k + 2 \ge 1.3 (3k + 3)$ means $0.1 k \ge 1.9$, so $k \ge 19$.
:::

::: answer chk:trsp-variants
1. The odd towns of the tree are A, F, G, H. For A and F this is right. The wrong ones are G and H.
2. The ends $s$ and $t$ have the degree 1, and all others have the degree 2. So $W$ is empty, and the algorithm returns the path $T$. It is a best path, because a path is a spanning tree.
3. We have $2^6 = 64 \le 100 < 128 = 2^7$, so there are at most 6 rounds.
4. The steps 5 to 4, 4 to 3, 3 to 2, 2 to 1 and 1 to 5 cost $4 + 4 + 8 + 2 + 7 = 25$.
:::

::: answer chk:trsp-computing
1. It is $10^{16} \cdot 10^{-36} = 10^{-20}$ m. This is much smaller than an atom.
2. All costs are whole numbers. A tour of the node costs at least 5126.5, so it costs at least 5127, and it is not shorter than the tour that we have.
3. All costs are nonnegative, so $r = c \ge 0$ and the bound is 0.
4. Yes. The proof says that no tour costs less than 5127. It does not matter how the tour was found.
:::

## Exercises

::: solution exr:trsp-neighbor
1. From F the nearest town is C with 5 km. From C the towns B and D are equally near, and B comes first. Then E and H are equally near to B, and E comes first. From E we go to D, from D to G, from G to H (12 km against 15 km to A), and from H to A. The tour F, C, B, E, D, G, H, A has $5 + 5 + 4 + 4 + 4 + 12 + 5 + 11 = 50$ km.
2. From H the order is H, B, E, D, G, F, C, A, with $4 + 4 + 4 + 4 + 6 + 5 + 6 + 5 = 38$ km. If we read it backward from A, it is the tour ACFGDEBH, one of the three best ones.
:::

::: solution exr:trsp-walk
1. The steps are $6 + 5 + 6 + 4 + 4 + 4 + 4 + 4 + 5 = 42$ km.
2. The first visits have the order A, C, F, G, D, E, B, H. The step from H to A replaces H, B, A, and it costs 5 km and not 9. The tour has 38 km.
3. The closed walk is now B, A, C, F, G, D, E, B, H, B. The first visits give B, A, C, F, G, D, E, H. Now E, H replaces E, B, H and costs 4 km and not 8. The tour has $5 + 6 + 5 + 6 + 4 + 4 + 4 + 4 = 38$ km. So the start decides which tour we get.
:::

::: solution exr:trsp-one-tree-bound
The other seven towns have the cheapest tree BE, BH, AB, BC, CF, FG with $4 + 4 + 5 + 5 + 5 + 6 = 29$ km. The two cheapest edges at D are DE and DG with 8 km. So the bound is 37.

The degrees of A to H are 1, 4, 2, 2, 2, 2, 2, 1. The town B has two edges too many, so its price goes up. The towns A and H have one edge too few, so their prices go down. (There are other cheapest one-trees, for example with EH in the place of BE.)
:::

::: solution exr:trsp-two-triangles
Let $x_e = 1$ on the six edges inside the groups and 0 on all others. Each vertex has two edges, and the cost is 6. The sum of all entries is 6 for every solution of the degree equations, and each pair costs at least 1. So no solution is cheaper.

A tour visits both groups, so it uses at least two edges between them. It costs at least $4 \cdot 1 + 2 \cdot 10 = 24$. If we go through one group, then through the other one and home, we have exactly this cost.

Let $U$ be one of the groups. Then $x(\delta(U)) = 0$, and the inequality $x(\delta(U)) \ge 2$ is violated.
:::

::: solution exr:trsp-crossing
*Part 1.* Choose the names such that the tour runs $a, b, \dots, c, d, \dots, a$. Remove $ab$ and $cd$. Two paths are left, from $b$ to $c$ and from $d$ to $a$. Add $ac$ and $bd$. This gives a new tour: from $a$ to $c$, backward to $b$, then to $d$ and on to $a$.

Let $q$ be a common point of the segments $ab$ and $cd$. Then
$$ \lvert ac \rvert + \lvert bd \rvert \le \lvert aq \rvert + \lvert qc \rvert + \lvert bq \rvert + \lvert qd \rvert = \lvert ab \rvert + \lvert cd \rvert . $$
Suppose that both sides are equal. Then $q$ is on the segments $ac$ and $bd$ too, so it is on all four segments $ab$, $bd$, $dc$, $ca$.

- If $q$ is none of the four points, then the line through $q$ and $a$ contains $b$ and $c$. The line through $q$ and $b$ contains $d$, and it is the same line.
- If $q$ is one of the points, let it be $a$. The four segments form a circle $a, b, d, c, a$, so the other cases are the same. Then $a$ is on the segments $bd$ and $dc$. So the line through $a$ and $d$ contains $b$ and $c$.

In both cases the four points are on one line, against the assumption. So the new tour is strictly shorter.

*Part 2.* Suppose that a shortest tour has two such edges, and that their four ends are on a line $L$. Two segments on a line that meet have an end of one of them in the other one. So some town $w$ lies inside an edge $ab$, and it is not $a$ or $b$.

*A town inside an edge has its two neighbors on $L$, on different sides.* Let $y$ and $z$ be the neighbors of $w$ in the tour. Take $w$ out, which saves $\lvert yw \rvert + \lvert wz \rvert - \lvert yz \rvert$, and put it between $a$ and $b$, which costs nothing. The tour is a shortest one, so the saving is 0, and $w$ lies on the segment $yz$. If $y$ is one of the towns $a$, $b$, this is on $L$, and then also $z$ is on $L$. If neither of them is $a$ or $b$ and the line $yz$ is not $L$, then the edges $yw$ and $ab$ meet in $w$ and have no common end. Their four ends are not on one line, against part 1. So $y$ and $z$ are on $L$.

*All towns are on $L$.* The towns on $L$ divide it into pieces. A piece is *double* if at least two edges of the tour cover it. The two pieces next to $w$ are double, because the edge $ab$ covers both, and the edges $yw$ and $wz$ cover one each. Go from $w$ to the right as long as the pieces are double. Look at a town $u$ at the right end of a double piece.

- If $u$ lies inside an edge, then one of its own edges goes to the right on $L$, and the edge around it covers the next piece too. So the next piece is double.
- If $u$ lies inside no edge, then the two edges over the left piece end in $u$. So these are the two edges of $u$, and the next piece is not covered by any edge.

The line has finitely many towns, so we come to a town $u$ of the second kind. In the same way we find a town $u'$ of the second kind on the left. All towns of $L$ strictly between $u'$ and $u$ lie inside an edge. Start in $u$ and follow the tour along each of its two edges. Both go to the left. At each town between $u'$ and $u$ the tour goes on to the left, since the two neighbors are on different sides. No edge jumps over $u'$. So both ways end in $u'$, and the tour is closed. It contains only towns of $L$, but not all towns are on one line. This is a contradiction.

*Part 3.* Let the towns be 0, 1, 2, 3 on a line. The tour 0, 1, 3, 2 has the length $1 + 2 + 1 + 2 = 6$. It is a shortest one, because each tour goes from 0 to 3 and back. The segments from 1 to 3 and from 0 to 2 overlap.
:::

::: solution exr:trsp-double-tight
All costs are 1 or 2, so the triangle inequality holds. Each spanning tree has $n - 1$ edges and costs at least $n - 1$. The star of the hub has this cost, so it is a cheapest spanning tree.

The walk around the doubled star visits the $m = n - 1$ outer towns in any order that we like, with the hub before each of them. All steps between two outer towns become shortcuts. We choose an order in which two towns that follow each other are never neighbors on the circle: first the odd numbers $1, 3, 5, \dots$ and then the even numbers $2, 4, \dots$. Inside each part the numbers differ by 2, and $m \ge 5$, so these are not neighbors. The last odd number is $m$ or $m - 1$, and it is at least 5. It is followed by 2, whose neighbors are 1 and 3. So all $m - 1$ shortcuts cost 2. With the first and the last step the tour costs $2(m - 1) + 2 = 2n - 2$.

The tour $0, 1, 2, \dots, n - 1$ has $n$ steps of the cost 1, and no tour is cheaper. So $\operatorname{opt} = n$. The quotient is $2 - \frac2n$, exactly the bound of @thm:trsp-double-tree.
:::

::: solution exr:trsp-upper-bound
Let $e = uv$ and $U = \{u, v\}$. Because $n \ge 3$, we have $U \neq V$. Add the degree equations of $u$ and $v$. The edge $e$ counts twice, and each edge of $\delta(U)$ once:
$$ 4 = 2 x_e + x(\delta(U)) \ge 2 x_e + 2 . $$
So $x_e \le 1$.

Now let $n = 5$. For $\lvert U \rvert = 1$ and $\lvert U \rvert = 4$ the inequality is the degree equation of one vertex. For $\lvert U \rvert = 2$ the same line shows that $x_e \le 1$ gives $x(\delta(U)) = 4 - 2 x_e \ge 2$. For $\lvert U \rvert = 3$ the complement has two vertices and the same cut. So all cut inequalities follow.
:::

::: solution exr:trsp-half-matching
*Part 1.* This is step 2 in the proof of @thm:trsp-milestone, which never uses where $S$ comes from. For $S = \emptyset$ there is nothing to show. Let $x$ be a best solution of the relaxation. If $\lvert U \cap S \rvert$ is odd, then $\emptyset \neq U \subsetneq V$, because $\lvert S \rvert$ is even. So $\frac12 x(\delta(U)) \ge 1$. By @thm:mpol-t-join there is an $S$-join $J$ with $c(J) \le \frac12 cx$. It contains $\lvert S \rvert / 2$ paths without common edges that join the vertices of $S$ in pairs (@lem:wmat-join-paths). By the triangle inequality the pairs of ends form a perfect matching on $S$ of cost at most $c(J)$.

*Part 2.* Let all costs be 1 and $S = V$. Then $c(M) = \frac n2$ and $\operatorname{opt} = n$.

*Part 3.* Let the vertices be 1, 2, 3, 4 and $S = \{1, 2\}$. The pair 12 costs 100, and the other five pairs cost 1. The tour 1, 3, 2, 4 costs 4, so $\operatorname{sub} \le 4$. But $c(M) = 100$.
:::

::: solution exr:trsp-prices
*Part 1.* A tour $C$ has two edges at each vertex, so $c^p(C) = c(C) + 2 \sum_v p_v$. All tours grow by the same number, and the best ones stay the same.

*Part 2.* Let $K$ be the largest $\lvert c(uv) \rvert$, and let $p_v = \frac32 K$ for all $v$. Then $c^p(uv) = c(uv) + 3K \ge 0$. The triangle inequality for $c^p$ says $c(uw) + 3K \le c(uv) + c(vw) + 6K$. This is true, since $c(uw) - c(uv) - c(vw) \le 3K$.

*Part 3.* The new optimum is $\operatorname{opt} + 3Kn$. An algorithm with the ratio $\frac32$ for $c^p$ gives a tour with
$$ c(C) \le \tfrac32 (\operatorname{opt} + 3Kn) - 3Kn = \tfrac32 \operatorname{opt} + \tfrac32 Kn . $$
The last term can be much larger than $\operatorname{opt}$. So a ratio for the new costs is no ratio for the old ones. The best tours are the same, but the quotients are not.
:::

::: solution exr:trsp-five
By @exr:trsp-upper-bound the subtour polytope for $n = 5$ is given by the degree equations and $0 \le x_e \le 1$. Let $x$ be a corner, and let $F$ be the graph of the edges with $0 < x_e < 1$.

*F has only odd cycles.* The sum at a vertex is 2, so no vertex has exactly one edge in $F$. Let $K$ be a connected component of $F$ with at least one edge. All its degrees are at least 2, so it has at least as many edges as vertices. Suppose that it has more edges than vertices. Then the linear equations $z(\delta(v)) = 0$ for the vertices $v$ of $K$ have a solution $z \neq 0$ on the edges of $K$. For a small $t > 0$ both $x + tz$ and $x - tz$ are in the polytope, and $x$ is no corner. So the numbers are equal, all degrees are 2, and $K$ is a cycle. If the cycle is even, take $z = 1, -1, 1, -1, \dots$ along it, with the same contradiction. So each component is an odd cycle.

*There is no such cycle.* Two disjoint cycles need at least six vertices. So suppose that $F$ has exactly one cycle, with $q = 3$ or $q = 5$ vertices. At a vertex of the cycle the two fractions have a whole sum strictly between 0 and 2, so the sum is 1. Exactly one more edge at this vertex has $x_e = 1$. At each of the $5 - q$ other vertices exactly two edges have $x_e = 1$. So in the graph of the edges with $x_e = 1$ the sum of the degrees is $q + 2 (5 - q) = 10 - q$. This is odd, which is impossible.

So $x$ is whole, and by Section 12.4 it is a tour. The polytope is bounded and not empty, so the smallest value $\operatorname{sub}$ is attained at a corner. This corner is a tour, and $\operatorname{sub} = \operatorname{opt}$.
:::

::: solution exr:trsp-bottleneck
*Part 1.* The tour ABCFGDEH has the steps 5, 5, 5, 6, 4, 4, 4, 5, and the longest one is 6. A tour with all steps below 6 is impossible, because F has only one town at a distance below 6, the town C.

*Part 2.* Let $G$ be a graph with $n \ge 3$ vertices. Give a pair the cost 1 if it is an edge of $G$, and 2 otherwise. This is metric. If $G$ has a Hamiltonian cycle, the best value is 1, and an algorithm with a ratio below 2 returns a tour whose most expensive edge costs less than 2. So all its edges are in $G$. If $G$ has no Hamiltonian cycle, no such tour exists. So the algorithm would decide an NP-complete problem.

*Part 3.* We use induction on the number of vertices of $T$. Remove the edge $uv$. The tree falls into $T_u$ with $u$ and $T_v$ with $v$. If $T_u$ has only the vertex $u$, let $u' = u$. Otherwise let $u'$ be a neighbor of $u$ in $T_u$. By the induction hypothesis there is a path from $u$ to $u'$ through all vertices of $T_u$ with steps over at most three edges. In the same way we get $v'$ and a path from $v'$ to $v$ in $T_v$. The step from $u'$ to $v'$ goes over at most the three edges $u'u$, $uv$, $vv'$. Together this is the path that we want.

For the algorithm, let $b$ be the best value. The pairs of cost at most $b$ contain a tour, so they form a connected graph. The algorithm of Kruskal looks at them before all others, and so its cheapest spanning tree $T$ has only edges of cost at most $b$ (@thm:kruskal-correct). Take the path of this part for any edge $uv$ of $T$, and close it with $uv$. For $n \ge 3$ this is a tour. Each step goes over at most three edges of $T$, so it costs at most $3b$ by the triangle inequality. The construction needs polynomial time.
:::

::: solution exr:trsp-insertion
Let $V_k$ be the set of the first $k$ towns that the rule takes. The next town $w$ is one with the smallest distance to $V_k$. Let $s \in V_k$ be a town with this distance $c(sw)$. Then $sw$ is a cheapest edge of the cut of $V_k$. This is exactly a step of the algorithm of Prim (@alg:prim). So the $n - 1$ edges $sw$ form a cheapest spanning tree, and their sum is $c(T)$.

Now we show that the round trip grows by at most $2 c(sw)$ in this step. For $k = 1$ the new trip goes from $s$ to $w$ and back, and it costs $2 c(sw)$. For $k \ge 2$ let $t$ be the town after $s$ on the trip. If $w$ is put between $s$ and $t$, the growth is
$$ c(sw) + c(wt) - c(st) \ \le \ c(sw) + c(ws) + c(st) - c(st) = 2 c(sw) . $$
The rule takes the best place, so it is not worse. The sum over all steps is at most $2 c(T) \le 2 \operatorname{opt}$.
:::

::: solution exr:trsp-comb
*Part 1.* Let $C$ be a tour. The sets $H$ and $T_i$ are not empty and not equal to $V$, so $C$ crosses each of the cuts an even number of times, and at least twice. Let $a$ be the number of teeth whose cut is crossed exactly twice. The other $s - a$ cuts of teeth are crossed at least four times.

Let $T_i$ be a tooth of the first kind. Then the edges of $C$ inside $T_i$ form one path through all vertices of $T_i$. Some of these vertices are in $H$ and some are not. So the path has an edge inside $T_i$ that crosses $\delta(H)$. The teeth are disjoint, so these edges are different, and $C$ crosses $\delta(H)$ at least $a$ times. The left side is at least
$$ a + 2a + 4 (s - a) = 4s - a \ge 3s . $$
The left side is a sum of even numbers, so it is even. But $3s$ is odd. So the left side is at least $3s + 1$.

*Part 2.* Let $H = \{a_1, a_2, a_3\}$ be one triangle. Let $T_i$ contain $a_i$ and the next vertex on the path $P_i$, for $i = 1, 2, 3$. For $k = 1$ this next vertex is $b_i$. The teeth are disjoint, and each one has a vertex inside $H$ and one outside. We have $x(\delta(H)) = 3$, because the first edges of the three paths have the value 1. Each tooth has an edge with the value 1 inside, so $x(\delta(T_i)) = 2 + 2 - 2 = 2$. The sum is $3 + 6 = 9$, and the inequality asks for $3 \cdot 3 + 1 = 10$. So the inequality cuts off $x$. The relaxation with all comb inequalities is stronger than the subtour relaxation.
:::

::: solution exr:trsp-one-end
*Part 1.* Find a cheapest spanning tree $T$. Let $S$ be the set of its vertices of odd degree, and let $S'$ be the symmetric difference of $S$ and $\{s\}$. Then $\lvert S' \rvert$ is odd. Find a cheapest matching $M$ that leaves out exactly one vertex $t$ of $S'$ and pairs all others. For this, try each $t \in S'$ and take the best result.

In $T$ together with $M$ the vertices of odd degree are the symmetric difference of $S$ and $S' \setminus \{t\}$. If $t \neq s$, these are $s$ and $t$, and by @thm:euler-trail there is an Euler walk from $s$ to $t$. If $t = s$, all degrees are even, and there is an Euler circuit from $s$. In both cases the first visits form a path from $s$ through all vertices. By shortcuts it costs at most $c(T) + c(M)$.

Let $P$ be a best path from $s$ through all vertices, with the cost $\operatorname{opt}$. It is a spanning tree, so $c(T) \le \operatorname{opt}$. Let $w_1, w_2, \dots, w_{2q+1}$ be the vertices of $S'$ in their order on $P$. The walk along this list costs at most $c(P)$ by shortcuts. Its edges $w_1 w_2, w_3 w_4, \dots, w_{2q-1} w_{2q}$ leave out $w_{2q+1}$, and the other edges $w_2 w_3, \dots, w_{2q} w_{2q+1}$ leave out $w_1$. One of these two matchings costs at most $\frac12 \operatorname{opt}$. So $c(M) \le \frac12 \operatorname{opt}$, and the path costs at most $\frac32 \operatorname{opt}$.

*Part 2.* Use part 1 for each vertex $s$ and keep the best path. A best path without given ends starts in some vertex $s$. For this $s$ its cost is also the optimum of part 1.
:::

::: solution exr:trsp-assignment
*Part 1.* Take a cheapest cover. Suppose that it has a cycle with $2q \ge 4$ vertices. Its $2q$ steps fall into two perfect matchings of these vertices, which take turns. Take the cheaper one, and go over each of its $q$ pairs there and back. These $q$ cycles with two vertices cost at most as much as the old cycle. Do this for all even cycles with four or more vertices.

*Part 2.* Let $m$ be the minimum of $cx$. For a cover, let $x_{uv}$ be half the number of its steps between $u$ and $v$, in either direction. Each vertex has one step in and one step out, so $x(\delta(v)) = 1$, and the cover costs $2 cx \ge 2m$.

For the other direction, let $x$ be a best solution. The matrix with the entries $a_{uv} = a_{vu} = x_{uv}$ and $a_{vv} = 0$ has the sum 1 in each row and in each column. By @thm:mpol-birkhoff it is a mixture of permutation matrices. All of them have zeros on the diagonal, so each one is a cycle cover. The mean cost of these covers is $\sum_{u, v} c(uv) a_{uv} = 2 cx = 2m$. So some cover costs at most $2m$.

*Part 3.* Take the radii of the disks of Section 12.1, $r = 3$ for A and F and $r = 2$ for the other towns. For each pair $r_u + r_v \le c(uv)$. So each $x$ of part 2 has
$$ cx \ge \sum_{uv} (r_u + r_v) x_{uv} = \sum_v r_v \, x(\delta(v)) = \sum_v r_v = 18 . $$
So each cover costs at least 36. The four pairs AH, BE, CF, DG, there and back, have this cost.

*Part 4.* Take the six vertices of @exr:trsp-two-triangles, with the cost 1 in each group and 10 between the groups. The two directed cycles with three vertices cost 6. A cover with the cost 6 uses only steps inside the groups. Three vertices have no cover with a cycle of two vertices, because the third one would be left. So each cheapest cover has two cycles with three vertices.
:::

::: solution exr:trsp-cubic
*Part 1.* Each vertex has the sum $3 \cdot \frac13 = 1$. The number $n$ is even, because $3n$ is twice the number of edges. Let $U$ be a set with an odd number of vertices. Then $U \neq V$, and $U \ne \emptyset$. The sum of the degrees in $U$ is $3 \lvert U \rvert$, an odd number, and it is $\lvert \delta(U) \rvert$ plus an even number. So $\lvert \delta(U) \rvert$ is odd. It is not 1, since there is no bridge, so it is at least 3, and $x(\delta(U)) \ge 1$. By @thm:mpol-edmonds the vector $x$ is a mixture of the incidence vectors of perfect matchings. Take a matching with the probability that is its weight. Then each edge $e$ is in $M$ with the probability $x_e = \frac13$.

*Part 2.* In a depth-first search of a graph, each edge outside the tree joins a vertex with an ancestor (@prop:conn-dfs-ancestor). Let $w$ be a child of the root $r$. All edges that leave the subtree of $w$ go to ancestors of $w$, so they go to $r$. There are at least two of them, because there is no bridge. The root has only three edges, so it has only one child. Its other two edges are back edges.

Let $u \neq r$ be the upper end of a back edge. The lower end is below $u$, so $u$ has a child. One edge of $u$ goes to its parent. So the two others are one edge to a child and one back edge. This proves both claims.

*Part 3.* The graph has $\frac32 n$ edges, and the tree has $n - 1$. So there are $\frac n2 + 1$ back edges. The root is the upper end of two of them, and each other vertex of at most one. So there are $\frac n2$ different upper ends $u$. The edges $e_u$ are different tree edges. The sum is $\lvert R \rvert = \frac n2 + 1 + \frac n2 = n + 1$.

*Part 4.* Each vertex has exactly one edge of $M$. This edge is removed or doubled. So the degree becomes 2 or 4.

For a vertex $v$ let $T_v$ be the set of $v$ and all vertices below it. We show by induction, from the leaves up, that the edges that are left inside $T_v$ connect $T_v$. For a leaf this is clear. Let $w$ be a child of $v$. By the induction hypothesis $T_w$ is connected. If the edge $vw$ is still there, it connects $v$ with $T_w$. If $vw$ was removed, then it is in $M \cap R$, so it is the edge $e_v$, and $v$ is the upper end of a back edge $f$. The vertex $v$ has only this one edge of $M$, so $f$ is not in $M$, and it is still there. The lower end of $f$ is below $v$, and $w$ is the only child of $v$. So $f$ connects $v$ with $T_w$. For $v = r$ the result is the claim for all vertices.

*Part 5.* The number of edges after the changes is $\frac32 n - \lvert M \cap R \rvert + \lvert M \setminus R \rvert$. Each edge is in $M$ with the probability $\frac13$. So the expected number is
$$ \frac32 n - \frac13 (n + 1) + \frac13 \Bigl( \frac32 n - n - 1 \Bigr) = \frac43 n - \frac23 . $$
For some matching $M$ the number is at most this. By part 4 the multigraph has an Euler circuit, and this is a closed walk through all vertices. Each step costs 1. By shortcuts (@lem:trsp-shortcut) we get a tour of cost at most $\frac43 n - \frac23$. To find $M$, give the edges in $R$ the cost $-1$ and the others the cost 1. A cheapest perfect matching for these costs is at least as good as the mean.
:::

::: solution exr:trsp-random
Use the package `examples/C7/tour` with the seed 1. The test of the package has the numbers.

| Number | Value |
| --- | --- |
| cheapest spanning tree | 5315 |
| ascent with one-trees, 150 rounds | 6167.92 |
| subtour relaxation | 6168.5 |
| tour after changes of two pairs | 6317 |
| tour of @alg:trsp-christofides | 6683 |

The three bounds come in the order that the theory asks for: a tour minus an edge is a spanning tree, and the ascent is never above the relaxation. The ascent misses the relaxation by less than 1.

The costs are whole numbers. So each tour costs at least 6169, and the best one costs between 6169 and 6317. The better tour is at most $6317 / 6169 - 1 < 2.5$ percent too long. The first one is at most 8.4 percent too long, far from 50 percent. We know this without the best tour.
:::

::: solution exr:trsp-lean-shortcut
The induction follows the rule of the sublist: an entry is left out, or it is kept. To leave out the entry $b$ behind $a$, we need the triangle inequality at $b$. So we prove two claims together, one for the lists and one for the lists with a point $a$ in front.

```lean
import Mathlib

variable {X : Type*} [PseudoMetricSpace X]

/-- The length of the walk along a list of points. -/
def walkLength : List X → ℝ
  | a :: b :: l => dist a b + walkLength (b :: l)
  | _ => 0

theorem walkLength_le_cons (a : X) (l : List X) :
    walkLength l ≤ walkLength (a :: l) := by
  cases l with
  | nil => simp [walkLength]
  | cons b l => simp [walkLength]

theorem walkLength_detour (a b : X) (l : List X) :
    walkLength (a :: l) ≤ dist a b + walkLength (b :: l) := by
  cases l with
  | nil => simp [walkLength]
  | cons c l =>
    have h := dist_triangle a b c
    simp only [walkLength]
    linarith

theorem walkLength_sublist {k l : List X} (h : k.Sublist l) :
    walkLength k ≤ walkLength l ∧
      ∀ a, walkLength (a :: k) ≤ walkLength (a :: l) := by
  induction h with
  | slnil => simp
  | @cons k l b _ ih =>
    refine ⟨ih.1.trans (walkLength_le_cons b l), fun a => ?_⟩
    calc walkLength (a :: k)
        ≤ dist a b + walkLength (b :: k) := walkLength_detour a b k
      _ ≤ dist a b + walkLength (b :: l) := by gcongr; exact ih.2 b
      _ = walkLength (a :: b :: l) := rfl
  | @cons_cons k l b _ ih =>
    refine ⟨ih.2 b, fun a => ?_⟩
    simpa [walkLength] using ih.2 b

theorem closedWalk_shortcut (a : X) {k l : List X} (h : k.Sublist l) :
    walkLength (a :: (k ++ [a])) ≤ walkLength (a :: (l ++ [a])) :=
  (walkLength_sublist (h.append (List.Sublist.refl [a]))).2 a
```

For the last statement the closed walk starts in $a$, visits the points of the list, and ends in $a$. A sublist of the middle part gives a sublist of the whole walk.
:::
