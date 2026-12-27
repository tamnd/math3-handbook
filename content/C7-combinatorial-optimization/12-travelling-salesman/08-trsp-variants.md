---
title: Other tours
---

## A path instead of a round trip

The driver does not want to come home. She starts in A and has a date in G in the evening. Which way through all eight towns is short? The two ends are given, and we look for a path.

The tree is the same as before. But now other degrees are right. The start and the end of a walk need an odd degree, and all other towns need an even one. In the tree of the map the towns A, F, G, H are odd. For A and G this is what we want. Only F and H are *wrong*. So we add the edge FH with 14 km, and there is an Euler walk from A to G:
$$ A, B, H, F, C, B, E, D, G \qquad \text{with } 31 + 14 = 45 \text{ km}. $$
The shortcut leaves out the second visit of B. The path A, B, H, F, C, E, D, G has 45 km again, because the way from C to E goes through B anyway. The best path has 33 km. For the end H instead of G, the wrong towns are F and G. The walk costs $31 + 6 = 37$, and the best path costs 33 again.

This is the algorithm of Hoogeveen [@hoogeveen1991]. Its ratio is worse than $\frac32$. The reason is the matching. The vertices of $W$ cut a round trip into two matchings, but they cut a path into one matching and a rest that does not touch all of $W$.

::: theorem thm:trsp-path (Hoogeveen 1991) {lean="none: Mathlib has no minimum spanning trees or matchings with costs; checked by the Go tests"}
Let $c$ be the costs of a metric instance on $V$, and let $s \neq t$ be two vertices. Find a cheapest spanning tree $T$. Let $W$ be the set of the vertices whose degree in $T$ has the wrong parity: an even degree for $s$ and $t$, an odd degree for the other vertices. Add a cheapest perfect matching $M$ on $W$, follow an Euler walk from $s$ to $t$, and take shortcuts. The result is a path from $s$ to $t$ through all vertices. Its cost is at most $\frac53$ times the smallest cost of such a path.
:::

::: proof
*The answer is a path.* Let $S$ be the set of the vertices with an odd degree in $T$. The set $W$ is the symmetric difference of $S$ and $\{s, t\}$, so $\lvert W \rvert$ is even and $M$ exists. If $W$ is empty, then $M$ is empty. In $T$ together with $M$ exactly $s$ and $t$ have an odd degree, and the graph is connected. By part 2 of @thm:euler-trail there is an Euler walk from $s$ to $t$. Remove entries from its list as in the proof of @lem:trsp-shortcut, but keep the first visit of $s$ and the last visit of $t$ in place, and keep one visit of each other vertex. No step makes the walk more expensive.

*Two walks from s to t.* Let $P$ be a best path from $s$ to $t$ through all vertices, with the cost $\operatorname{opt}$. It is a spanning tree, so $c(T) \le \operatorname{opt}$. We show that the edges of $T$ and $P$ together contain three $W$-joins without common edges. An edge that is in $T$ and in $P$ is there twice.

Let $Q$ be the path from $s$ to $t$ in $T$. The odd vertices of $T$ are $S$ and those of $Q$ are $s$ and $t$. So the edges of $T$ outside $Q$ have odd degrees exactly at the vertices of $W$ (@eq:wmat-join-sum). This is the first $W$-join, $T \setminus Q$.

Let $w_1, w_2, \dots, w_{2q}$ be the vertices of $W$ in their order on $P$. Let $J$ be the set of the edges of $P$ between $w_1$ and $w_2$, between $w_3$ and $w_4$, and so on. This is the second $W$-join. The remaining edges $P \setminus J$ have odd degrees at the symmetric difference of $\{s, t\}$ and $W$. Add the edges of $Q$, which change the parity at $s$ and $t$. So $Q$ and $P \setminus J$ together have odd degrees exactly at $W$. This is the third $W$-join.

*The matching.* A $W$-join contains $\lvert W \rvert / 2$ paths without common edges that join the vertices of $W$ in pairs (@lem:wmat-join-paths). By the triangle inequality the pairs of their ends form a perfect matching on $W$ that costs at most as much as the join. So each of the three joins costs at least $c(M)$, and
$$ 3 c(M) \le c(T) + c(P) \le 2 \operatorname{opt} . $$
The walk costs $c(T) + c(M) \le \operatorname{opt} + \frac23 \operatorname{opt}$.
:::

If only one end is given, or none, then the ratio is $\frac32$ again (@exr:trsp-one-end). For two ends an algorithm with the ratio $\frac32$ came only in 2019, from Zenklusen [@zenklusen2019]. Traub, Vygen and Zenklusen proved in 2020 that the path is not harder than the tour at all. From an algorithm for tours with the ratio $\rho$ they get one for paths with the ratio $\rho + \varepsilon$, for every fixed $\varepsilon > 0$ [@traubvygenzenklusen2020]. We state these two results without proof.

## One-way roads

Now the costs depend on the direction, because some roads are steep or have only one lane. In the **asymmetric travelling salesman problem** each ordered pair $(u, v)$ of different vertices has a cost $c(u, v) \ge 0$, with
$$ c(u, w) \le c(u, v) + c(v, w) . $$ {#eq:trsp-directed-triangle}
A tour is a directed cycle through all vertices, or for $n = 2$ the way to the other vertex and back. Here are five towns. The row is the start, and the column is the end of the way.

| | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| 1 | 0 | 2 | 7 | 9 | 7 |
| 2 | 2 | 0 | 5 | 7 | 9 |
| 3 | 6 | 8 | 0 | 2 | 4 |
| 4 | 4 | 6 | 4 | 0 | 2 |
| 5 | 8 | 10 | 2 | 4 | 0 |

A tree does not help now, because we cannot walk back for the same cost. What else is easy to find? Every town needs one town that comes next. So choose for each row one column, with different columns for different rows, and never the entry on the diagonal. This is an assignment problem, and the Hungarian method solves it (@alg:wmat-hungarian). The answer is a set of directed cycles that contain each town once, a *cycle cover*. In a cover, a cycle can have only two towns.

::: example ex:trsp-five-directed (Two rounds)
The cheapest cover of the five towns has the cycles 1, 2, 1 and 3, 4, 5, 3. It costs $4 + 6 = 10$. Keep one town of each cycle, 1 and 3, and forget the others for now. The cheapest cover of these two towns is the cycle 1, 3, 1 with $7 + 6 = 13$. Put all arcs together. The town 1 is on both cycles 1, 2, 1 and 1, 3, 1, and the town 3 connects the rest. The Euler circuit is 1, 2, 1, 3, 4, 5, 3, 1 with the cost 23. The shortcuts give the tour 1, 2, 3, 4, 5, 1 with $2 + 5 + 2 + 2 + 8 = 19$. This is a best tour.
:::

The general method is from Frieze, Galbiati and Maffioli [@friezegalbiatimaffioli1982]. It repeats this until one town is left.

::: theorem thm:trsp-asymmetric (Frieze, Galbiati and Maffioli 1982) {lean="none: Mathlib has no assignment problem with costs; checked by the Go tests"}
Let $n \ge 2$, and let $c$ satisfy @eq:trsp-directed-triangle. Start with $V_1 = V$. While $\lvert V_i \rvert \ge 2$, find a cheapest cycle cover of $V_i$, and let $V_{i+1}$ contain one vertex of each of its cycles. Take an Euler circuit of all arcs of all covers, and shortcuts. This gives a tour of cost at most $\lfloor \log_2 n \rfloor \cdot \operatorname{opt}$ in $O(n^3)$ steps.
:::

::: proof
*The number of rounds.* Each cycle of a cover has at least two vertices, so $\lvert V_{i+1} \rvert \le \frac12 \lvert V_i \rvert$. Let the last round be round $r$. Then $2 \le \lvert V_r \rvert \le n / 2^{r-1}$, so $2^r \le n$ and $r \le \lfloor \log_2 n \rfloor$.

*The cost of a round.* Take a best tour and leave out all vertices that are not in $V_i$. As in @lem:trsp-shortcut, each step of this kind replaces two steps $u, w, v$ by one step $u, v$ and is not more expensive, by @eq:trsp-directed-triangle. The result is a directed cycle through $V_i$, or two arcs if $\lvert V_i \rvert = 2$. So it is a cycle cover of $V_i$ with a cost of at most $\operatorname{opt}$, and the cheapest cover costs at most this.

*The Euler circuit.* In each cover, each vertex of $V_i$ has one arc that enters and one that leaves. So in the union of all covers these two numbers are equal at every vertex. The union is connected: a vertex that is dropped in round $i$ lies on a cycle with a vertex of $V_{i+1}$, and after the last round only one vertex is left. By @thm:dig-euler-directed there is an Euler circuit. It costs at most $r \cdot \operatorname{opt}$, and shortcuts do not make it more expensive.

*The time.* The Hungarian method needs $O(m^3)$ steps for $m$ vertices (@thm:wmat-egervary). The sizes are at most $n, \frac n2, \frac n4, \dots$, and the sum of the cubes is at most $\frac87 n^3$.
:::

A cover without the entries on the diagonal is only one more line in the program.

```go file=examples/C7/tour/directed.go region=cover
c := make([][]int, len(towns))
for i, u := range towns {
    for _, v := range towns {
        c[i] = append(c[i], d[u][v])
    }
    c[i][i] = matching.None // no town is its own successor
}
next, _, _, _, _ := matching.Hungarian(c)
```

If all costs of an instance are symmetric, the method still works, but it can be much worse than Section 12.3. On the map the cheapest cover costs 36. It has the cycles A, B, E, H and C, F and D, G. In @exr:trsp-assignment you study such covers.

## What is known

The ratio $\log_2 n$ grows, slowly but without a limit. For almost forty years nobody knew if a constant ratio is possible for costs with a direction. Svensson, Tarnawski and Végh proved that it is [@svenssontarnawskivegh2020]. We state this and the other results of the table without proof. The first column names the problem, always with the triangle inequality.

| Problem | Ratio | Source |
| --- | --- | --- |
| path with two given ends | $\frac32$ | [@zenklusen2019] |
| costs with a direction | a constant, 506 | [@svenssontarnawskivegh2020] |
| costs with a direction | $22 + \varepsilon$ | [@traubvygen2022] |
| costs with a direction | $17 + \varepsilon$ | [@traubvygen2024] |
| points in the plane with straight distances | $1 + \varepsilon$ | [@arora1998] |

The last row is a theorem of Arora. For each fixed $\varepsilon > 0$ there is a polynomial algorithm for points in the plane, but its time grows quickly when $\varepsilon$ becomes small. Two preprints of 2026 claim smaller constants for costs with a direction: a ratio below 15 [@vygen2026] and one of about 12.26 [@hajiaghayiyun2026]. We looked at them again on December 27, 2026. They had no referee, and nothing in this chapter uses them.

::: check chk:trsp-variants
1. A driver starts in A and ends in F. Which towns of the map are wrong for the tree with 31 km?
2. In the theorem of Hoogeveen, let $T$ be a path from $s$ to $t$. What is $W$, and what does the algorithm return?
3. How many rounds are possible at most for 100 towns with a direction?
4. Compute the cost of the tour 5, 4, 3, 2, 1, 5 for the five towns.
:::
