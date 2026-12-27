---
title: Solutions
---

## Check yourself

::: answer chk:fcut-opening
1. The group B, E, H. The roads AB, AH, BC and DE leave it, with $2 + 3 + 1 + 1 = 7$.
2. The smallest number is 5, so one of the other two must be 5 as well. But they are 6 and 8.
3. Each one falls by 1. The row is 6, 5, 2, 6, 2, 2, 6. The road DE is in each of the cuts that gave the old numbers.
:::

::: answer chk:fcut-program
1. The value is $4 \cdot 0.4 + 2 \cdot 0.4 + 0 + 1 \cdot 0.6 + 3 \cdot 0.6 = 4.8$. For $\theta \le 0.4$ the cut is $\{s\}$ with 6, and above it is $\{s, a, b\}$ with 4. Indeed $0.4 \cdot 6 + 0.6 \cdot 4 = 4.8$.
2. For $\theta = 0$ the set $U_\theta$ is empty. It does not contain $s$, so it is no $s$-$t$ cut.
3. It has only cycles. Each path from $s$ to $t$ would add a positive amount to the value.
:::

::: answer chk:fcut-push-relabel
1. Step 3 pushes 2 units from $a$ to $t$. Then $a$ has no excess, and it is not relabeled in step 4. Later $b$ sends 3 units to $t$, and one unit is left. It goes back and forth between $b$ and $a$ and lifts both, until one of them is above $s$ and sends it there. The value is $2 + 3 = 5$.
2. A path from $s$ to $t$ can have $n - 1$ arcs. With $h(s) = n - 1$ it can go down by one step on each arc. Then a height function does not exclude a path in $D_f$, and the certificate is lost.
3. Only a vertex with positive excess must have a path back to $s$ in $D_f$. This path gives the bound $h(v) \le 2n - 1$.
:::

::: answer chk:fcut-costs
1. Yes. Send 2, 1 and 2 tons from P to X, Y and Z, and 1 and 3 tons from Q to Y and Z. The cost is $4 + 3 + 12 + 1 + 6 = 26$. The same prices prove it, since the same routes are used and QZ is still full.
2. The cycle P, X, Q, Z, P has the cost $2 - 4 + 2 - 6 = -6$. Each arc has room.
3. Each plan carries 9 tons over one route each, so each plan costs 9 more, and the same plans are best. In a network with longer paths this is false. Take one arc from $s$ to $t$ of cost 5 and a path with three arcs and the cost 4. After the change the costs are 6 and 7.
:::

::: answer chk:fcut-successive
1. It costs $2 \cdot 3 + 1 \cdot 4 = 10$. The arcs out of $s$ have the capacities 2 and 2, so at most 4 units can leave $s$.
2. The best sum is still 10. Take the numbers 2, 1, 0 for the workers and 4, 3, 6 for the jobs. All nine differences are at most the entries, and $(4 + 3 + 6) - (2 + 1 + 0) = 10$.
3. First, $d(v)$ can be infinite, and a potential must be a number. Second, the search can stop as soon as $t$ is finished, because no exact distance above $d(t)$ is necessary.
:::

::: answer chk:fcut-mean-cycle
1. The cycle 1, 2, 3 has the mean $-\frac23$, and the cycle 1, 2, 3, 4 has $-\frac24$. So 1, 2, 3 comes first with 2 units, and then 1 unit fits around the other one. The cost is $2 \cdot (-2) + 1 \cdot (-2) = -6$.
2. The arcs $a$ and $\bar a$ have opposite reduced costs. So at most one of them is negative.
3. All means are multiplied by 1000, so the same cycles can be chosen, and the run is the same. The number $\varepsilon$ is 1000 times larger. The bound for the number of rounds does not see the factor.
:::

::: answer chk:fcut-gomory-hu
1. The path is H, B, A, C, D, G with the labels 11, 7, 6, 3, 4. So $\lambda(H, G) = 3$. Without the edge CD the part with G is $\{D, F, G\}$, and this is a smallest cut.
2. $G$ itself, with its capacities as labels. The smallest cut between $x$ and $y$ takes the cheapest edge on the path between them. This edge alone gives the two parts of the tree.
3. The road AH makes the first one strict. Its ends are in $W \setminus U$ and $U \setminus W$. The road BC makes the second one strict. It joins $U \cap W$ with the towns outside of both groups. The differences are $2 \cdot 3 = 6$ and $2 \cdot 1 = 2$.
:::

::: answer chk:fcut-global
1. One order is F, G, D, C, A, H, B, E. The capacities to the set are 4 for G, 3 for D, 2 for C, 4 for A, 3 for H, 8 for B and 9 for E. The last vertex gives the cut $\{E\}$ with 9, a smallest cut between B and E.
2. Each vertex of the contracted graph is a cut of $G$, so its capacity is at least $u(\delta(U))$. This makes $u(\delta(U))$ at most the fraction $2/i$ of the total capacity.
3. We need $28 \ln 100 = 128.9\dots$, so 129 runs are enough.
:::

::: answer chk:fcut-computing
1. Look for a feasible potential of $D_f$ with the algorithm of Bellman and Ford, in $O(nm)$ steps. It exists exactly if the flow is cheapest. Otherwise the algorithm finds a negative cycle.
2. $933259 / 256831 \approx 3.6$ times more.
3. The value of the flow and the capacity of the cut. The checker must also test that the flow is within the capacities and that it is conserved.
:::

## Exercises

::: solution exr:fcut-dual-four
The dual is to minimize $3 y_{sa} + y_{sb} + y_{ab} + 2 y_{at} + 3 y_{bt}$ with $y \ge 0$, $\pi(s) = 0$, $\pi(t) = 1$ and
$$ \pi(a) \le y_{sa}, \quad \pi(b) \le y_{sb}, \quad \pi(b) - \pi(a) \le y_{ab}, \quad 1 - \pi(a) \le y_{at}, \quad 1 - \pi(b) \le y_{bt} . $$
The flow with 3 on $sa$, 1 on $sb$, 1 on $ab$, 2 on $at$ and 2 on $bt$ has the value 4. The cut $\{s\}$ has the capacity $3 + 1 = 4$, so both are optimal.

The cut $\{s, a\}$ also has the capacity $1 + 1 + 2 = 4$. Take the mean of the two cuts: $\pi(a) = \frac12$, $\pi(b) = 1$ and $y = (\frac12, 1, \frac12, \frac12, 0)$. The value is $\frac32 + 1 + \frac12 + 1 + 0 = 4$. This solution is optimal, and it is not a cut.
:::

::: solution exr:fcut-preflow-not-flow
1. Here $n = 3$. The start brings 2 units to $a$. Step 1 relabels $a$ to the height 1, and step 2 pushes 1 unit to $t$. Now $at$ is full, and $a$ cannot reach $t$ in $D_f$. The cut $\{s, a\}$ has the capacity 1, and it is smallest, since 1 unit has arrived. But $a$ still has the excess 1. The preflow is a flow only after $a$ goes up to the height 4 and sends this unit back.
2. Let $U$ be the set of the vertices that cannot reach $t$. It contains $s$, because there is a height function, and it does not contain $t$. All active vertices are in $U$. Let $a$ be an arc from $U$ to a vertex outside. If $a$ had room, its first vertex could reach $t$. So $f(a) = u(a)$. Let $a$ be an arc that enters $U$. If $f(a) > 0$, the reverse arc would have room, and its first vertex, which is in $U$, could reach $t$. So $f(a) = 0$. The sum of all excesses outside of $U$ is $f(\delta^+(U)) - f(\delta^-(U)) = u(\delta^+(U))$. Outside of $U$ only $t$ has an excess that is not 0. Hence $\operatorname{ex}_f(t) = u(\delta^+(U))$. Now let $W$ be any $s$-$t$ cut. The vertices outside of $W$ have no negative excess. So
$$ \operatorname{ex}_f(t) \le \sum_{v \notin W} \operatorname{ex}_f(v) = f(\delta^+(W)) - f(\delta^-(W)) \le u(\delta^+(W)) . $$
So $U$ is a smallest cut.
:::

::: solution exr:fcut-tree-cut
A tree is connected, so each cut contains an edge and costs at least the smallest capacity $q$. If you remove one edge, the tree falls into two parts, and the cut between them contains only this edge. So $\lambda(G) = q$. A cut with two or more edges costs more than $q$, because all capacities are positive. So the global minimum cuts are the cuts of single edges with the capacity $q$, and their number is the number of these edges.
:::

::: solution exr:fcut-two-decompositions
There are no cycles, and there are four paths from $s$ to $t$: over $a$ or $b$, then over $d$ or $e$. Let $x$ be the amount on the path over $a$ and $d$. The arc $ac$ carries 1, so the path over $a$ and $e$ has the amount $1 - x$. The arc $cd$ carries 1, so the path over $b$ and $d$ has $1 - x$. Then the path over $b$ and $e$ has $x$. Each $x$ with $0 \le x \le 1$ gives a decomposition. Only $x = 0$ and $x = 1$ give integers. In both cases there are two paths with the amount 1.
:::

::: solution exr:fcut-lower-bounds
Write $f = \ell + g$. Then $0 \le g \le u - \ell$, and $g$ must have the supplies
$$ b(v) - \ell(\delta^+(v)) + \ell(\delta^-(v)) = b(v) + \operatorname{ex}_\ell(v) . $$
Their sum is again 0. The cost is $c(f) = c(\ell) + c(g)$, and $c(\ell)$ is fixed. So $f$ is cheapest exactly if $g$ is cheapest in the new problem. In @eq:fcut-slack for $g$ the condition $g(a) < u(a) - \ell(a)$ means $f(a) < u(a)$, and $g(a) > 0$ means $f(a) > \ell(a)$. So the rule is
$$ c_\pi(a) \ge 0 \ \text{ if } f(a) < u(a) \quad \text{and} \quad c_\pi(a) \le 0 \ \text{ if } f(a) > \ell(a) . $$
:::

::: solution exr:fcut-shortest-path
One unit along a shortest path is a flow of value 1 with the cost $\delta(s, t)$. Now let $f$ be any flow of value 1. By @thm:fcut-decomposition it is a sum of paths from $s$ to $t$ and of cycles, with positive amounts. The amounts of the paths have the sum 1, and each path costs at least $\delta(s, t)$. Each cycle costs at least 0. So $c(f) \ge \delta(s, t)$.

If $D$ has a negative cycle $C$, add $x$ units around $C$ to a flow of value 1. The capacities are infinite, so each $x \ge 0$ is allowed, and the cost falls without a bound. There is no cheapest flow. This is also true if no path from $s$ to $t$ meets $C$.
:::

::: solution exr:fcut-vertex-capacities
Replace each $v \ne s, t$ by two vertices $v'$ and $v''$ with an arc from $v'$ to $v''$ of capacity $w(v)$ and cost $q(v)$. All arcs that entered $v$ now enter $v'$, and all arcs that left $v$ now leave $v''$. Their capacities and costs stay. A flow in the new network is the same as a flow in $D$, where the arc $v'v''$ carries what runs through $v$. So the vertex capacities hold, and the costs agree.

If $k$ and all capacities are integers, the new network has integral data. A cheapest flow exists, since the capacities are finite, provided that there is a flow of value $k$ at all. By the first fact at the end of @sec:fcut-mean-cycle one of the cheapest flows is integral. If an infinite capacity is allowed, we must also exclude a negative cycle of infinite arcs.
:::

::: solution exr:fcut-three-numbers
If the numbers come from a graph, the argument after @eq:fcut-ultra shows that the two smallest of each three are equal.

Now let the condition hold. Then @eq:fcut-ultra is true for each three vertices, whichever of the numbers is the smallest. With induction $\lambda(x, y)$ is at least the smallest number on any path from $x$ to $y$ in the complete graph. Let $T$ be a spanning tree of the complete graph with the largest sum of the numbers $\lambda$ on its edges, and let $q$ be the smallest number on the path in $T$ from $x$ to $y$. We have just seen $\lambda(x, y) \ge q$. If $\lambda(x, y) > q$, exchange the edge with the number $q$ for the edge $xy$. This gives a spanning tree with a larger sum, a contradiction. So $\lambda(x, y) = q$.

Take $T$ as the graph, with the numbers of its edges as capacities. A cut between $x$ and $y$ contains an edge of the path between them, and the edge with $q$ alone gives a cut. So the smallest cut between $x$ and $y$ has the capacity $q = \lambda(x, y)$.
:::

::: solution exr:fcut-star
A set with $k$ vertices, $1 \le k \le n - 1$, has the cut capacity $k(n - k)$. We have $k(n-k) - (n-1) = (k-1)(n-1-k) \ge 0$, with equality only for $k = 1$ and $k = n - 1$. So $\lambda(x, y) = n - 1$ for each pair. In a Gomory-Hu tree each edge shows a cut with this capacity. So without the edge one of the two parts is a single vertex, and each edge has a leaf at one end. A tree with $n \ge 3$ vertices and this property is a star: if two vertices had two or more neighbors each, the path between them would contain an edge without a leaf. Conversely, a star with the labels $n - 1$ shows a smallest cut for each edge. So there are exactly $n$ Gomory-Hu trees, one star for each center.
:::

::: solution exr:fcut-machines
The vertices are $s$, $t$ and two vertices $i'$ and $i''$ for each job. The arc from $i'$ to $i''$ has the lower bound 1 and the capacity 1. There are arcs from $s$ to each $i'$, from each $i''$ to $t$, and from $i''$ to $j'$ if $b_i + r_{ij} \le a_j$, all with the capacity 1. An arc from $t$ to $s$ has the cost 1 and the number of jobs as its capacity. All other costs are 0. We look for a cheapest circulation.

One machine for each job gives a circulation, so one exists, and by @exr:fcut-lower-bounds and @sec:fcut-mean-cycle there is an integral cheapest one. Without the arc $ts$ the network has no cycle, because time goes forward on each arc between jobs. So the circulation without this arc is a sum of paths from $s$ to $t$ with the amount 1. Each path is the list of the jobs of one machine, and each job is on exactly one path. The cost is the number of paths. Conversely each plan for the machines gives a circulation.

In the example job 4 can follow job 1, since $10 + 1 \le 11$. Job 3 cannot follow job 1, since $11 > 10$, and job 4 cannot follow job 2, since $12 > 11$. So at most one arc between jobs exists, and the smallest number is 3 machines.
:::

::: solution exr:fcut-planar
Let $G' = G + e_0$. Since $G$ is connected, $e_0$ lies on a cycle of $G'$, and so $F_1 \ne F_2$.

*From a cut to a path.* Let $U$ contain $s$ and not $t$, and let $S$ be the cut of $U$ in $G'$. It consists of $\delta(U)$ and $e_0$. The border of a face is a closed walk. It changes between $U$ and the outside an even number of times. So in the graph of the dual edges $e^*$, $e \in S$, each vertex has even degree. Without $e_0^*$ exactly $F_1^*$ and $F_2^*$ have odd degree. Each component of a graph has an even number of vertices of odd degree, so both are in the same component. Hence the dual edges of $\delta(U)$ contain a path from $F_1^*$ to $F_2^*$. Its length is at most $u(\delta(U))$. So the distance is at most $\lambda(s, t)$.

*From a path to a cut.* Take a shortest path from $F_1^*$ to $F_2^*$ that visits no vertex twice, and close it with $e_0^*$. This is a simple closed curve. It crosses $e_0$ exactly once, so $s$ and $t$ are on different sides of it. Let $U$ be the set of the vertices on the side of $s$. An edge of $G$ from $U$ to a vertex outside crosses the curve, so its dual edge is on the path. Hence $u(\delta(U))$ is at most the length of the path, and $\lambda(s, t)$ is at most the distance.
:::

::: solution exr:fcut-random-st
In a cut between $s$ and $t$ each $v_i$ costs 1 if it is on the side of $s$, and 3 if it is on the side of $t$. So the smallest cut has all $v_i$ on the side of $s$. It is unique, and its capacity is $n - 2$.

The algorithm returns it only if no edge at $t$ is ever chosen. Then each contraction takes one $v_i$ into the group of $s$. When $j$ of the $v_i$ are left, the edges between $s$ and them have the capacity $3j$ together. The edges at $t$ have $n - 2$ together. So the next step is good with the probability
$$ \frac{3j}{3j + (n - 2)} \le \frac{3j}{3j + j} = \frac34 . $$
There are $n - 2$ steps, for $j = n - 2, \dots, 1$, and the product is at most $(3/4)^{n-2}$.

The cut $\{v_i\}$ has the capacity 4, and $n - 2 \ge 5$. So the cut between $s$ and $t$ is no global minimum cut, and the theorem says nothing about it.
:::

::: solution exr:fcut-random-trees
The test `TestRandomTrees` of the package makes these graphs. A graph is connected exactly if its global minimum cut is positive. The table shows the results for 1000 connected graphs with ten vertices.

| $p$ | different labels, on average | a single vertex is a global minimum cut |
| --- | --- | --- |
| 0.2 | 6.62 | 734 times |
| 0.3 | 7.13 | 868 times |
| 0.5 | 7.66 | 976 times |

At most nine labels are possible. With more edges, larger groups have many edges to the outside, and the weakest place is almost always a single vertex.
:::

::: solution exr:fcut-lean-cut
Both sides are sums over all ordered pairs $(v, x)$. So it is enough to compare the terms of one pair. There are 16 cases, for the question which of $v$ and $x$ are in $U$ and in $W$. In each case the claim is one of $0 \le 0$, $w \le w$, $2w \le 2w$ and $0 \le 2w$.

```lean
import Mathlib

variable {V : Type*} [Fintype V] [DecidableEq V]

/-- The sum of the weights of the ordered pairs that leave `U`. -/
def cut (w : V → V → ℝ) (U : Finset V) : ℝ :=
  ∑ v, ∑ x, if v ∈ U ∧ x ∉ U then w v x else 0

theorem cut_inter_add_cut_union (w : V → V → ℝ) (hw : ∀ v x, 0 ≤ w v x) (U W : Finset V) :
    cut w (U ∩ W) + cut w (U ∪ W) ≤ cut w U + cut w W := by
  simp only [cut, ← Finset.sum_add_distrib]
  refine Finset.sum_le_sum fun v _ => Finset.sum_le_sum fun x _ => ?_
  have := hw v x
  by_cases h1 : v ∈ U <;> by_cases h2 : v ∈ W <;> by_cases h3 : x ∈ U <;> by_cases h4 : x ∈ W <;>
    simp [h1, h2, h3, h4, this]
```

If $w$ is symmetric and $w(v, x)$ is the capacity of all edges between $v$ and $x$, then `cut w U` is $u(\delta(U))$.
:::

::: solution exr:fcut-fifo
Let $\Phi$ be the largest height of an active vertex, and 0 if there is none. At the start $\Phi = 0$. In a pass each vertex is handled at most once.

*A pass without a relabel.* All vertices that are active after the pass received a push during it. A push from $v$ goes to the height $h(v) - 1$. So $\Phi$ falls by at least 1. If no vertex is active after the pass, this is also true, because an active vertex that pushes has at least the height 1.

*A pass with relabels.* Let $w$ be active after the pass, with the height $\Phi$. At the last push to $w$, from $v$, we had $h(v) = h(w) + 1$, and $w$ was not relabeled later. At the start of the pass $v$ was active. So $h(w)$ is less than the old value of $\Phi$ plus the increase of the height of $v$ in this pass. Hence the rise of $\Phi$ is at most the sum of all increases of heights in the pass.

By the proof of @thm:fcut-push-relabel each height is at most $2n - 1$, so all increases together are less than $2n^2$. There are fewer than $2n^2$ passes with a relabel. In the other passes $\Phi$ falls by at least 1, and it rises by less than $2n^2$ in total. So there are fewer than $2n^2$ of them, and at most $4n^2$ passes together.

After a push that is not saturating, the excess of the vertex is 0, and its handling ends. So each pass has at most $n$ such pushes, and all passes have at most $4n^3$. The proof of the theorem counts $O(nm)$ steps for the saturating pushes, the relabels and the walks through the lists. Together this is $O(nm + n^3)$.
:::

::: solution exr:fcut-tree-separation
The polytope asks for $\lvert U \rvert - x(E[U]) \ge 1$ for each nonempty set $U$. Put $p(v) = 1 - \frac12 x(\delta(v))$. The given equation shows
$$ \lvert U \rvert - x(E[U]) = \sum_{v \in U} p(v) + \tfrac12 x(\delta(U)) . $$
Build a network with the vertices of $G$ and two new vertices $s$ and $t$. Each edge $e$ of $G$ becomes two opposite arcs of capacity $\frac12 x_e$. If $p(v) \ge 0$, there is an arc from $v$ to $t$ of capacity $p(v)$. If $p(v) < 0$, there is an arc from $s$ to $v$ of capacity $-p(v)$. The cut $\{s\} \cup U$ has the capacity
$$ \tfrac12 x(\delta(U)) + \sum_{v \in U,\ p(v) \ge 0} p(v) + \sum_{v \notin U,\ p(v) < 0} (-p(v)) = \lvert U \rvert - x(E[U]) + q , $$
where $q = \sum_{p(v) < 0} (-p(v))$ does not depend on $U$.

The set $U$ must not be empty. So for each vertex $r$ add an arc from $s$ to $r$ with a capacity larger than the sum of all others, and compute a smallest cut. It has $r$ in $U$, and the new arc does not count. These are $n$ computations. If the smallest value of $\lvert U \rvert - x(E[U])$ that appears is less than 1, its $U$ gives a violated inequality. Otherwise $x$ is in the polytope.
:::

::: solution exr:fcut-alpha-cuts
Let $\delta(U)$ be a cut with a capacity of at most $\alpha \lambda(G)$. Here $\lambda(G) > 0$, since $G$ is connected. When the graph has $i > r$ vertices, each of them is a cut of $G$ and has at least the capacity $\lambda(G)$. So the total capacity is at least $i \lambda(G)/2$, and the next step destroys $\delta(U)$ with a probability of at most $2\alpha/i = r/i$. The cut survives until $r$ vertices are left with a probability of at least
$$ \prod_{i=r+1}^{n} \frac{i - r}{i} = \frac{(n-r)!\, r!}{n!} = \binom nr^{-1} . $$
Now choose one of the $2^{r-1} - 1$ cuts of the last $r$ vertices, each with the same probability. So the fixed cut $\delta(U)$ is the result with a probability of at least $1/\bigl((2^{r-1} - 1)\binom nr\bigr)$. Different cuts are different results, and the sum of the probabilities is at most 1. So there are at most $(2^{r-1} - 1)\binom nr$ such cuts. Since $2^{r-1} \le r!$, this is at most $r!\, \frac{n^r}{r!} = n^{2\alpha}$. For $r = 2$ we get @thm:fcut-karger back.
:::

::: solution exr:fcut-hu
1. Let $U$ separate both pairs. The first good must bring its value across $\delta(U)$, and so must the second one. So the sum of the values is at most $\sum_{e \in \delta(U)} (\lvert f_1(e) \rvert + \lvert f_2(e) \rvert) \le u(\delta(U))$.
2. Let $\lambda_i = \lambda(s_i, t_i)$. If $\lambda_1 \ge M$, then $k_2 = 0$. Otherwise $k_1 = \lambda_1 < M$, and we show $M \le \lambda_1 + \lambda_2$. Let $U$ be a smallest cut between $s_1$ and $t_1$. It does not separate $s_2$ and $t_2$, because its capacity is less than $M$. Take the complement if necessary, so that $s_2, t_2 \notin U$. Let $W$ be a smallest cut between $s_2$ and $t_2$. If it separates $s_1$ and $t_1$, then $M \le \lambda_2$. Otherwise we can assume $s_1, t_1 \notin W$. Then $U \cup W$ separates both pairs. Each edge of $\delta(U \cup W)$ is in $\delta(U)$ or in $\delta(W)$. So $M \le \lambda_1 + \lambda_2$.
3. Replace each edge by two opposite arcs. Add a source $s$ with arcs to $s_1$ of capacity $k_1$ and to $s_2$ of capacity $k_2$, and a sink $t$ with arcs from $t_1$ of capacity $k_1$ and from $t_2$ of capacity $k_2$. We show that each cut $\{s\} \cup U$ has at least the capacity $k_1 + k_2$. The new arcs at the pair $i$ add 0 if $s_i \in U$ and $t_i \notin U$, and at least $k_i$ in all other cases. If both pairs add at least $k_i$, we are done. If only the pair 1 adds 0, then $u(\delta(U)) \ge \lambda_1 \ge k_1$, and the pair 2 adds $k_2$. If only the pair 2 adds 0, then $u(\delta(U)) \ge \lambda_2 \ge k_2$ by part 2, and the pair 1 adds $k_1$. If both add 0, then $U$ separates both pairs, and $u(\delta(U)) \ge M = k_1 + k_2$. So there is a flow of value $k_1 + k_2$. It fills all new arcs. Subtract what runs in opposite directions on the same edge. This gives $f$ with $\lvert f(e) \rvert \le u(e)$. Nothing in the proof changes if we exchange the names $s_2$ and $t_2$, and this gives $g$.
4. Let $f_1 = \frac12(f + g)$ and $f_2 = \frac12(f - g)$. In $f$ the vertex $s_2$ sends out $k_2$, and in $g$ it receives $k_2$. So $f_1$ brings $k_1$ from $s_1$ to $t_1$, and the second pair cancels. In the same way $f_2$ brings $k_2$ from $s_2$ to $t_2$, and the first pair cancels. For each edge
$$ \lvert f_1(e) \rvert + \lvert f_2(e) \rvert = \max(\lvert f(e) \rvert, \lvert g(e) \rvert) \le u(e) . $$
So the sum $k_1 + k_2 = M$ is reached. For integral capacities $M$, $k_1$ and $k_2$ are integers, and $f$ and $g$ can be integral. So $f_1$ and $f_2$ are multiples of $\frac12$.

   Integral flows are not enough. Take a cycle $a, b, c, d$ and four more edges $s_1 a$, $s_2 b$, $t_1 c$, $t_2 d$, all with the capacity 1. Send $\frac12$ around each side of the cycle for both goods. Each edge of the cycle is full, and both values are 1. So $M = 2$, since at most 1 unit can leave each source. An integral flow of the first good with the value 1 uses both cycle edges at $b$ or both at $d$. Then the second good cannot leave $b$ or cannot reach $d$. So integral flows reach only the sum 1.
:::
