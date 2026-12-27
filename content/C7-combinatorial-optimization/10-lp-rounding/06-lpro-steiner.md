---
title: Trees that grow together
---

Two firms order cables on our map. The first one has offices in A and G, the second one in C and F. The cables lie along the roads, and one road costs its length. Different firms may share a road. Which roads do we open? The shortest way from A to G has the length 15, and the road CF has the length 5. Together this is 20. But there is a better plan: the roads AC, CF and FG cost $6 + 5 + 6 = 17$, and both firms are connected.

::: definition def:lpro-steiner-forest (Steiner forest) {lean="none: Mathlib has no network design problems"}
Let $G = (V, E)$ be a graph with costs $c_e \ge 0$, and let $(s_1, t_1), \dots, (s_r, t_r)$ be pairs of vertices. The *Steiner forest problem* asks for a set $F \subseteq E$ with the smallest cost such that for each $i$ the vertices $s_i$ and $t_i$ are in the same component of $(V, F)$. A set $F$ with this property and without cycles is a **Steiner forest** for the pairs. We call the vertices in pairs with $s_i \ne t_i$ the *ends*, and $k$ is the number of different ends.

For a set $R \subseteq V$ of vertices, a **Steiner tree** is a tree in $G$ that contains all vertices of $R$. To find a cheapest one is the special case with the pairs $(r, v)$, where $r$ is one fixed vertex of $R$ and $v$ goes through the others.
:::

No cost is negative. So if we remove an edge of a cycle, the solution does not get worse, and some cheapest solution is a forest. The vertices outside $R$ can help: in a star, all leaves are connected through the center (@exr:lpro-steiner-cheaper). For $R = V$ the Steiner tree is a spanning tree and easy to find. For two vertices it is a shortest path. In general the problem is NP-hard, already for trees.

## Many moats

A set $U \subseteq V$ *separates* a pair if it contains exactly one of $s_i$ and $t_i$. Then each solution has an edge in $\delta(U)$. The program and its dual are
$$ \min \sum_e c_e x_e \quad \text{subject to} \quad x(\delta(U)) \ge 1 \ \text{ for all } U \text{ that separate a pair}, \qquad x \ge 0 ; $$ {#eq:lpro-forest-program}
$$ \max \sum_U y_U \quad \text{subject to} \quad \sum_{U \, : \, e \in \delta(U)} y_U \le c_e \ \text{ for each edge } e, \qquad y \ge 0 , $$ {#eq:lpro-forest-dual}
where $U$ goes through the sets that separate a pair. There can be exponentially many, but we shall use only a few.

For a shortest path one moat was enough. Now we let a moat grow around each component that still needs a connection, all at the same speed.

::: algorithm alg:lpro-steiner-forest (Steiner forest with growing moats)
**Input.** A graph with costs $c \ge 0$, and pairs of vertices, each of them connected in the graph.

**Output.** A Steiner forest $F'$, and a feasible solution $y$ of @eq:lpro-forest-dual.

1. Start with $F = \emptyset$ and $y = 0$.
2. Call a component $U$ of $(V, F)$ *active* if it separates a pair. If no component is active, go to step 4.
3. Raise $y_U$ for all active components $U$ at the same speed, until some edge $e$ between two different components is paid: $\sum_{U : e \in \delta(U)} y_U = c_e$. Put this one edge into $F$, also if several edges are paid at the same time. Go to step 2.
4. For each pair take the path in $F$ between its two vertices. Let $F'$ be the set of all edges on these paths. Return $F'$ and $y$.
:::

An edge between two active components is paid from both sides, so it gets money at the speed 2. An edge between an active and a passive component has the speed 1. The next event comes after the smallest of the quotients: what is still open for $e$, divided by the speed of $e$. This is the main loop. The variable `comp` has the component of each vertex, and `on` is 1 for active components.

```go file=examples/C7/approx/moats.go region=grow
for {
    on, count := make([]int, g.N), 0
    for c, set := range members {
        if len(set) > 0 && active(set) {
            on[c], count = 1, count+1
        }
    }
    if count == 0 {
        return r, nil
    }
    next, wait := -1, new(big.Rat) // the first edge that will be paid, and the time until then
    for i, e := range g.Edges {
        u, v := comp[e.U], comp[e.V]
        if speed := on[u] + on[v]; u != v && speed > 0 {
            if t := new(big.Rat).Quo(open[i], rat(speed)); next < 0 || t.Cmp(wait) < 0 {
                next, wait = i, t
            }
        }
    }
    if next < 0 {
        return r, ErrApart
    }
    for i, e := range g.Edges {
        if u, v := comp[e.U], comp[e.V]; u != v {
            open[i].Sub(open[i], new(big.Rat).Mul(wait, rat(on[u]+on[v])))
        }
    }
    for c := range members {
        if on[c] == 1 {
            r.Moats[moat[c]].Time.Add(r.Moats[moat[c]].Time, wait)
            r.Dual.Add(r.Dual, wait)
        }
    }
    now = new(big.Rat).Add(now, wait)
    r.Events, r.Bought = append(r.Events, Event{now, next}), append(r.Bought, next)
    u, v := comp[g.Edges[next].U], comp[g.Edges[next].V] // the two components become one
    members[u], members[v] = append(members[u], members[v]...), nil
    sort.Ints(members[u])
    for _, w := range members[u] {
        comp[w] = u
    }
    moat[u] = len(r.Moats)
    r.Moats = append(r.Moats, Moat{append([]int(nil), members[u]...), new(big.Rat)})
}
```

::: example ex:lpro-map-forest (Two firms on the map)
At the start A, C, F and G are active. Follow @fig:lpro-moats. The road CF has the length 5 and gets money from both sides, so it is paid at the time $\frac52$. No other road is paid earlier. Now the component $\{C, F\}$ contains both offices of the second firm and separates nothing. It stops. Only A and G grow. The road AC has got $\frac52$ from C, and it needs $\frac72$ from A. The road FG has got $\frac52$ from F, and it needs $\frac72$ from G. Both are paid at the time $\frac72$. The program takes AC. The road FG is still between two components, and it follows after the waiting time 0. Now no component is active.

The dual solution is $y_{\{A\}} = y_{\{G\}} = \frac72$ and $y_{\{C\}} = y_{\{F\}} = \frac52$, with the sum 12. The three roads are all needed, so the last step removes nothing, and the cost is 17. So this run proves that the optimum is at least 12, and the theorem below gives $17 \le 1.5 \cdot 12 = 18$. A search over all sets of roads shows that 17 is the optimum.
:::

::: figure fig:lpro-moats {fig=c7-lpro-moats width=0.98}
The moats for the pairs A, G and C, F at three times. The thick part of a road in color is paid already. Filled towns are in active components. (a) At the time $\frac32$ four moats grow. (b) At the time $\frac52$ the road CF is paid, and C and F stop. (c) At the time $\frac72$ the roads AC and FG are paid. All bought roads are paid from end to end.
:::

In this run the last step had no work. That is an accident. Take only the pair A, G. Two moats grow, and they buy other roads on the way: DG at the time 4, AB and AH at 5, AC and FG at 6, and CD at $\frac{15}{2}$. This costs 31. The path in $F$ from A to G has the roads AC, CD and DG. The last step keeps these three roads and throws away roads for 16. The dual solution has the value 15, so the path is a shortest one.

## Two edges for each moat

Where does the ratio come from? By the count of the last section we need to know how often $F'$ crosses the moats. One moat can be crossed many times: think of a star whose center is an end. But at each moment there are several moats, and the *mean* number of crossings is less than 2. The reason is that a tree has fewer than two edge ends for each vertex, on average.

::: lemma lem:lpro-degrees (Edges at active components) {lean="none: a step in the proof of the theorem"}
Take any moment of @alg:lpro-steiner-forest in which the set $\mathcal{A}$ of the active components is not empty. Then
$$ \sum_{U \in \mathcal{A}} \lvert \delta(U) \cap F' \rvert \le 2 \lvert \mathcal{A} \rvert - 2 . $$
:::

::: proof
Let $F_0$ be the set $F$ at this moment. Shrink each component of $(V, F_0)$ to one vertex, and keep the edges of $F'$ between different components. Call this graph $H$. The number $\lvert \delta(U) \cap F' \rvert$ is the degree of $U$ in $H$. A cycle in $H$ would give a cycle in the final set $F$, since each component is connected by edges of $F_0 \subseteq F$. But $F$ is a forest, so $H$ is a forest.

*No passive leaf.* Let $U$ have the degree 1 in $H$, and let $e$ be its edge of $F'$. By step 4 the edge $e$ is on the path in $F$ between $s_i$ and $t_i$ for some $i$. All edges of this path are in $F'$. So the path crosses the border of $U$ only once, in $e$. Hence $U$ contains exactly one of $s_i$ and $t_i$, and $U$ is active. So a component that is not active has the degree 0 or at least 2.

*The count.* Delete the passive components with the degree 0 from $H$. Let $N \ge 1$ be the number of the vertices that are left. A forest with $N$ vertices has at most $N - 1$ edges (@prop:tree-forest-edges), so the sum of all degrees is at most $2N - 2$. The $N - \lvert \mathcal{A} \rvert$ passive components have at least the degree 2 each. This leaves at most $2N - 2 - 2(N - \lvert \mathcal{A} \rvert) = 2 \lvert \mathcal{A} \rvert - 2$ for the active ones.
:::

@fig:lpro-degrees shows such a graph $H$. If a passive component could be a leaf, the count would break. This is the place where the last step of the algorithm is needed (@exr:lpro-deletion).

::: figure fig:lpro-degrees {fig=c7-lpro-degrees width=0.8}
A graph $H$ from the proof. The filled circles are the active components, and the empty squares are the passive ones. The numbers are the degrees. The five active components have the sum of degrees $8 = 2 \cdot 5 - 2$, and each passive one has the degree 2.
:::

::: theorem thm:lpro-steiner-forest (Agrawal, Klein and Ravi; Goemans and Williamson) {lean="none: the statement is about an algorithm; checked by the Go tests"}
Let $c \ge 0$, let each pair be connected in $G$, and let $k \ge 2$ be the number of different ends. Then @alg:lpro-steiner-forest stops after at most $n - 1$ rounds with a Steiner forest $F'$ and a feasible solution $y$ of @eq:lpro-forest-dual, and
$$ c(F') \le \Bigl( 2 - \frac2k \Bigr) \sum_U y_U \le \Bigl( 2 - \frac2k \Bigr) L \le \Bigl( 2 - \frac2k \Bigr) \operatorname{opt} , $$
where $L$ is the value of @eq:lpro-forest-program. For $n$ vertices and $m$ edges, $O(n(n + m))$ operations on numbers are enough.
:::

::: proof
*It stops.* Let $U$ be active, and let it separate the pair $(s_i, t_i)$. These two vertices are connected in $G$, so $\delta(U)$ has an edge. Its amount grows, so after a finite time some edge between two components is paid. Each round joins two components by one edge. So $F$ is always a forest, and there are at most $n - 1$ rounds. In one round we go through all vertices and edges once.

*The solutions.* The amount of an edge grows only while its ends are in different components. When it is paid, the time stops until the edge is in $F$ or its ends are joined in another way. After that no moat crosses it. So $y$ is feasible. At the end no component separates a pair. So for each pair $F$ has a path between its vertices, and it is unique because $F$ is a forest. The set $F'$ contains all these paths.

*The cost.* Each edge of $F'$ is paid, hence
$$ c(F') = \sum_{e \in F'} \ \sum_{U \, : \, e \in \delta(U)} y_U = \sum_U \lvert \delta(U) \cap F' \rvert \, y_U . $$
Both this sum and $\sum_U y_U$ grow with the time. During a short time $\tau$ without an event, the first one grows by $\tau \sum_{U \in \mathcal{A}} \lvert \delta(U) \cap F' \rvert$, and the second one by $\tau \lvert \mathcal{A} \rvert$. By @lem:lpro-degrees the first growth is at most $\frac{2 \lvert \mathcal{A} \rvert - 2}{\lvert \mathcal{A} \rvert} = 2 - \frac{2}{\lvert \mathcal{A} \rvert}$ times the second one. Each active component contains an end, and the components are disjoint, so $\lvert \mathcal{A} \rvert \le k$. The sum over the whole time gives the first inequality. The others are weak duality and @eq:lpro-pattern.
:::

For one pair we have $k = 2$ and the ratio 1. So the method finds a shortest path by two moats that meet. For $R = V$ all components are active until the end. Every edge is paid from two sides, so the edges are paid in the order of their costs, and the method finds a cheapest spanning tree. The dual solution is the one of Section 3.6, and it can be smaller than the cost by the factor $2 - \frac2n$. For general pairs both the cost and the dual value can be bad: in @exr:lpro-tight-forest the forest itself costs almost $2 - \frac2k$ times the optimum.

The times can be fractions. With integer costs each round divides by at most 2, so the denominators are powers of 2 with at most $n - 1$ binary digits. With good data structures the method runs in $O(n^2 \log n)$ steps [@goemanswilliamson1995a].

A simpler method for Steiner trees also has the ratio $2 - \frac2k$. Take a cheapest spanning tree of the ends in the metric closure, and replace its edges by shortest paths (@exr:lpro-double-tree). It gives no solution for many pairs, because we do not know which ends belong in one tree. The moats find this out.

::: check chk:lpro-steiner
1. Take the pairs A, B and G, D on the map. Run the method by hand. Which roads are bought, and what is the dual value?
2. In @ex:lpro-map-forest, which sets $U$ have $y_U > 0$, and how many roads of $F'$ cross each of them?
3. Why can a component that is not active become part of an active one later? Can it become active again without a new edge?
4. All costs are 0. What does the algorithm return?
:::
