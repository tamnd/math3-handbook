---
title: Solutions
---

## Check yourself

::: answer chk:spst-opening
1. G hangs at the depth 17. The knot D is now at $\min(6 + 7, 9 + 4) = 13$, and G is at $\min(13 + 4, 11 + 6) = 17$. There are four shortest ways: A, C, D, G and A, B, E, D, G and A, H, E, D, G and A, C, F, G.
2. Yes, each road is at least as long as the difference of its two numbers. The list proves that no way from A to G is shorter than 13. This is true, but it is not the best bound.
3. All depths are halved, and the same strings are tight.
:::

::: answer chk:spst-potentials
1. For A, H, E, D, G they are 2, 0, 0, 0, with the sum 2, and the way has 17 km. For the arc from D to C it is $5 + 11 - 6 = 10$.
2. The arcs demand $\pi(w) - \pi(v) \le 3$ and $\pi(v) - \pi(w) \le -2$. So the difference is any number from 2 to 3. For the cost $-4$ it must be at most 3 and at least 4, which is impossible. The two arcs form a cycle with the cost $-1$.
3. Only A, C, D and G. Each finished town $v$ has $\delta(A, v) + \delta(v, G) \le 15$, so it lies on a shortest way, and there is only one. At each moment only one open town has the sum 15, so no tie matters.
:::

::: answer chk:spst-cut-packing
1. Take the layers of the distances from A, up to 9: five times $\{A\}$, once $\{A, B, H\}$ and three times $\{A, B, C, H\}$.
2. At most two of the cuts can contain an arc of length $2.5$. So the integer packing has the same bound as for the lengths rounded down, which are 2 for roads of 4 and 5 km and 3 for roads of 6 km. With them the distance is $3 + 2 + 2 = 7$, so 7 cuts fit. With real weights the largest sum is the distance $7.5$.
3. Three times $\{A\}$, three times $\{A, B, H\}$, once $\{A, B, C, H\}$, twice $\{A, B, C, E, H\}$, twice $\{A, B, C, E, F, H\}$ and four times all towns but G. Together these are 15 cuts.
:::

::: answer chk:spst-mean-cycle
1. The cycle $c, d$ now has the mean $4/2 = 2$. So $\mu^* = 5/3$, from the cycle $a, b, c$.
2. It is the cost of a cheapest edge. The two arcs of this edge form a cycle with this mean, and the mean of any cycle is at least the smallest cost of its arcs.
3. Find a cycle with the smallest mean for the costs $-c$.
:::

::: answer chk:spst-tree-polytope
1. The inequality for $U = \{B, E, H\}$: the sum of its three roads is 3, and $\lvert U \rvert - 1 = 2$.
2. The roads BE, BH, DE, DG and FG have 4 km and form no cycle. With AB and BC they form a tree of 30 km. Take $z_V = 5$ and $z_U = -1$ for $U = \{B, D, E, F, G, H\}$. The value is $5 \cdot 7 - 1 \cdot 5 = 30$. Outside of $U$ each road has at least 5 km, and inside at least 4.
3. It follows from the others. A loop at $v$ has $x_e = 0$, from $U = \{v\}$. For another edge and $n \ge 3$ take for $U$ the two ends of $e$. Then $x_e \le x(E[U]) \le 1$. For $n = 2$ we have $x(E) = 1$.
:::

::: answer chk:spst-cut-relaxation
1. It is $\frac n2$. The vector with $x_e = \frac{1}{n-1}$ is feasible, since a set with $k$ vertices has $k(n-k) \ge n - 1$ edges across its border. Its value is $\frac{n(n-1)}{2} \cdot \frac{1}{n-1} = \frac n2$. The dual solution $y_{\{v\}} = \frac12$ has the same value.
2. Without the edge $e$ the tree falls into two parts. The cut between them contains only $e$, so $x_e \ge 1$ for each edge. Hence the value is $c(E)$. For the triangle the relaxation has the value $\frac32$, and a spanning tree costs 2.
3. $19 \le 31 \le 2 \cdot \frac78 \cdot 19 = 33.25$.
:::

::: answer chk:spst-arborescences
1. The arborescence with $r \to 2$, $2 \to 3$, $3 \to 1$ and $3 \to 4$ is still a cheapest one. After the first contraction the cheapest arc into $w$ is $4 \to w$ with the cost $5 - 2 = 3$, and it forms a cycle with $w \to 4$. The second contraction gives $r \to 2$ the cost $4 - 3 = 1$. So $y_{\{1\}} = 3$, $y_{\{2\}} = 2$, $y_{\{3\}} = 1$, $y_{\{4\}} = 4$, $y_{\{1,2,3\}} = 3$ and $y_{\{1,2,3,4\}} = 1$, with the sum 14.
2. Each arborescence has exactly one arc into $v$. So each one costs 1 more, and the cheapest ones stay the same.
3. In the last step of @eq:spst-arborescence-bound. An arborescence can enter a set with two or more vertices several times. Then the inequality needs $y_U \ge 0$.
:::

::: answer chk:spst-disjoint
1. One. Only the arc $2 \to 1$ enters $\{1\}$ now, so there are not two. The arcs $r \to 2$, $2 \to 1$, $1 \to 3$ form one.
2. Three. The three copies of the path $r$, 1, 2, 3 are arborescences without a common arc. More are impossible, since only three arcs enter $\{1\}$.
3. Take the vertices $r$, 1, 2, the arcs $r \to 1$ and $2 \to 1$, and two arcs $1 \to 2$. Two arcs enter 1 and two arcs enter 2, but only one arc enters $\{1, 2\}$.
:::

::: answer chk:spst-computing
1. Yes. The list is feasible, since it is the mean of two feasible lists. The path has the cost 15, and $15 - 0 = 15$.
2. The proof of optimality uses only the inequalities and the two sums, and the checker tests all of them. It does not matter where $\pi$ comes from.
3. $7 \cdot 9 = 63 > 12 \cdot 5 = 60$, so $12/9$ is the smaller mean.
:::

## Exercises

::: solution exr:spst-one-negative
The path $s, a, b, t$ costs $2 + 3 + 2 = 7$. The distances from $s$ are $\pi(s) = 0$, $\pi(a) = 2$, $\pi(b) = 5$ and $\pi(t) = 7$. They form a feasible potential: the arc $s \to b$ has $5 \le 6$, the arc $b \to a$ has $2 - 5 = -3 \le -2$, and $a \to t$ has $5 \le 7$. The arcs $s \to a$, $a \to b$ and $b \to t$ are tight. So no path costs less than 7.
:::

::: solution exr:spst-mean-shift
The mean of each cycle grows by 1, so $\mu^*$ grows by 1, and the minimum mean cycles are the same. The shortest paths can change, because a path with more arcs grows more. If $s \to a$ and $a \to t$ cost 1 and $s \to t$ costs $2.5$, the path over $a$ is shortest. After the change it costs 4, and the single arc costs $3.5$.
:::

::: solution exr:spst-two-guesses
Both are allowed. Both are 0 at $t$. One step changes the first guess by exactly 1, up or down. It changes the distance along the straight line by at most 1, by the triangle inequality. The distance from $s$ to $t$ is 20, and $(-1, 0)$ has the distance 1 from $s$. The first guess is $11 + 10 = 21$ there, and $1 + 21 > 20$, so by @thm:spst-astar the point is never finished. The second guess is $\sqrt{11^2 + 10^2} = \sqrt{221} < 15$, and $1 + 15 < 20$, so the point is finished.

The grid has infinitely many points, but only those with $\delta(s, v) \le 20$ play a role.
:::

::: solution exr:spst-k4
The corners are the spanning trees, and there are $4^2 = 16$ (@thm:cayley-formula). Four of them are stars. The three triangles through the center contain two edges of the star, so three inequalities are tight. The other twelve are paths with three edges. A path $a, b, c, d$ has two edges in the triangles $abc$ and $bcd$ and one edge in the others. So two inequalities are tight.
:::

::: solution exr:spst-max-potential
1. Let $\pi_1$ and $\pi_2$ be feasible, and let $a = (v, w)$ be an arc. Then $\pi_i(w) \le \pi_i(v) + c(a) \le \max(\pi_1(v), \pi_2(v)) + c(a)$ for $i = 1, 2$, so the maximum is feasible. For the minimum, let $i$ be the index with the smaller value at $v$. Then $\min(\pi_1(w), \pi_2(w)) \le \pi_i(w) \le \pi_i(v) + c(a)$.
2. Adding the inequalities along a shortest path from $s$ to $v$ gives $\pi(v) \le \delta(s, v)$. Along a shortest path from $v$ to $t$ we get $\pi(t) - \pi(v) \le \delta(v, t)$, so $\pi(v) \ge \delta(s, t) - \delta(v, t)$. Both bounds are themselves feasible potentials with the right values at $s$ and $t$. These are the two pictures of @fig:spst-opening.
:::

::: solution exr:spst-ratio
Let $\lambda^*$ be the smallest quotient. For a number $\lambda$ the costs $c - \lambda \tau$ have a negative cycle if and only if $\lambda^* < \lambda$. Each quotient is between $-C$ and $C$, since $\lvert c(C') \rvert \le C \lvert C' \rvert \le C \tau(C')$ for each cycle $C'$. Two different quotients have denominators of at most $nT$, so they differ by at least $1/(nT)^2$.

Start with the interval from $-C$ to $C + 1$. For $\lambda = C + 1$ the test gives some cycle. Then test the middle again and again, and keep the half with $\lambda^*$ in it. So the lower end is always at most $\lambda^*$, and the last cycle that was found has a quotient below the upper end. Stop when the interval is shorter than $1/(nT)^2$. The quotient of the last cycle and $\lambda^*$ are both in the interval, so they are equal. The number of tests is about $\log_2 \bigl( (2C + 1)(nT)^2 \bigr)$, and this is $O(1 + \log(nCT))$. The numbers $\lambda$ are fractions with a power of 2 in the denominator, and the test can use integers after a multiplication.
:::

::: solution exr:spst-uniform
A set $U$ with $k$ vertices has $k(k-1)/2$ edges, so $x(E[U]) = \frac{k(k-1)}{2} \cdot \frac 2n = \frac kn (k-1) \le k - 1$. For $k \ge 2$ equality holds only for $k = n$, and this is the equation $x(E) = n - 1$. So no inequality for a set $U \ne V$ with at least two vertices is tight. The mean of all vectors $\chi^T$ is the same number on each edge, by symmetry, and its sum is $n - 1$. So each entry is $(n - 1) / \frac{n(n-1)}{2} = \frac 2n$, and $x$ is this mean.
:::

::: solution exr:spst-ring-corners
A cut of the cycle has at least two edges. For two edges $e \ne f$, the removal of both leaves two parts, and the cut between them is exactly $\{e, f\}$. So the constraints for two edges are among the cuts, and they imply all others because $x \ge 0$.

Let $x$ be a corner. At most one coordinate is below $\frac12$, since two such coordinates have a sum below 1. First let all coordinates be at least $\frac12$. If some of them are larger, then all constraints with them hold strictly, and we can move such a coordinate up and down. So all are $\frac12$. Now let $x_e < \frac12$. Then $x_f \ge 1 - x_e > \frac12$ for each $f \ne e$. The constraints between two such $f$ hold strictly, so $x_f = 1 - x_e$ at a corner. If $x_e > 0$, we can replace $x_e$ by $x_e \pm \varepsilon$ and each $x_f$ by $x_f \mp \varepsilon$. So $x_e = 0$ and all other coordinates are 1.

Conversely, these $n + 1$ vectors are corners. The vector with all $\frac12$ is the only solution of $x_e + x_f = 1$ for all pairs, since $n \ge 3$. The vector with one 0 is the only solution of $x_e = 0$ and $x_e + x_f = 1$ for all $f \ne e$. The $n$ vectors with one 0 are the spanning trees.
:::

::: solution exr:spst-dimension
First let $b = 1$. Let $ax = \beta$ hold for all vectors $\chi^T$. If $m = 1$, there is one tree, and the dimension is $0 = m - b$. Otherwise let $e \ne f$ be two edges, and let $C$ be a cycle through both. The path $C \setminus \{e\}$ is contained in a spanning tree $T$. Then $T' = (T \setminus \{f\}) \cup \{e\}$ is a spanning tree too, since $f$ is on the cycle that $e$ closes. So $a_e - a_f = a(\chi^{T'} - \chi^T) = 0$. Hence all $a_e$ are equal, and each equation is a multiple of $x(E) = n - 1$. By @lem:pldy-dimension the dimension is $m - 1$.

In general, each cycle lies in one block. So a set of edges is a spanning tree of $G$ if and only if its part in each block is a spanning tree of the block. The polytope is the product of the polytopes of the blocks, and the dimensions add up to $\sum_i (m_i - 1) = m - b$.
:::

::: solution exr:spst-free-root
Let $S = \sum_a \lvert c(a) \rvert$ and $M = 2S + 1$. Add a vertex $q$ and an arc of cost $M$ from $q$ to each vertex, and find a cheapest arborescence with the root $q$. If $D$ has an arborescence $F$ with some root $v$, then $F$ and the arc $q \to v$ cost at most $M + S$. An arborescence with $j \ge 2$ arcs from $q$ costs at least $2M - S > M + S$. So the cheapest one has one arc $q \to v$, and the rest is a cheapest arborescence of $D$ over all roots. If the result has two or more arcs from $q$, then no root is possible.
:::

::: solution exr:spst-acyclic
Choose one entering arc for each $v \ne r$. Among these arcs there is no cycle, since $D$ has none. So each choice is an arborescence, by the remark before @alg:spst-edmonds-arborescence. (There is no loop, and an arc into $r$ would close a cycle, since each vertex is reachable from $r$.) Conversely, each arborescence is such a choice. The cost is a sum over the vertices, and it is smallest when each vertex has a cheapest arc. The number of cheapest arborescences is the product, over all $v \ne r$, of the number of cheapest arcs into $v$.
:::

::: solution exr:spst-menger
If the paths exist, each of them has an arc into $U$, and these arcs are different. Conversely, let the condition hold. Add $k$ arcs from $t$ to each vertex other than $r$ and $t$. Let $U$ be a nonempty set without $r$. If $t \in U$, at least $k$ arcs enter $U$ by assumption. If $t \notin U$, the $k$ new arcs from $t$ to a vertex of $U$ enter $U$. By @thm:spst-disjoint-arborescences the new digraph has $k$ arborescences with the root $r$ and no common arc. Each of them contains a path from $r$ to $t$. This path uses no arc that starts in $t$, because it ends there. So all its arcs are old, and the $k$ paths have no common arc.
:::

::: solution exr:spst-path-polyhedron
Let $R$ be the solution set, and let $D$ be the set of all $p + q$. We follow the proof of @thm:spst-partition. A path from $s$ to $t$ has an arc in each cut, so $D \subseteq R$. The set $D$ is described by finitely many inequalities $ax \ge \beta$ with $a \ge 0$. By the real version of @thm:spst-cut-packing in @sec:spst-cut-packing, for each $a \ge 0$ the minimum of $ax$ over $R$ is attained by a path without repeated vertices. Its vector is in $D$, so the minimum is at least $\beta$. Hence $R \subseteq D$.

A corner of $D$ has $q = 0$ and is a corner of the convex hull, so it is a vector $\chi^P$. Conversely, let $\chi^P = \frac12(y + z)$ with $y, z \in R$. Outside of $P$ both $y$ and $z$ are 0. For each arc $a$ of $P$ let $U$ be the set of the vertices on $P$ before this arc. Only one arc of $P$ leaves $U$, so $y_a \ge 1$ and $z_a \ge 1$. Hence $y = z = \chi^P$, and $\chi^P$ is a corner.
:::

::: solution exr:spst-few-cuts
A number is given to the $n - 1$ sets $\{v\}$ with $v \ne r$ and to the sets that are contracted to one vertex. Each contraction removes at least one vertex. At the start there are $n$ vertices, and at the end at least two are left, $r$ and one more. So there are at most $n - 2$ contractions, and at most $(n - 1) + (n - 2) = 2n - 3$ sets.

For the example let the vertices be $r, 1, \dots, m$ with $m = n - 1$. Take the arcs $i \to i + 1$ of cost 1 and $i + 1 \to 1$ of cost $i$ for $1 \le i < m$, and the arc $r \to 1$ of cost $n$. For $m = 1$ there is one set. Let $m \ge 2$. In round 1 each vertex has a cheapest entering arc of cost 1, so each $\{v\}$ gets the number 1. The arcs $1 \to 2$ and $2 \to 1$ form the only cycle. After the subtraction the arcs $i \to i + 1$ cost 0, the arcs $i + 1 \to 1$ cost $i - 1$, and $r \to 1$ costs $n - 1$. In round 2 the set $\{1, 2\}$ is one vertex. Its cheapest arc starts in 3 and costs 1, and it forms a cycle with the arc $2 \to 3$. In this way round $i < m$ gives the number 1 to $\{1, \dots, i\}$, lowers the cost of each remaining arc into 1 by 1, and contracts $\{1, \dots, i + 1\}$. In round $m$ only $r \to 1$ enters $\{1, \dots, m\}$, and it costs $n - (m - 1) = 2$. So $m$ single vertices and $m - 1$ larger sets have positive numbers, and $2m - 1 = 2n - 3$.
:::

::: solution exr:spst-forest-system
Let the costs $c$ be integers, and maximize $cx$. The dual program has the numbers $z_U \ge 0$, with $\sum_{U : \, e \in E[U]} z_U \ge c_e$ for each edge, and it minimizes $\sum_U (\lvert U \rvert - 1) z_U$. Run Kruskal's algorithm on the edges with $c_e > 0$ in the order of falling costs. Let $f_1, \dots, f_k$ be the edges of the forest $F$, and let $U_i$ and $p(i)$ be as in the proof of @thm:spst-tree-polytope. Put $z_{U_i} = c(f_i) - c(f_{p(i)})$, or $z_{U_i} = c(f_i)$ if $U_i$ is in no later set. These are nonnegative integers.

If $e$ has a cost $c_e > 0$ and is no loop, both ends are in one component at the end. Let $U_i$ be the first set that contains them. The sum for $e$ telescopes to $c(f_i)$, and $c(f_i) \ge c_e$, with equality for $e = f_i$. An edge with $c_e \le 0$ needs nothing, since $z \ge 0$. For a loop at $v$ with a positive cost, make $z_{\{v\}}$ large enough. It has the factor 0 in the objective function. As before, $c(F) = \sum_U (\lvert U \rvert - 1) z_U$. So $F$ and $z$ are optimal, and $z$ is an integer solution. Hence the system is totally dual integral.

The same argument without the integers shows for each real $c$ that the maximum of $cx$ over the system is attained by a forest. As in the proof of @thm:spst-tree-polytope, the system describes the convex hull of the forests.
:::

::: solution exr:spst-tree-facets
Let $Q$ be the polytope. By @exr:spst-dimension with $b = 1$ it has the dimension $m - 1$, where $m = \lvert E \rvert$. Let $H = (U, E[U])$, and let $K$ be the graph that comes from $G$ if we contract $U$ to one vertex $u$ and delete the edges of $H$. Let $S$ be the face $x(E[U]) = \lvert U \rvert - 1$ of $Q$.

If $H$ is not connected, no spanning tree has $\lvert U \rvert - 1$ edges in $E[U]$, so $S$ is empty and no facet. Now let $H$ be connected. A spanning tree $T$ is in $S$ if and only if $T \cap E[U]$ is a spanning tree of $H$, and then the other edges of $T$ form a spanning tree of $K$. Conversely, a spanning tree of $H$ and one of $K$ together form a spanning tree of $G$. So $S$ is the product of the polytopes of $H$ and $K$. By @exr:spst-dimension its dimension is $\lvert E[U] \rvert - b(H) + (m - \lvert E[U] \rvert) - b(K) = m - b(H) - b(K)$, where $b$ counts the blocks. So $S$ is a facet if and only if $b(H) = b(K) = 1$. For $H$ this means that $H$ has no cut vertex.

For $K$, first look at a vertex $v \ne u$. The graph $G - v$ is connected, and $K - v$ comes from it by a contraction. So $K - v$ is connected, and $v$ is no cut vertex. The graph $K - u$ is $G - U$. So $K$ has no cut vertex if and only if $G - U$ is connected.
:::

::: solution exr:spst-frank
*The conditions are necessary.* A branching has at most one arc into each vertex. It has at most $\lvert U \rvert - 1$ arcs with both ends in $U$, since these arcs contain no cycle: some vertex of $U$ has no entering arc among them. Add this up for $k$ branchings.

*They are enough.* The second condition for $U = \{v\}$ says that there are no loops. Add a vertex $r$, and for each $v \in V$ add $k - \lvert \delta^-(v) \rvert \ge 0$ arcs from $r$ to $v$. Now exactly $k$ arcs enter each $v \in V$. Let $U \subseteq V$ be nonempty. The arcs with their heads in $U$ are $k \lvert U \rvert$ in number. Those with both ends in $U$ are at most $k(\lvert U \rvert - 1)$, so at least $k$ arcs enter $U$. By @thm:spst-disjoint-arborescences there are $k$ arborescences with the root $r$ and no common arc. Each of them has $\lvert V \rvert$ arcs, so together they have $k \lvert V \rvert$ arcs, and this is the number of all arcs. So they cover all arcs. Delete $r$ and its arcs. What is left of each arborescence is a branching, and the $k$ branchings cover $A$.
:::

::: solution exr:spst-random-potentials
For an arc $(v, w)$ and each $u$ we have $\delta(u, w) \le \delta(u, v) + c(v, w)$. Taking the minimum over $u$ gives $\pi(w) \le \pi(v) + c(v, w)$. The guess is $h(v) = \pi(t) - \pi(v)$. It is 0 at $t$, and $-h$ differs from $\pi$ by a constant.

Here are four guesses from the program of the package, with the finished towns in their order.

| $\pi$ for A to H | finished towns | number |
| --- | --- | --- |
| 16, 15, 11, 16, 15, 16, 20, 11 | A, B, E, H, C, D, G | 7 |
| 7, 6, 1, 6, 7, 6, 7, 3 | A, B, E, H, C, D, F, G | 8 |
| 18, 15, 12, 7, 11, 9, 3, 14 | A, B, H, C, E, F, D, G | 8 |
| 1, 6, 5, 7, 10, 9, 3, 6 | A, B, E, H, C, F, D, G | 8 |

Among 1000 guesses, 24 finish four towns, 33 five, 135 six, 364 seven and 444 all eight. There are never fewer than four. The search returns a shortest path, all vertices of the path are finished, and the only shortest way A, C, D, G has four towns.
:::

::: solution exr:spst-lean-potential
The proof is an induction on the walk. A walk without edges has the cost 0 and $s = t$. A longer walk has a first edge, and the inequalities for this edge and for the rest are added.

```lean
import Mathlib

variable {V : Type*} {G : SimpleGraph V}

/-- The cost of a walk is the sum of the costs of its steps. -/
def walkCost (c : V → V → ℝ) : {s t : V} → G.Walk s t → ℝ
  | _, _, .nil => 0
  | s, _, .cons (v := v) _ p => c s v + walkCost c p

theorem potential_le_walkCost (c : V → V → ℝ) (π : V → ℝ)
    (h : ∀ v w, G.Adj v w → π w - π v ≤ c v w) {s t : V} (p : G.Walk s t) :
    π t - π s ≤ walkCost c p := by
  induction p with
  | nil => simp [walkCost]
  | @cons u v w huv p ih =>
    have := h u v huv
    simp only [walkCost]
    linarith
```

A walk in a digraph works in the same way.
:::
