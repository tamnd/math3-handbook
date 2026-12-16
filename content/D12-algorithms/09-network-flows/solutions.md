---
title: Solutions
---

## Check yourself

::: answer chk:flw-networks
1. At $c$ the inflow is $4 + 3 = 7$ and the outflow is 7. At $e$ the inflow is 7 and the outflow is $0 + 7$. At $f$ the inflow is $6 + 0$ and the outflow is 6.
2. Conservation fails at $a$, which now receives $5 + 1 = 6$ and sends 7. The capacities still hold.
3. $m = n(n - 1)$.
:::

::: answer chk:flw-cuts
1. All three have capacity 17: $9 + 8$, then $4 + 6 + 7$, then $8 + 9$.
2. The forward arcs are $sa$, $ba$, $dc$, $df$, with the flows $6, 1, 3, 6$. The backward arc is $ad$, with flow 3. The net flow is $16 - 3 = 13$.
3. No. By @prop:flw-weak-duality, a maximum flow and a minimum cut have $|f| = c(S, T)$, and then each backward arc is empty.
:::

::: answer chk:flw-residual
1. The arcs with room are $sa, sb, ba, ad, bd, ce, ef, et, ft$, and each arc with flow gives a reverse arc. From $s$ the search reaches $a$, $b$ and $d$. From $d$ only the reverse arcs to $a$ and $b$ leave, so there is no path to $t$.
2. After the two paths the value is 2, with one unit on each of $sa$, $at$, $sb$, $bt$. The path $s, a, b, t$ still has the residual capacity 1, and it brings the value to 3, the maximum.
3. It is the sum of $c(u, v) - f(u, v) \ge 0$ and $f(v, u) \ge 0$.
:::

::: answer chk:flw-mfmc
1. By condition 2, no path of $N_f$ leads from $s$ to $t$, so the search does not reach $t$.
2. By @thm:flw-integrality some maximum flow is integral, so the maximum value is an integer. All maximum flows have this value.
3. The cuts $\{s\}$ and $\{s, a, b\}$, both of capacity 3. The cuts $\{s, a\}$ and $\{s, b\}$ have capacity 4.
:::

::: answer chk:flw-edmonds-karp
1. The search gives the distance 1 to $a$ and $b$, 2 to $c$ and $d$, 3 to $e$ and $f$, and 4 to $t$. So the first path has 4 arcs. The paths with 4 arcs are $s, a, c, e, t$ and $s, a, d, f, t$ and $s, b, d, f, t$.
2. One phase, with the levels $0, 1, 1, 2$ for $s, a, b, t$. The arc $ab$ joins two vertices of level 1, so it is not in the level graph. The phase sends $C = 5$ along $s, a, t$ and 5 along $s, b, t$: two paths.
3. Let $d$ be the distances at the start of such a run, with $d(t) = k$, and let $A$ be the set of residual arcs $(u, v)$ at the start with $d(v) = d(u) + 1$. During the run, each residual arc is an arc of the start, with $d(v) \le d(u) + 1$, or the reverse of an arc of $A$ on an earlier path, with $d(v) = d(u) - 1$. A path from $s$ to $t$ with $k$ arcs raises $d$ by 1 on each arc, so all its arcs lie in $A$. Each augmentation fills an arc of $A$. This arc does not come back during the run, since that needs a path through its reverse. So the run has at most $|A| \le 2m$ augmentations.
:::

::: answer chk:flw-matching
1. $u_1 v_2$, $u_3 v_3$, $u_4 v_1$, $u_5 v_4$. The cover meets $u_1 v_1$ and $u_1 v_2$ at $u_1$, the three edges at $u_3$, the two at $u_5$, and $u_2 v_1$ and $u_4 v_1$ at $v_1$.
2. With capacity 1 a minimum cut may contain an arc $(u, w)$ with $u \in S$ and $w \in T$. Then no vertex of $C$ covers the edge $uw$. With the large capacity, such a cut is not minimum.
3. Yes: $u_1 v_2$, $u_2 v_1$, $u_3 v_3$, $u_4 v_5$, $u_5 v_4$.
:::

::: answer chk:flw-applications
1. Two paths, $s, a, t$ and $s, b, t$. The arcs $sa$ and $sb$ cut all paths.
2. All arcs at $s^*$ leave $s^*$, and their capacities sum to $D$. A flow of value $D$ sends $D$ out of $s^*$, so it fills each of them.
3. The profit is 21 and the tools cost 17, so the net profit is 4, less than 5.
:::

## Exercises

::: solution exr:flw-check-flow
The first function is a flow of value $5 + 8 = 13$. Each value is at most its capacity, and the vertices $a, b, c, d, e, f$ have the inflows $7, 8, 7, 9, 7, 7$, equal to their outflows. The second function obeys the capacities. Conservation fails at $a$, with inflow 7 and outflow $4 + 2 = 6$, and at $b$, with inflow 7 and outflow $1 + 7 = 8$. At $d$ it holds, with $2 + 7 = 3 + 6$.
:::

::: solution exr:flw-cut-capacities
The cuts are given by $S$. The flow is 2 on $sa$, $ab$ and $bt$.

| $S$ | capacity | forward flow | backward flow | net |
|---|---|---|---|---|
| $\{s\}$ | $2 + 1 = 3$ | 2 | 0 | 2 |
| $\{s, a\}$ | $1 + 2 + 1 = 4$ | 2 | 0 | 2 |
| $\{s, b\}$ | $2 + 2 = 4$ | 4 | 2 | 2 |
| $\{s, a, b\}$ | $1 + 2 = 3$ | 2 | 0 | 2 |

The net flow is 2 for each cut. The minimum cuts are $\{s\}$ and $\{s, a, b\}$.
:::

::: solution exr:flw-ford-fulkerson-hand
The paths are $s, a, c, e, t$ with $\delta = 4$, then $s, a, d, f, t$ with $\delta = 5$, then $s, b, d, f, t$ with $\delta = 1$, and $s, b, d, c, e, t$ with $\delta = 3$. The value is 13. The final flow is 9 on $sa$, 4 on $sb$, 0 on $ba$, 4 on $ac$, 5 on $ad$ and 4 on $bd$. It is 3 on $dc$, 7 on $ce$, 6 on $df$, 0 on $ef$, 7 on $et$ and 6 on $ft$. It differs from the flow of @fig:flw-opening. The last search reaches $s, a, b, d$, and the cut is the shaded cut of the figure, of capacity 13.
:::

::: solution exr:flw-min-cut-from-flow
1. By @prop:flw-weak-duality, $f$ fills each forward arc of $(S, T)$ and leaves each backward arc empty. So $c_f(u, v) = 0$ for $u \in S$ and $v \in T$, and the search from $s$ never leaves $S$. The cut $(S_f, V \setminus S_f)$ is a minimum cut by the proof of @thm:flw-max-flow-min-cut. If $g$ is another maximum flow, then $S_g \subseteq S_f$ and $S_f \subseteq S_g$, by this argument for both cuts.
2. Since $N_f$ has no path from $s$ to $t$, $s \notin T_f$. For $u \notin T_f$ and $v \in T_f$, $c_f(u, v) = 0$, or else $u$ would reach $t$. As in the proof of the theorem, $f$ fills the forward arcs and empties the backward arcs, so the capacity is $|f|$. By part 1, the arcs of $N_f$ from $S$ to $T$ have residual capacity 0, so no vertex of $S$ reaches $t$, and $T_f \subseteq T$.
3. If $S_f \cup T_f = V$, then each minimum cut has $S \supseteq S_f$ and $T \supseteq T_f$, so $S = S_f$. If a vertex $v$ lies in neither set, then $(S_f, V \setminus S_f)$ and $(V \setminus T_f, T_f)$ are two minimum cuts that put $v$ on different sides.
:::

::: solution exr:flw-vertex-capacities
Replace each vertex $v \ne s, t$ by two vertices $v^-$ and $v^+$ and the arc $(v^-, v^+)$ of capacity $c(v)$. An arc $(u, v)$ becomes $(u^+, v^-)$, with $s^+ = s$ and $t^- = t$. All flow through $v$ passes the new arc, so flows obey the vertex capacities exactly when the new network has them as flows.

For Menger's theorem, give each vertex the capacity 1 and each arc the capacity $n$. Paths that share no inner vertex give a flow, one unit each. An integral flow splits into paths as in the proof of @thm:flw-menger-arcs, and these paths share no inner vertex, since each arc $(v^-, v^+)$ carries at most 1. A minimum cut has capacity at most $n - 2$, since the cut of all arcs $(v^-, v^+)$ does, so it contains no arc of capacity $n$. Its forward arcs are arcs $(v^-, v^+)$, and the vertices $v$ meet each path. There is no arc $(s, t)$, so this works. Each set of vertices that meets all paths meets each of the disjoint paths in a different vertex, which gives the other inequality.
:::

::: solution exr:flw-multi-source
Add a vertex $s^*$ with an arc $(s^*, s_i)$ for each $i$ and a vertex $t^*$ with an arc $(t_j, t^*)$ for each $j$. Give these arcs a capacity larger than the sum of all capacities. As for one source, let no arc enter a source and no arc leave a sink. A flow of the old problem becomes a flow from $s^*$ to $t^*$ with the outflow of $s_i$ on $(s^*, s_i)$ and the inflow of $t_j$ on $(t_j, t^*)$. Conversely, delete the new vertices. The values agree. A bound $a_i$ on the supply of $s_i$ becomes the capacity of $(s^*, s_i)$, and a bound on what $t_j$ can take becomes the capacity of $(t_j, t^*)$.
:::

::: solution exr:flw-decomposition
Repeat the following while some arc has positive flow. If the arcs with positive flow contain a cycle, let $\epsilon$ be its least flow, and subtract $\epsilon$ along the cycle. Otherwise the positive arcs form an acyclic graph. Some vertex has positive outflow and no positive inflow. It is not a vertex with conservation, and not $t$, so it is $s$, and $|f| > 0$. Walk from $s$ along positive arcs. Each vertex $v \ne t$ that the walk enters has positive inflow, so positive outflow, and the walk never repeats a vertex. So it ends at $t$, and subtracting its least flow $\epsilon$ along the path lowers the value by $\epsilon$.

Each step leaves a flow, and makes at least one more arc 0. So there are at most $m$ steps, and $f$ is the sum of the path and cycle flows removed. The values of the path flows sum to $|f|$, since the cycles do not change the value. If $f$ is integral, each $\epsilon$ is an integer and all parts are integral.
:::

::: solution exr:flw-konig-matrix
Take the bipartite graph with the rows on one side and the columns on the other, and an edge for each 1. A set of ones with no two in a line is a matching, and a set of lines that covers all ones is a vertex cover. So @prop:flw-konig gives the claim. For the matrix, rows 2 and 4 have their only 1 in column 1, so at most 3 independent ones exist. The ones at (1, 2), (2, 1), (3, 3) are independent, and row 1, row 3 and column 1 cover all ones. Both numbers are 3.
:::

::: solution exr:flw-distances-to-t
Suppose that some $v$ has $\bar d_{f'}(v) < \bar d_f(v)$, and choose one with the least $\bar d_{f'}(v)$. Then $v \ne t$. Let $w$ be the vertex after $v$ on a shortest path from $v$ to $t$ in $N_{f'}$, so $\bar d_{f'}(w) = \bar d_{f'}(v) - 1 \ge \bar d_f(w)$. If $(v, w)$ is an arc of $N_f$, then $\bar d_f(v) \le 1 + \bar d_f(w) \le 1 + \bar d_{f'}(w) = \bar d_{f'}(v)$, a contradiction. Otherwise $(w, v)$ lies on the augmenting path $P$. Now we use that $P$ is a shortest path from $s$ to $t$: each part of it from a vertex to $t$ is then a shortest path to $t$, so $\bar d_f(w) = \bar d_f(v) + 1$. Then $\bar d_f(v) = \bar d_f(w) - 1 \le \bar d_{f'}(v) - 2$, again a contradiction.
:::

::: solution exr:flw-menger-undirected
Let $D$ be the directed graph with both arcs for each edge, all of capacity 1, and let $f$ be an integral maximum flow. If $f(u, v) = f(v, u) = 1$, set both to 0. This keeps conservation and the value. Now each edge carries flow in at most one direction. The paths of the proof of @thm:flw-menger-arcs share no arc, and no two of them use the two arcs of one edge, so they share no edge. This gives $|f|$ paths that share no edge.

A minimum cut $(S, T)$ of $D$ has as forward arcs one arc for each edge between $S$ and $T$. Removing these $|f|$ edges disconnects $s$ from $t$, since each path from $s$ to $t$ has an edge from $S$ to $T$. As before, a set of edges that disconnects $s$ from $t$ meets each of the disjoint paths in a different edge.
:::

::: solution exr:flw-lower-bounds
Write $f = \ell + g$. The condition $\ell \le f \le c$ becomes $0 \le g \le c - \ell$. The demand condition becomes $g(V, v) - g(v, V) = d(v) - \bigl( \ell(V, v) - \ell(v, V) \bigr) = d'(v)$. So $f$ exists exactly when a circulation $g$ with the capacities $c - \ell$ and the demands $d'$ exists, which @prop:flw-circulation decides. For a flow from $s$ to $t$ with lower bounds, add the arc $(t, s)$ with lower bound 0 and a capacity larger than the sum of all capacities, and set all demands to 0. A circulation of the new graph is a flow from $s$ to $t$ of the old one, with the value $f(t, s)$, and conversely.
:::

::: solution exr:flw-elimination
Let $G^*$ be the number of games left among the teams other than $k$. If a pair vertex $\{i, j\}$ lies in $S$, then $i, j \in S$, or else an arc of capacity $\infty$ crosses. So the pairs in $S$ are pairs inside $R$. Putting all pairs inside $R$ into $S$ does not raise the capacity, so we may assume it. Then
$$c(S, T) = G^* - g(R) + \sum_{i \in R} (W - w_i),$$
where $g(R)$ is the number of games left inside $R$. If $c(S, T) < G^*$, then $\sum_{i \in R} w_i + g(R) > |R| W$. These games give their wins to teams of $R$, so at the end the teams of $R$ have more than $|R| W$ wins, and some team of $R$ has more than $W$.

For the example, $W = 15 + 3 = 18$, and no team has more than 18 wins now. The set $R = \{A, B, C\}$ has $18 + 17 + 17 = 52$ wins and 4 games left among its teams. Since $56 > 3 \cdot 18$, team $D$ is out. In the network, the arcs to $t$ have the capacities $0, 1, 1$, so at most 2 of the 4 games can be placed.
:::

::: solution exr:flw-hall-deficiency
For $X \subseteq U$, the cut with $S = \{s\} \cup X \cup N(X)$ has no forward arc $(u, w)$ and has capacity $|U| - |X| + |N(X)|$. The proof of @prop:flw-hall shows that each minimum cut has capacity at least $|U| - |X| + |N(X)|$ for $X = U \cap S$. So the least capacity is $\min_X \bigl( |U| - |X| + |N(X)| \bigr)$, and by @thm:flw-max-flow-min-cut and @thm:flw-bipartite-matching this is the largest size of a matching. In @fig:flw-matching, $X = \{u_2, u_4\}$ gives $|X| - |N(X)| = 1$, and the formula gives $5 - 1 = 4$, which the matching of the figure reaches.
:::

::: solution exr:flw-ford-paper
Flows along paths, with the total on each arc at most its capacity, add up to a flow in the sense of @def:flw-flow, and its value is the total of the path flows. Conversely, by @exr:flw-decomposition, a maximum flow is a sum of path flows and cycle flows, with the path flows summing to its value. Dropping the cycles keeps the capacities. So the two maxima agree. Ford and Fulkerson credit the problem to T. E. Harris, and Schrijver [@schrijver2002] links it with the railway study of Harris and Ross of @sec:flw-networks.
:::

::: solution exr:flw-elias-paper
Let $F$ be a set of arcs, minimal under inclusion, such that $G - F$ has no path from $s$ to $t$. Let $S$ be the set of vertices that $s$ reaches in $G - F$, and $T = V \setminus S$. Then $t \in T$. Take an arc $(u, v) \in F$. By minimality, $G - F + (u, v)$ has a path from $s$ to $t$, and the path uses $(u, v)$. Its part before $(u, v)$ lies in $G - F$, so $u \in S$. If $v$ were in $S$, the rest of the path would give a path from $s$ to $t$ in $G - F$, so $v \in T$. Conversely, an arc from $S$ to $T$ that is not in $F$ would put its head in $S$. So $F$ is the set of forward arcs of $(S, T)$. A set of least capacity can be taken minimal when the capacities are positive, so the two minima agree.
:::

::: solution exr:flw-edmonds-karp-paper
For each cut, $c_f(S, T) = c(S, T) - f(S, T) + f(T, S) = c(S, T) - |f| \ge |f^*| - |f|$, by @lem:flw-cut-flow. Let $\delta^*$ be the largest residual capacity of an augmenting path. The arcs of $N_f$ with $c_f > \delta^*$ contain no path from $s$ to $t$. Let $S$ be the set that $s$ reaches along them. Each arc of $N_f$ from $S$ to $T$ then has $c_f \le \delta^*$, and there are at most $2m$ of them. So $|f^*| - |f| \le c_f(S, T) \le 2m \delta^*$.

Each augmentation lowers the gap $|f^*| - |f|$ by a factor of at least $1 - 1/(2m)$. After $k$ augmentations the gap is at most $|f^*| e^{-k/(2m)}$, which is below 1 for $k > 2m \ln |f^*|$. The gap is an integer, so it is then 0. This gives $O(m \log |f^*|)$ augmentations. To find a path of largest residual capacity, use a variant of Dijkstra's algorithm that keeps the best bottleneck instead of the shortest length. A binary search over $\Delta$ with a search along the arcs with $c_f \ge \Delta$ also works.
:::

::: solution exr:flw-history
Harris and Ross studied the railway network from the Soviet Union to the countries of Eastern Europe, in a report of 1955 for the US Air Force. They wanted the largest amount that the network could carry and a cut of least capacity, the cheapest set of lines to interrupt. The transportation problem asks for the cheapest way to ship goods from supplies to demands, given the cost of each route. It is a flow problem with costs on a network with a source side and a sink side, and the question of whether a shipment exists at all is a maximum flow. Schrijver traces it to work in the Soviet Union around 1930 and to the work of L. V. Kantorovich and F. L. Hitchcock around 1940. Ford and Fulkerson proved the max-flow min-cut theorem in a report of 1954, published in 1956 [@ford1956], and Elias, Feinstein and Shannon proved it independently in 1956 [@elias1956].
:::

::: solution exr:flw-dinitz-paper
Let $d$ be the distances at the start of a phase and $f'$ the flow at its end. Each arc $(u, v)$ of $N_{f'}$ was an arc of $N_f$, so that $d(v) \le d(u) + 1$, or it is the reverse of an arc of the level graph, so that $d(v) = d(u) - 1$. Along each path of $N_{f'}$ the value of $d$ grows by at most 1 per arc. So each path from $s$ to $t$ in $N_{f'}$ has at least $d(t)$ arcs. If it has exactly $d(t)$ arcs, each of its arcs raises $d$ by 1, so each is an arc of the level graph. Each has positive residual capacity, so the path has no full arc, and the phase would not have ended. So $d_{f'}(t) > d(t)$. Since $1 \le d_f(t) \le n - 1$ while $t$ is reachable, there are at most $n - 1$ phases.
:::

::: solution exr:flw-random-compute
We ran the experiment on a Linux server with Go 1.26. Each vertex got five arcs to random vertices, with loops dropped. The table gives $m$, the maximum value, the augmentations of `EdmondsKarp`, the phases and the paths of `Dinitz`, and the times.

| $n$ | $m$ | value | EK augmentations | EK time | Dinitz phases | Dinitz paths | Dinitz time |
|---|---|---|---|---|---|---|---|
| 250 | 1246 | 219 | 13 | 0.3 ms | 4 | 13 | 0.2 ms |
| 500 | 2495 | 246 | 20 | 0.8 ms | 4 | 20 | 0.5 ms |
| 1000 | 4993 | 296 | 18 | 1.9 ms | 4 | 18 | 0.9 ms |
| 2000 | 9995 | 236 | 18 | 15.1 ms | 4 | 18 | 3.5 ms |

The counts are tiny next to the bound $nm$, about $2 \cdot 10^7$ for $n = 2000$, and the phases are far below $n - 1$. Random networks of this kind are easy. Their minimum cut lies next to $s$ or $t$, whose five arcs carry only about 250 units, and a few short paths fill it. Hard cases for these algorithms need networks built for the purpose.
:::
