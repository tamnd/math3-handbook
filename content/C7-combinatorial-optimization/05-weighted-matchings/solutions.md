---
title: Solutions
---

## Check yourself

::: answer chk:wmat-opening
1. Only the rules for AB and AH, since $4 + 2 > 5$. For AC we get $4 + 2 = 6$, which is allowed.
2. The rules get weaker, so the circles are still allowed and still prove that 18 km are needed. Now AB is not tight. So AH, BE, CF, DG is the only pairing with 18 km, and the other one has 19.
3. $9 \cdot 7 \cdot 5 \cdot 3 = 945$.
4. In the sum over the pairs each town occurs exactly once, so its sign does not matter. We used that no radius is negative for two towns without a road: we left out the radii of the towns on the way.
:::

::: answer chk:wmat-hungarian
1. The tight pairs are 1a, 1b, 1d, 2c, 3d and 4b. Job a is tight only for person 1. So 4 gets b, 2 gets c, and 3 gets d. There is no second assignment.
2. Take $u = (-1, 0, 0)$ and $v = (1, 1, 0)$.
3. The price $u_2$ goes up by 5, and all else can stay. Each assignment costs 5 more, so the best one is the same.
4. In the rounds of the persons 1, 2 and 3 and in the first round of person 4. Such a round puts a new job into $J$ without a change of the prices. If this job is free, the matching grows.
:::

::: answer chk:wmat-time
1. The path $g, f, e, d, c, b, a, r$. It does not need a bridge, since $d$ was outer from the start.
2. If the bases are equal, both ends are in the same shrunk vertex. Then the edge lies inside it and gives no new cycle, so the program skips it.
3. There are 10: the partners of the 7 inner vertices and the 3 roots.
4. The proof counts a phase that stops at the first path.
:::

::: answer chk:wmat-dual
1. For all $s, t \ge 0$ with $s + t = 9$. A road across has $\frac12 + s + t + \frac12 = 10$ km, and the value is $3 + s + t = 12$.
2. Only the cuts of $\{a, b, c\}$ and $\{d, e, f\}$, and this is the same cut. There the sum is 0.
3. Such a set has the same cut as the vertex that is missing. The variable of this vertex can do the same work, and it is even free.
4. None. The prices are the variables of the vertices.
:::

::: answer chk:wmat-blossom
1. The edges $ac$, $bc$, $ad$, $be$ and $cf$ are tight, and $ab$ has the slack 1. The solution is not the only optimal one. For example, take 1 from $y_a$ and add 1 to $y_d$.
2. In limit 2 both ends are outer, so the sum at the edge grows by $2\varepsilon$. In limit 1 only one end is outer.
3. Only the node $p = q$ stays, and it is inner. The four others leave the tree as two matched pairs.
4. No. All edges on its cycle are tight. In the example the edge $ab$ would close the same cycle at once, and the program would shrink and expand forever.
:::

::: answer chk:wmat-correct
1. The number $\varepsilon$ can be 0. For real costs the positive numbers $\varepsilon$ could also get smaller and smaller, so that the value never passes some bound.
2. The second answer, since 9 is odd. If the graph is complete, then $G - A$ has at most one component. This is more than $\lvert A \rvert$ only for $A = \emptyset$.
3. In the count of the expansions. The vertices of a new blossom stay outer in the phase. So the blossom is not expanded before the next phase, and only the old blossoms count.
4. Two. A blossom with 7 vertices and all blossoms inside it are at most $(7 - 1)/2 = 3$.
:::

::: answer chk:wmat-variants
1. $Y = (\frac12, \frac32, \frac32, \frac12)$ has the sum 4, and the two outer edges have the weight 4.
2. An edge can cost more than the two cheapest edges at its ends together. A matching of the largest weight never contains it: without this edge the weight is larger.
3. The largest size is the smallest value of $\sum_v Y_v + \sum_S \frac{\lvert S \rvert - 1}{2} z_S$, where each edge gets at least 1 from its ends and from the odd sets around it.
4. Two edges with the cost 2. On the right side the sum of the $m_v$ is 3, and each edge has the weight 1. This gives $3 - 1 = 2$.
:::

::: answer chk:wmat-t-join
1. Let the path be 1, 2, 3, 4. The only one is $\{12, 23\}$.
2. For a walk from A to $x$ the edges that are used twice form a join for $T \mathbin{\triangle} \{A, x\}$. The best ends are D, with the road EH twice, and H, with the road DE twice. Both walks have $57 + 4 = 61$ km.
3. At $c(J) \le d(N)$, and where the edges of $J'$ outside the paths are left out.
4. The graph $G$ is connected, and we only add edges.
:::

::: answer chk:wmat-computing
1. A perfect matching can have no edge in the cut of an even set. So a positive number at such a set would add something to the bound that no matching pays for.
2. By weak duality no dual solution has the value of this matching. So the checker reports that the two values differ, or that an edge carries too much.
3. A perfect matching has $n/2$ edges, so its two costs differ by at most $\frac n2 \delta$. We use this once for the matching that we found and once for the best one.
:::

## Exercises

::: solution exr:wmat-two-assignments
At the start $u = (2, 1, 2)$ and $v = (0, 0, 0)$, and the tight pairs are 1a, 2a and 3c. Person 1 takes a. In the phase of person 2 the first round has $\varepsilon = 0$ and reaches a, which belongs to 1. Now $P = \{2, 1\}$ and $J = \{a\}$. The smallest slack is 1, at 2b and at 1b. So $u = (3, 2, 2)$ and $v = (-1, 0, 0)$. Job b is free, and one of the persons 1 and 2 takes it. Person 3 takes c. The cost is 6, and the sum of the prices is $7 - 1 = 6$.

A cheapest assignment has only tight pairs. These are now 1a, 1b, 2a, 2b and 3c. So 3 gets c, and there are exactly two cheapest assignments: 1a, 2b, 3c with $2 + 2 + 2$ and 1b, 2a, 3c with $3 + 1 + 2$ hours.
:::

::: solution exr:wmat-four-towns
The distances are AB 5, AC 6, AD 11, BC 5, BD 8 and CD 5. The pairs AB and CD have 10 km. The circles with the radii 3, 2, 3, 2 for A, B, C, D have the sum 10. They fulfill all rules: $3 + 2 \le 5$ for AB, BC and CD, $3 + 3 \le 6$ for AC, $3 + 2 \le 11$ for AD, and $2 + 2 \le 8$ for BD.

For A, B, E, H the distances are AB 5, AH 5, AE 9, and 4 for BE, BH and EH. The pairs AB, EH and also AH, BE have 9 km. The radius 3 for A and 2 for the three others prove it.
:::

::: solution exr:wmat-blocks
Let the crossings be the points $(x, y)$ with $0 \le x \le 3$ and $0 \le y \le 2$. The six points $(1,0)$, $(2,0)$, $(1,2)$, $(2,2)$, $(0,1)$ and $(3,1)$ have the degree 3, and the six others have the degrees 2 and 4. By @thm:wmat-postman and @thm:wmat-t-join we need a cheapest matching of the six points with their distances.

The points $(0,1)$ and $(3,1)$ are 3 apart, and each of them is at least 2 away from the four others. If they are partners, the matching costs at least $3 + 1 + 1 = 5$. If not, it costs at least $2 + 2 + 1 = 5$. The pairs $(1,0)(2,0)$, $(1,2)(2,2)$ and $(0,1)(3,1)$ cost $1 + 1 + 3 = 5$. So the shortest walk has the length $17 + 5 = 22$.
:::

::: solution exr:wmat-no-join
In a $T$-join the component with $a$ and $b$ contains an even number of vertices of $T$, by @lem:wmat-join-paths. For $T = \{a, c\}$ it contains one. There are four sets of edges. They are $T$-joins for $\emptyset$, $\{a, b\}$, $\{c, d\}$ and $\{a, b, c, d\}$. So there is exactly one $T$-join for each of these four sets, and none for the others.
:::

::: solution exr:wmat-price-change
1. For a pair in the tree $i \in P$ and $j \in J$. The price $u_i$ goes up by $\varepsilon$, and $v_j$ goes down by $\varepsilon$. So the sum stays.
2. The sum of the prices changes by $\varepsilon \lvert P \rvert - \varepsilon \lvert J \rvert = \varepsilon$, since $\lvert P \rvert = \lvert J \rvert + 1$. At the start the sum is the sum of the smallest entries of the rows, and at the end it is the least cost. So the sum of all $\varepsilon$ is the difference of these two numbers. In Section 5.2 it is $6 - 4 = 2$, and the run had $\varepsilon = 1$ two times.
:::

::: solution exr:wmat-bottleneck
For a number $t$ let $G_t$ be the bipartite graph of all pairs with $s_{ij} \ge t$. There is an assignment with smallest quality at least $t$ if and only if $G_t$ has a perfect matching. If $t$ grows, then $G_t$ loses edges. So sort the at most $n^2$ different values and look for the largest good value $t$ by halving the list. The smallest value is always good. This needs at most $\lceil \log_2 n^2 \rceil + 1 = O(\log n)$ tests, and each one is a search for a largest matching. The perfect matching of the last good $G_t$ is the answer.
:::

::: solution exr:wmat-greedy-half
Let $M$ be the greedy matching and $M^*$ one of the largest weight. Take $e \in M^*$. The greedy method stops only when each edge has a common vertex with an edge of $M$, or is in $M$. Let $g(e)$ be the first edge that it takes and that is $e$ or has a common vertex with $e$. At this moment $e$ was still possible, so $w_{g(e)} \ge w_e$. An edge of $M$ has two ends, and each end is in at most one edge of $M^*$. So each edge of $M$ is $g(e)$ for at most two edges $e$. All weights are nonnegative, and so $w(M^*) \le 2 w(M)$.

On a path with the weights $1, 1 + \delta, 1$ and $\delta > 0$ the greedy method takes the middle edge. The factor is $(1 + \delta)/2$, and this comes as near to $\frac12$ as we like.
:::

::: solution exr:wmat-concave
Let $M$ be a best matching with $k - 1$ edges and $M'$ one with $k + 1$ edges. Each vertex has degree at most 2 in $(V, M \mathbin{\triangle} M')$. So the components are paths and cycles, and their edges are in $M$ and in $M'$ by turns. A cycle has as many edges of $M'$ as of $M$, and on a path the numbers differ by at most 1. Since $M'$ has two edges more, there is a path $P$ with one more edge of $M'$. Now $M \mathbin{\triangle} P$ and $M' \mathbin{\triangle} P$ are matchings, and both have $k$ edges. Together they contain the same edges as $M$ and $M'$ together, with the same multiplicity. So $f(k-1) + f(k+1) = w(M) + w(M') \le 2 f(k)$.

The proof did not use that the graph is bipartite. The claim is true in each graph.
:::

::: solution exr:wmat-undirected-path
There are finitely many $\{s, t\}$-joins, and one exists, so there is a cheapest one $J$. By @lem:wmat-join-paths it contains a path $P$ from $s$ to $t$. In $J \setminus P$ each degree is even, so this set consists of cycles without common edges. Each cycle costs at least 0, and so $c(P) \le c(J)$. The edges of any path $Q$ from $s$ to $t$ form an $\{s, t\}$-join. So $c(P) \le c(J) \le c(Q)$, and $P$ is a cheapest path.

To compute $J$, use @eq:wmat-join-negative: take the set $E^-$ of the edges of negative cost, find a cheapest $(\{s, t\} \mathbin{\triangle} T^-)$-join for the costs $\lvert c_e \rvert$ with @thm:wmat-t-join, and take the symmetric difference with $E^-$. Then follow the edges of $J$ from $s$ until you reach $t$, and leave out each closed part of the way.
:::

::: solution exr:wmat-join-exists
If there is a $T$-join, the numbers are even by @lem:wmat-join-paths. Now let them be even. In each component put the vertices of $T$ into pairs, and choose a path for each pair. By @eq:wmat-join-sum the symmetric difference of all these paths is a $T$-join.

Let $G$ be a tree, let $J$ be a $T$-join, and let $e$ be an edge. Without $e$ the tree has two parts. Let $K$ be one of them. The sum of the degrees in $(V, J)$ over the vertices of $K$ counts each edge of $J$ inside $K$ twice and $e$ once, if $e \in J$. The sum has the same parity as $\lvert T \cap K \rvert$. So $e \in J$ if and only if $\lvert T \cap K \rvert$ is odd. This describes $J$ completely, so there is at most one.
:::

::: solution exr:wmat-directed-postman
Let a closed walk use the street $a$ exactly $k_a \ge 1$ times, and put $f_a = k_a - 1 \ge 0$. The walk enters each crossing $v$ as often as it leaves it. So the number of additional ways out of $v$ minus the number of additional ways into $v$ is $b_v$, the number of streets into $v$ minus the number of streets out of $v$. This $f$ is an integer flow with the supply $b_v$ at $v$. All $b_v$ together have the sum 0.

Such a flow can be cut into directed paths and cycles, where $b_v$ paths start at each $v$ with $b_v > 0$ and $-b_v$ paths end at each $v$ with $b_v < 0$. The cycles cost at least 0, and a path costs at least the distance of its ends. So make $b_v$ persons for each $v$ with $b_v > 0$ and $-b_v$ jobs for each $v$ with $b_v < 0$. The cost of a pair is the length of a shortest directed path. These lengths are finite, since each crossing can be reached from each other one. Each flow costs at least as much as a cheapest assignment. On the other hand, the shortest paths of a cheapest assignment give a flow with this cost, by @thm:wmat-egervary an integer one. Add one copy of $a$ for each time that a path uses it. Now each crossing has as many streets in as out, and the graph is connected. By @thm:dig-euler-directed there is a closed walk through all streets and copies.

A street can be used three times. Take three streets from $x$ to $y$ and one from $y$ to $x$. Then each closed walk that uses all streets goes from $y$ to $x$ at least three times.
:::

::: solution exr:wmat-town-cover
The smallest costs are 5 for A, C and F and 4 for B, D, E, G and H. The sum is 35. The road CF has the weight $5 + 5 - 5 = 5$, and FG has $5 + 4 - 6 = 3$. All other roads have the weight 4. A matching has at most four edges, so its weight is at most $5 + 3 \cdot 4 = 17$. The pairs AB, CF, DG and EH reach this. So a cheapest edge cover costs $35 - 17 = 18$ km.

This is the least length of a pairing in @ex:wmat-towns, and the cover is this pairing. The circles prove it again: each town needs a road at it, and no radius is negative.
:::

::: solution exr:wmat-laminar
1. Put $y_S = 1$ for $S = \{1,2,3\}$ and for $S = \{3,4,5\}$, and 0 for all other variables. Each edge carries exactly its cost, so all edges are tight. The value is 2. The matching 12, 36, 45 costs $0 + 2 + 0 = 2$, so the solution is optimal. The two sets have the vertex 3 in common, and neither contains the other.

2. The graph has a perfect matching. So $n$ is even, and the dual values have an upper bound. By duality there is an optimal dual solution. Fix a vertex $r$. If $r \in S$ and $y_S > 0$, then add $y_S$ to the variable of $V \setminus S$ and put $y_S = 0$. If $V \setminus S$ is one vertex $u$, add it to $y_u$. Nothing changes in the constraints or in the value, since the cut is the same. So there are optimal solutions in which $y_S > 0$ only for sets without $r$. They form a nonempty polyhedron. On it the linear function
$$ \Phi(y) = \sum_S y_S \lvert S \rvert \lvert V \setminus S \rvert $$
is nonnegative, so it has a minimum. Let $y$ be a solution with the smallest $\Phi$.

Suppose that $R$ and $S$ have positive variables, that they have a common vertex, and that neither contains the other. Let $\eta > 0$ be the smaller one of $y_R$ and $y_S$. Take $\eta$ from both of them.

*Case 1: $\lvert R \cap S \rvert$ is odd.* Then $\lvert R \cup S \rvert$ is odd too. Add $\eta$ to the variables of $R \cap S$ and of $R \cup S$. The value stays the same. If an edge is in $\delta(R \cap S)$ or in $\delta(R \cup S)$, then it is in $\delta(R)$ or $\delta(S)$, and if it is in both of the first ones, it is in both of the last ones. So no edge carries more than before. The sum of the two sizes is the same, but the smaller size is smaller and the larger one is larger than before. The function $k \mapsto k(n - k)$ is strictly concave. So $\Phi$ becomes smaller. If $R \cap S$ is one vertex, its variable does not count in $\Phi$, and $\Phi$ becomes even smaller.

*Case 2: $\lvert R \cap S \rvert$ is even.* Then $R \setminus S$ and $S \setminus R$ are odd. Add $\eta$ to their variables. Again the value stays, and you can check in the same way that no edge carries more than before. Let $\lvert R \rvert = a$, $\lvert S \rvert = b$ and $\lvert R \cap S \rvert = t > 0$. Then $\Phi$ becomes smaller by at least $\eta$ times
$$ a(n-a) + b(n-b) - (a-t)(n-a+t) - (b-t)(n-b+t) = 2t(n - a - b + t) = 2t(n - \lvert R \cup S \rvert) . $$
This is positive, since $r \notin R \cup S$.

In both cases we get an optimal solution without $r$ in its sets and with a smaller $\Phi$. This contradicts the choice of $y$.
:::

::: solution exr:wmat-negative-join
1. Look at one edge $e$. If $c_e \ge 0$, then $e \notin E^-$. It counts $c_e$ on the left side if $e \in J$, and on the right side it is in $J \mathbin{\triangle} E^-$ in the same case. If $c_e < 0$, then $c(E^-)$ contains $c_e$. If $e \in J$, then $e \notin J \mathbin{\triangle} E^-$, and both sides have $c_e$. If $e \notin J$, then $e \in J \mathbin{\triangle} E^-$, and both sides have $c_e + \lvert c_e \rvert = 0$. The sum over all edges is @eq:wmat-join-negative.

The map $J \mapsto J \mathbin{\triangle} E^-$ takes the $T$-joins to the $(T \mathbin{\triangle} T^-)$-joins, and the same map takes them back. The number $c(E^-)$ is fixed. So $J$ is a cheapest $T$-join for $c$ if and only if $J \mathbin{\triangle} E^-$ is a cheapest join for the other set and the costs $\lvert c_e \rvert$. These costs are nonnegative, and @thm:wmat-t-join finds such a join.

2. Let $J$ be a cheapest $T$-join and $C$ a cycle. By @eq:wmat-join-sum the set $J \mathbin{\triangle} C$ is a $T$-join. Its cost is $c(J) - c(C \cap J) + c(C \setminus J)$, and this is at least $c(J)$. Now let the condition hold for each cycle, and let $J'$ be any $T$-join. In $J \mathbin{\triangle} J'$ each degree is even. So it consists of cycles $C_1, \dots, C_k$ without common edges. In $C_i$ the edges outside of $J$ are the edges of $J'$. So
$$ c(J') - c(J) = \sum_{i=1}^{k} \bigl( c(C_i \setminus J) - c(C_i \cap J) \bigr) \ge 0 . $$
:::

::: solution exr:wmat-triangle-inequality
Let $u, v, w$ be three different vertices. Add $c_{uv} \le c_{uw} + c_{wv}$ and $c_{uw} \le c_{uv} + c_{vw}$. This gives $0 \le 2 c_{vw}$. So all costs are nonnegative, and all variables start with half of the smallest cost, which is at least 0.

Suppose that no $y_v$ is negative before a round. A variable $y_v$ becomes smaller only if $v$ is an inner node and a single vertex. Then $v$ has an outer parent and an outer child in its tree. Let $u$ and $w$ be the ends of these two edges in the parent and in the child. The edges $uv$ and $vw$ are tight. With the numbers $p$ of @prop:wmat-half-integral this is $p(u) + y_v = c_{uv}$ and $y_v + p(w) = c_{vw}$. The parent and the child are different outermost nodes. So the edge $uw$ has the slack
$$ c_{uw} - p(u) - p(w) \le c_{uv} + c_{vw} - p(u) - p(w) = 2 y_v . $$
It joins two outer nodes, so limit 2 gives $\varepsilon \le y_v$. After the round $y_v - \varepsilon \ge 0$. At the end of the algorithm no radius is negative.
:::

::: solution exr:wmat-planar-cut
1. Go around a cycle. An edge of $\delta(U)$ takes you from $U$ to the outside or back, and at the end you are where you started. So the number of these edges is even. Now let each cycle have an even number of edges in $F$. Choose a spanning tree and a root. Let $U$ be the set of the vertices whose path from the root in the tree has an odd number of edges in $F$. An edge of the tree is in $F$ if and only if its ends are on different sides. An edge $uv$ outside of the tree closes a cycle with the tree. This cycle has an even number of edges in $F$. So $uv \in F$ if and only if the paths to $u$ and $v$ have different parity. For a loop both statements are false. Hence $F = \delta(U)$.

2. The degree of a face $f$ in $F^* = \{ e^* : e \in F \}$ is the number of sides of edges of $F$ that lie at $f$. The boundary of $f$ is one closed walk in $G$, because $G$ is connected, and it uses each edge once for each side at $f$. If $F = \delta(U)$, this walk changes the side of $U$ an even number of times, so the degree is even. Now let all degrees be even, and let $C$ be a cycle. Add the degrees of all faces inside $C$. Each edge of $F$ inside $C$ counts twice, and each edge of $F$ on $C$ counts once. The sum is even, so $\lvert F \cap C \rvert$ is even.

3. Let $J = E \setminus F$. At each face the degrees in $F^*$ and in $J^*$ add up to the degree in $G^*$. So all degrees in $F^*$ are even if and only if $J^*$ has an odd degree exactly at the faces of $T$. This says that $J^*$ is a $T$-join. A loop counts twice and does not matter for the parity. Since $w(F) = w(E) - w(J)$, a largest cut belongs to a cheapest $T$-join.

To compute it, put each loop of $G^*$ into $J$ if its weight is negative, and leave it out otherwise. For the other edges use @eq:wmat-join-negative and @thm:wmat-t-join. The graph $G^*$ has at most $m + 1$ vertices and $m$ edges, so the time is polynomial.

4. The map has the faces ABC, ABH and BEH with three roads, BCDE and CDGF with four roads, and the outer face with the seven roads AC, CF, FG, GD, DE, EH and HA. So $T$ has the first three faces and the outer one. The cheapest join has the roads AB and EH with 9 km: AB joins the faces ABC and ABH, and EH joins BEH and the outer face. So the largest cut has $57 - 9 = 48$ km. Its sides are A, B, D, F and C, E, G, H, and all roads except AB and EH go across.
:::

::: solution exr:wmat-thirty-points
The points of our test come from a generator with a fixed seed. A cheapest matching costs 2274, and the program needs 54 rounds. The dual solution has the same value and 10 moats, and the checker accepts it. The distances rounded up satisfy the triangle inequality, because $\lceil a + b \rceil \le \lceil a \rceil + \lceil b \rceil$. So by @exr:wmat-triangle-inequality no radius is negative. In our run the smallest one is $\frac32$. Other points give other numbers, but the radii stay nonnegative.

For the picture draw a circle around each point first, and then the moats from the inside to the outside. Rounding makes the costs a little larger than the distances, so two regions can overlap by a tiny amount.
:::

::: solution exr:wmat-lean-duality
For an odd set $S$ there is a $v \in S$ with $f(v) \notin S$, since otherwise $f$ would put the elements of $S$ into pairs. Then the terms of $v$ and of $f(v)$ both contain $z_S$. So each set gives at least $2 z_S$ to the sum over all $v$. The sum over $v$ counts each edge of the matching twice, and this is the reason for the factor 2.

```lean
import Mathlib

open Finset

variable {V : Type*} [DecidableEq V]

/-- A perfect matching leaves each odd set at least once. -/
theorem exists_crossing (f : V → V) (hf : ∀ v, f (f v) = v) (h0 : ∀ v, f v ≠ v)
    (S : Finset V) (hS : Odd S.card) : ∃ v ∈ S, f v ∉ S := by
  by_contra! h
  have h2 : ∑ _v ∈ S, (1 : ZMod 2) = 0 :=
    Finset.sum_involution (fun v _ => f v) (fun _ _ => by decide)
      (fun v _ _ => h0 v) (fun v hv => h v hv) (fun v _ => hf v)
  rw [Finset.sum_const, nsmul_one, ZMod.natCast_eq_zero_iff_even] at h2
  exact (Nat.not_even_iff_odd.mpr hS) h2

theorem weak_duality [Fintype V] (f : V → V) (hf : ∀ v, f (f v) = v) (h0 : ∀ v, f v ≠ v)
    (c : V → V → ℝ) (y : V → ℝ) (O : Finset (Finset V)) (hO : ∀ S ∈ O, Odd S.card)
    (z : Finset V → ℝ) (hz : ∀ S ∈ O, 0 ≤ z S)
    (h : ∀ v, y v + y (f v) + ∑ S ∈ O, (if (v ∈ S ↔ f v ∈ S) then 0 else z S)
      ≤ c v (f v)) :
    2 * (∑ v, y v + ∑ S ∈ O, z S) ≤ ∑ v, c v (f v) := by
  have hy : ∑ v, y (f v) = ∑ v, y v :=
    Equiv.sum_comp (Function.Involutive.toPerm f hf) y
  have hS : ∀ S ∈ O, 2 * z S ≤ ∑ v, (if (v ∈ S ↔ f v ∈ S) then 0 else z S) := by
    intro S hS
    obtain ⟨v, hv, hfv⟩ := exists_crossing f hf h0 S (hO S hS)
    have hsub : ∑ w ∈ ({v, f v} : Finset V), (if (w ∈ S ↔ f w ∈ S) then 0 else z S)
        ≤ ∑ w, (if (w ∈ S ↔ f w ∈ S) then 0 else z S) := by
      apply Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ _)
      intro w _ _
      split_ifs
      · exact le_rfl
      · exact hz S hS
    rw [Finset.sum_pair (h0 v).symm] at hsub
    simp only [hf, hv, hfv, true_iff, iff_true, ite_false] at hsub
    linarith
  have hsum := Finset.sum_le_sum fun v (_ : v ∈ univ) => h v
  rw [Finset.sum_add_distrib, Finset.sum_add_distrib, hy, Finset.sum_comm] at hsum
  have := Finset.sum_le_sum hS
  rw [← Finset.mul_sum] at this
  linarith
```
:::
