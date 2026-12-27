---
title: Solutions
---

## Check yourself

::: answer chk:gopt-opening
1. It costs 33. Four roads of 4 km are left, and three of them form the triangle BEH, so at most three are in the network. The town G now has only the road FG of 6 km. The other three roads cost at least 5 each. So the cost is at least $3 \cdot 4 + 6 + 3 \cdot 5 = 33$. The roads BE, BH, DE, FG, AB, BC and CF reach it.
2. Each pair has two towns, so a pairing covers an even number of towns.
3. There are $4!/2 = 12$ tours for five towns. The $3!/2 = 3$ tours for four towns are A, B, C, D and A, B, D, C and A, C, B, D.
:::

::: answer chk:gopt-instance
1. $E$ is the set of the edges, $\mathcal{F}$ is the family of the matchings, $c(e)$ is the weight of $e$, and the goal is a maximum. The empty set is a matching, so it is feasible.
2. Yes. An edge of negative cost makes each network cheaper, so a cheapest network contains all of them. If some of them form a cycle, the network contains this cycle.
3. $57 = 32 + 16 + 8 + 1$ has 6 bits. The number $2^{57}$ is a 1 with 57 zeros, so it has 58 bits.
:::

::: answer chk:gopt-good-algorithm
1. Yes. It makes $n - 1$ comparisons for $n$ items, and each number in the run comes from the input.
2. The second condition. If all $x_i$ are 1, the number of the digits of $y$ about doubles in each round, so after $n$ rounds it is about $2^n$. The first condition holds, with $2n$ arithmetic steps for $n$ numbers.
3. The entry stands in row 3 and column 3 after one pivot. By @eq:gopt-entry it is the determinant of the rows 1, 3 and the columns 1, 3, divided by the first pivot. This is $(2 \cdot 4 - 1 \cdot 1)/2 = \frac72$.
:::

::: answer chk:gopt-characterization
1. The jobs a and b and the person 4. The persons 1, 2 and 3 have edges only to a and b, and all other edges end in 4.
2. The multipliers $u = (1, 1, 1)$. The sum of the left sides is 0, and the sum of the right sides is $1 - 1 - 1 = -1$.
3. First count. If the two sides have different sizes, this is the certificate. Otherwise ask for a set $S$ of persons who have together fewer than $\lvert S \rvert$ possible jobs, or for a vertex cover with fewer vertices than there are persons. By @thm:hall and @thm:konig both exist if the program is right.
:::

::: answer chk:gopt-value-to-solution
1. The raise of AH is kept, since $\{AC, BH\}$ still costs 10, and so is the raise of BC. The raises of AC and BH go back. Those of AB and CH are kept. The result is the other solution $\{AC, BH\}$.
2. It returns $\emptyset$. After each raise the empty set still costs 0, so the value never changes and all raises are kept.
3. The value for $c$ is one number, and it says nothing about a single element. For each element, the answer for the raised cost says if some optimal solution that is left avoids this element. The set $S$ consists of these answers.
:::

::: answer chk:gopt-ratio
1. Its size is between 50 and 100. The matching has 50 edges, so each cover has at least 50 vertices, and the returned set is a cover.
2. Minimize the cost over all sets of $n/2$ pairs. Each pairing is such a set, and the costs are the same. On the map five pairs have the distance 4, and no distance is smaller. So the value is $4 \cdot 4 = 16$, against 18 for the best pairing.
3. If $\operatorname{opt} < 0$ and $\rho > 1$, then $\rho \operatorname{opt} < \operatorname{opt}$. No feasible set has a cost of at most $\rho \operatorname{opt}$, so not even an optimal solution has the ratio.
:::

::: answer chk:gopt-transform
1. It has $2 \cdot 8 = 16$ vertices and $2 \cdot 12 + 8 = 32$ edges.
2. The weights are $-1$, $-10$ and $-1$, so the empty matching with the weight 0 is the best. The proposition asks for $K = 1 + 12 = 13$. Then the two outer edges have the weight $12 + 12 = 24$, and they are the perfect matching.
3. The shortest way from S to T goes over P and Q and has the length $4 + 3 + 1 = 8$, or over R and Q with $4 + 2 + 1 = 7$. So the distance is 7. For Q and S the ways have the lengths $3 + 4 = 7$ and $2 + 4 = 6$, so the distance is 6.
:::

::: answer chk:gopt-knapsack
1. $K = 41/5 = 8.2$, and the rounded values are 4, 2, 3, 1 and 5. Their sum is 15, so the table has 16 columns.
2. Now $n = 6$, $v_{\max} = 1000$ and $K = \frac12 \cdot \frac{1000}{6} \approx 83.3$. All five values that fit are smaller than $K$ and round to 0. The table can return the empty set, with the value 0.
3. The values are the numbers of the columns, so they must be integers. The weights are only added and compared, and this works for all rational numbers.
:::

::: answer chk:gopt-computing
1. There are $2^{30} = 1073741824$ subsets.
2. Not necessarily. Several pairings can be optimal, as on the map. Compare the values of the two pairings, and check that both are feasible.
3. For the tours the factor is $20160 / 2520 = 8$. For Held and Karp it is $3592 / 1351 \approx 2.66$.
:::

## Exercises

::: solution exr:gopt-k8
The first vertex has 7 possible partners, the first free vertex after it has 5, the next one 3, and the last two form a pair. This gives $7 \cdot 5 \cdot 3 \cdot 1 = 105$. For $2k$ vertices the same count gives
$$
(2k - 1)(2k - 3) \cdots 3 \cdot 1 = \frac{(2k)!}{2^k\, k!} .
$$
:::

::: solution exr:gopt-independent
$E$ is the set of the vertices. A set $F$ is feasible if no edge has both ends in $F$. Each cost is 1, and the goal is a maximum. The graph is the list of the $n$ vertices and a list of $m$ pairs of them. The size of the instance is the size of the graph plus a constant number of bits for each cost. The family is never empty, since $\emptyset$ is an independent set.
:::

::: solution exr:gopt-half-matching
Take a path with three edges. The middle edge is a maximal matching, because each other edge shares an end with it. The two outer edges are a matching too.

Let $M$ be a maximal matching and $M'$ any matching. By @thm:gopt-vertex-cover-two the $2 \lvert M \rvert$ ends of $M$ are a vertex cover. Each edge of $M'$ has an end in it, and these ends are different. So $\lvert M' \rvert \le 2 \lvert M \rvert$.
:::

::: solution exr:gopt-path-closure
The metric closure has the edges $ab = 2$, $bc = 3$, $cd = 1$, $ac = 5$, $bd = 4$ and $ad = 6$. There are three tours. The tour $a, b, c, d$ costs $2 + 3 + 1 + 6 = 12$, and $a, b, d, c$ costs $2 + 4 + 1 + 5 = 12$. The tour $a, c, b, d$ costs $5 + 3 + 4 + 6 = 18$. So the shortest tours cost 12. Both give the closed walk $a, b, c, d, c, b, a$: go to the other end and come back.
:::

::: solution exr:gopt-add-constant
With the new costs $c(e) + a$ a set $F$ costs $c(F) + a \lvert F \rvert$. If all feasible sets have $k$ elements, each cost grows by the same number $ak$, and the order of the sets by cost stays the same.

The route changes in this example. Let $xy = yz = 1$ and $xz = 3$. The shortest path from $x$ to $z$ goes over $y$ and costs 2. Add 2 to each edge. Now this path costs 6, and the direct edge costs 5.

The pairs are safe, since each pairing has $n/2$ elements. The tour is safe, since each tour has $n$ elements. The other three questions are not safe. The example shows it for the route. For the network, add $-6$ to each road of the map. Then no cost is positive, and all twelve roads together cost $57 - 72 = -15$. The old solution costs $31 - 42 = -11$. For the split, add $-6$ too. The empty split has the value 0, and the old solution with its ten roads has the value $48 - 60 = -12$.
:::

::: solution exr:gopt-rational-costs
Let $D$ be the product of the denominators of all costs. The costs $D c(e)$ are integers. Every set $F$ has the new cost $D c(F)$ with $D > 0$, so the optimal solutions are the same. Run @alg:gopt-self-reduction on the costs $D c$. It raises integers by 1, so each call has integer costs, and it makes at most $\lvert E \rvert + 1$ calls. The result is an optimal solution for $D c$, and so for $c$.

Let $L$ be the size of the costs $c$. Then $D$ has at most $L$ bits, and $D c(e)$ has at most $2L$ bits. A raise adds at most one bit. So the costs in a call have together at most $\lvert E \rvert (2L + 1)$ bits.
:::

::: solution exr:gopt-cover-tight
Take the complete bipartite graph $K_{k,k}$ with the sides $X$ and $Y$. It is connected and has $2k$ vertices. Let $M$ be a maximal matching. If a vertex of $X$ is free, then a vertex of $Y$ is free as well, because $M$ covers equally many vertices on both sides. The edge between the two could be added to $M$, which is a contradiction. So $M$ covers all $2k$ vertices, and the algorithm returns all of them.

The side $X$ is a cover with $k$ vertices. A cover needs an end of each of the $k$ edges of $M$. So $\beta(K_{k,k}) = k$, and the ratio is exactly 2.
:::

::: solution exr:gopt-greedy-cover
Let $R_i$ be the set of the $\lfloor k/i \rfloor$ new vertices for the number $i$. They need $i \lfloor k/i \rfloor \le k$ different neighbors, so the graph exists. Each vertex of $R_i$ has $i$ edges, and each vertex of $L$ has at most one neighbor in each $R_i$.

The greedy algorithm can take $R_k$ first, then $R_{k-1}$, and so on to $R_2$. To see this, suppose that all sets $R_j$ with $j > i$ are deleted and that a part of $R_i$ is left. A vertex of $L$ has now at most one neighbor in each of $R_2, \dots, R_i$, so it has at most $i - 1$ edges. A vertex of $R_j$ has $j \le i$ edges. So a vertex of $R_i$ has the most edges, and the algorithm can take it. At the end it has taken all new vertices, and no edge is left.

Their number is
$$
\sum_{i=2}^{k} \Bigl\lfloor \frac{k}{i} \Bigr\rfloor \ge \sum_{i=2}^{k} \Bigl( \frac{k}{i} - 1 \Bigr) \ge k (H_k - 2) , \qquad H_k = 1 + \frac12 + \dots + \frac1k .
$$
The set $L$ is a cover with $k$ vertices. So the ratio on this graph is at least $H_k - 2$, and this grows without a bound. For $k = 60$ the algorithm can take 201 vertices, where 60 are enough.
:::

::: solution exr:gopt-integer-np
The certificate for "yes" is an integer vector $x$ that solves the system. Each coordinate has $\lvert x_j \rvert \le U$, so its size is at most the size of $U$. Hence $x$ has a polynomial size. The checker tests that the coordinates are integers between $-U$ and $U$, computes $Ax$ and compares it with $b$. All this takes polynomial time.

For "no" a certificate has to exclude all $(2U + 1)^n$ vectors. A vector $u$ as in @prop:gopt-lp-certificate does this only if the system has no rational solution at all. The system $2x \le 1$, $-2x \le -1$ has the rational solution $\frac12$ and no integer solution, so no such $u$ exists for it. The argument gives no other short certificate.
:::

::: solution exr:gopt-fractions
One step replaces an entry $\frac{a}{b}$ by
$$
\frac{a}{b} - \Bigl( \frac{p}{q} \Big/ \frac{s}{t} \Bigr) \cdot \frac{e}{f} = \frac{a\, q s f - b\, p t e}{b\, q s f} .
$$
Here $\frac{p}{q}$ stands below the pivot $\frac{s}{t}$, and $\frac{e}{f}$ stands in the pivot row. Numerator and denominator consist of products of four old numbers. If all old numbers have at most $\beta$ bits, a product of four has at most $4 \beta$ bits, and the difference has at most $4 \beta + 1$ bits. So the bound goes from $\beta$ to $4 \beta + 1$ with each pivot. After $k$ pivots it is $4^k \ell + (4^k - 1)/3$, and this is exponential in $k$.

In @fig:gopt-squaring the lengths are 5, 11, 32, 113, 437, 1741, 6955 and 27809. From the third pivot on the quotients are 3.5, 3.87, 3.98, 3.99 and 4.00. So the bound describes well what happens.

For the same matrix, @thm:gopt-gauss with @eq:gopt-det-size, $r = 8$ and $B = 9$ gives at most $8 \log_2 72 + 3 < 53$ bits for the numerator, and the same for the denominator. So 106 bits are enough for an entry in lowest terms. The run needs 37.
:::

::: solution exr:gopt-value-table
The sum of the values is 9. An empty place stands for $\infty$.

| $i$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 0 | | | | | | | | | |
| 1 | 0 | | | 4 | | | | | | |
| 2 | 0 | | 3 | 4 | | 7 | | | | |
| 3 | 0 | | 3 | 4 | 6 | 7 | 9 | 10 | | 13 |

The largest value with a weight of at most 9 in the last row is 6. Walk back: $L(3, 6) \ne L(2, 6)$, so thing 3 is in the set, and the value 2 is left. $L(2, 2) \ne L(1, 2)$, so thing 2 is in the set, and nothing is left. The things 2 and 3 have the value 6 and the weight 9.
:::

::: solution exr:gopt-greedy-knapsack
If all things fit, the set of all things is optimal. Otherwise let $g$ be the value of the things before $j$. Allow parts of things. Then the best value is reached by the things before $j$ and a part of the thing $j$ (@prop:grd-fractional-knapsack). So it is at most $g + v_j$. This is a relaxation of the problem, and hence $\operatorname{opt} \le g + v_j \le 2 \max(g, v_j)$. Both sets are feasible, because $w_j \le W$, and the algorithm returns one with the value $\max(g, v_j)$.

For the five things the quotients are 5.14, 5.75, 4.83, 4.67 and 5.125. So the order is 2, 1, 5, 3, 4. The things 2 and 1 fit and have the value 59 and the weight 11. The thing 5 does not fit any more, and it has the value 41. The algorithm returns the things 1 and 2 with the value 59, which is 76 percent of 78.
:::

::: solution exr:gopt-bareiss
For $i, j > k$ let $D^{(k)}_{ij}$ be the determinant of the rows $1, \dots, k, i$ and the columns $1, \dots, k, j$ of $A$. This is an integer, $D^{(0)}_{ij} = a_{ij}$, $D^{(k-1)}_{kk} = d_k$, and $D^{(n-1)}_{nn} = \det A$. So it is enough to prove that $a^{(k)}_{ij} = D^{(k)}_{ij}$ for all $k$.

Let $x^{(k)}_{ij}$ be the entries of the usual elimination without row exchanges. By @eq:gopt-entry, $x^{(k)}_{ij} = D^{(k)}_{ij} / d_k$. In particular the pivot number $k$ is $x^{(k-1)}_{kk} = d_k / d_{k-1} \ne 0$ for $k < n$, so no exchange is necessary. One step of the elimination is
$$
x^{(k)}_{ij} = x^{(k-1)}_{ij} - \frac{x^{(k-1)}_{ik}\, x^{(k-1)}_{kj}}{x^{(k-1)}_{kk}} .
$$
Multiply by $d_k = x^{(k-1)}_{kk}\, d_{k-1}$, and put in $x^{(k-1)} = D^{(k-1)} / d_{k-1}$. This gives
$$
D^{(k)}_{ij} = d_{k-1} \bigl( x^{(k-1)}_{kk} x^{(k-1)}_{ij} - x^{(k-1)}_{ik} x^{(k-1)}_{kj} \bigr) = \frac{D^{(k-1)}_{kk} D^{(k-1)}_{ij} - D^{(k-1)}_{ik} D^{(k-1)}_{kj}}{d_{k-1}} .
$$
So the numbers $D^{(k)}$ have the same start and the same rule as the numbers $a^{(k)}$, and by induction on $k$ they are equal.

For the matrix of @ex:gopt-elimination the three stages are
$$
\begin{pmatrix} 5 & 3 & -1 \\ 1 & 7 & 1 \\ 1 & -1 & 1 \end{pmatrix}, \qquad \begin{pmatrix} 16 & 3 \\ -4 & 3 \end{pmatrix}, \qquad \begin{pmatrix} 12 \end{pmatrix} .
$$
The second stage divides by 2, for example $(5 \cdot 7 - 1 \cdot 3)/2 = 16$. The last one is $(16 \cdot 3 - (-4) \cdot 3)/5 = 12$, the determinant of $A$.
:::

::: solution exr:gopt-some-towns
*The algorithm.* Compute all distances and shortest paths of $G$ with $O(n^3)$ steps (@thm:gra-floyd-warshall). Take the complete graph on $T$ with the distances as costs. For $k \ge 3$ find a shortest tour of it with $O(2^k k^2)$ steps (@thm:dyp-held-karp). For $k = 2$ take the way to the other vertex and back. Replace each edge by a shortest path in $G$.

*The proof.* The result is a closed walk through $T$ with the cost of the tour. Now let $W$ be any closed walk that visits all vertices of $T$, and let it start in one of them. Cut $W$ at the first visits of the vertices of $T$. Each piece is a walk between two vertices of $T$ and costs at least their distance. The pieces give a tour of $T$, so $W$ costs at least as much as this tour, and at least as much as a shortest one. For $k = 2$ the two pieces cost at least the distance each.

*The example.* For three towns there is only one tour. Its length is $AF + FH + HA = 11 + 14 + 5 = 30$. A closed walk is A, C, F, C, B, H, A with $6 + 5 + 5 + 5 + 4 + 5 = 30$ km.
:::

::: solution exr:gopt-small-values
Run the scheme with $\varepsilon = 1 / (q(L) + 1)$, where $q(L) \ge \operatorname{opt} \ge 0$. The set $F$ that it returns has the cost
$$
c(F) \ge \operatorname{opt} - \varepsilon \operatorname{opt} \ge \operatorname{opt} - \frac{q(L)}{q(L) + 1} > \operatorname{opt} - 1 .
$$
Both $c(F)$ and $\operatorname{opt}$ are integers and $c(F) \le \operatorname{opt}$, so $c(F) = \operatorname{opt}$. The time is a polynomial in $L$ and $1/\varepsilon = q(L) + 1$, so it is a polynomial in $L$.

For the largest independent set all costs are 1, and $\operatorname{opt}$ is at most the number of the vertices, which is at most $L$. The empty set is feasible. So a fully polynomial scheme would solve this problem in polynomial time. The problem is NP-hard (@prop:ckl-independent-set), so there is no such scheme unless P equals NP.
:::

::: solution exr:gopt-three-families
1. For $\mathcal{F}_1$ and $\mathcal{F}_2$, count the arcs out of each vertex or into it. For $\mathcal{F}_3$, search for a cycle in the graph without directions, where two arcs between the same two vertices are a cycle. If you delete arcs, no count grows and no cycle appears. So all subsets of a member are members.
2. For $\mathcal{F}_1$, go through the arcs and take an arc if its first vertex has none yet. The result has one arc for each vertex that has an arc going out, and no member has more. For $\mathcal{F}_3$ the greedy algorithm finds a largest forest, as in the algorithm of Kruskal with equal costs.
3. Without the directions, a member of $\mathcal{F}_3$ is a forest. In $\mathcal{F}_1 \cap \mathcal{F}_2$ a vertex has at most two arcs, one into it and one out of it. A tree in which each vertex has at most two edges is a path. At each inner vertex one arc comes in and the other one goes out, so the path is directed. A forest with $n$ vertices and $r$ trees has $n - r$ edges. So the set has $n - 1$ arcs exactly if it is one directed path through all vertices.
4. Let $D$ have $n \ge 2$ vertices, and delete all arcs from a vertex to itself. Choose a vertex $s$. Replace it by two vertices: $s'$ gets all arcs out of $s$, and $s''$ gets all arcs into $s$. The new graph $D'$ has $n + 1$ vertices. A Hamiltonian cycle of $D$ becomes a directed path from $s'$ to $s''$ through all vertices of $D'$. Conversely, let $P$ be a directed path through all vertices of $D'$. No arc enters $s'$, so $P$ starts there, and no arc leaves $s''$, so $P$ ends there. Put $s'$ and $s''$ together again, and $P$ becomes a Hamiltonian cycle of $D$. By item 3 such a path is a common member with $(n + 1) - 1$ arcs.
5. A polynomial algorithm for a largest common member would answer the question of item 4, and so it would decide if $D$ has a Hamiltonian cycle. This problem is NP-hard. Each of the three families is a matroid (@def:grd-matroid). Chapter 8 shows that two matroids are different: a largest common member of two of them has a polynomial algorithm.
:::

::: solution exr:gopt-own-map
Each map has its own answers. Here is one to compare with: the map of @fig:gopt-opening without the road DG. The program finds these values.

| Question | Value | One optimal solution |
| --- | --- | --- |
| route from A to G | 17 | A, C, F, G |
| network | 33 | BE, BH, DE, AB, BC, CF, FG |
| pairs | 20 | AB, CD, EH, FG |
| tour | 50 | A, B, C, F, G, D, E, H |
| split | 44 | C, E, G, H on one side |

The town G has only one road now, so the tour uses the distance 16 from G to D, and it grows by 12. For the route and the network your answers by hand are probably exact, because you can prove a lower bound as in @sec:gopt-opening. For the tour and the split you have no such proof, and errors stay hidden.
:::

::: solution exr:gopt-lean-cover
```lean
import Mathlib

variable {V : Type*} {G : SimpleGraph V} {M : G.Subgraph}

/-- The vertices of a matching are at most twice as many as the vertices of a cover. -/
theorem card_verts_le [DecidableEq V] (hM : M.IsMatching) {C : Finset V}
    (hC : G.IsVertexCover C) : M.verts.ncard ≤ 2 * C.card := by
  have h1 : ∀ v ∈ M.verts, ∃ w, M.Adj v w ∧ ∀ y, M.Adj v y → y = w := fun v hv => hM hv
  choose! p hp using h1 -- `p v` is the partner of `v`
  have hsub : M.verts ⊆ ↑(C ∪ C.image p) := by
    intro v hv
    have hvw : M.Adj v (p v) := (hp v hv).1
    rcases hC (M.adj_sub hvw) with h | h
    · simpa using Or.inl h
    · have hv' : v = p (p v) := (hp _ (M.edge_vert hvw.symm)).2 v hvw.symm
      simpa using Or.inr ⟨p v, h, hv'.symm⟩
  calc M.verts.ncard ≤ (C ∪ C.image p).card := by
        rw [← Set.ncard_coe_finset]
        exact Set.ncard_le_ncard hsub (Finset.finite_toSet _)
    _ ≤ C.card + (C.image p).card := Finset.card_union_le _ _
    _ ≤ 2 * C.card := by have := Finset.card_image_le (s := C) (f := p); omega

/-- If no larger matching contains `M`, then the vertices of `M` are a cover. -/
theorem isVertexCover_verts (hM : M.IsMatching)
    (hmax : ∀ N : G.Subgraph, N.IsMatching → M ≤ N → N = M) : G.IsVertexCover M.verts := by
  intro u v huv
  by_contra! h
  have hN : (M ⊔ G.subgraphOfAdj huv).IsMatching := by
    refine hM.sup (.subgraphOfAdj huv) ?_
    rw [hM.support_eq_verts, (SimpleGraph.Subgraph.IsMatching.subgraphOfAdj huv).support_eq_verts]
    simp [Set.disjoint_right, h.1, h.2]
  have hu : u ∈ (M ⊔ G.subgraphOfAdj huv).verts := by simp
  rw [hmax _ hN le_sup_left] at hu
  exact h.1 hu
```
The first theorem sends each vertex of $M$ to itself, if it is in $C$, and otherwise to its partner, which is then in $C$. So the vertices of $M$ lie in $C$ together with the partners of $C$, and these are at most $2 \lvert C \rvert$ vertices. In the second theorem, an edge without an end in $M$ gives the larger matching `M ⊔ G.subgraphOfAdj huv`. Together they say: the vertices of a maximal matching are a cover, and no cover has fewer than half as many vertices.
:::
