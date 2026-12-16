---
title: Exercises
---

::: exercise exr:flw-check-flow {level=1}
Take the network of @fig:flw-opening. Which of the two functions below is a flow? For the one that is, give its value. For the other, name each condition of @def:flw-flow that fails, and where.

1. $sa \mapsto 5$, $sb \mapsto 8$, $ba \mapsto 2$, $ac \mapsto 4$, $ad \mapsto 3$, $bd \mapsto 6$, $dc \mapsto 3$, $ce \mapsto 7$, $df \mapsto 6$, $ef \mapsto 1$, $et \mapsto 6$, $ft \mapsto 7$.
2. The flow of the figure, with the flows on $ad$ and $bd$ changed to 2 and 7.
:::

::: exercise exr:flw-cut-capacities {level=1}
List all cuts of the network of @fig:flw-residual and their capacities. For the flow of value 2 in the figure, compute the net flow across each cut and check @lem:flw-cut-flow. Which cuts are minimum cuts?
:::

::: exercise exr:flw-ford-fulkerson-hand {level=1}
Run @alg:flw-edmonds-karp on the network of @fig:flw-opening from the zero flow. Let the search scan the out-neighbours of each vertex in alphabetical order. Give each augmenting path and its residual capacity, the final flow, and the minimum cut of @alg:flw-min-cut.
:::

::: exercise exr:flw-min-cut-from-flow {level=2}
Let $f$ be a maximum flow, let $S_f$ be the set of vertices that $s$ reaches in $N_f$, and let $T_f$ be the set of vertices that reach $t$ in $N_f$.

1. Show that $S_f \subseteq S$ for each minimum cut $(S, T)$. Conclude that $S_f$ is the same for all maximum flows.
2. Show that $(V \setminus T_f, T_f)$ is a minimum cut, and that $T_f \subseteq T$ for each minimum cut $(S, T)$.
3. Show that the minimum cut is unique exactly when $S_f \cup T_f = V$.
:::

::: exercise exr:flw-vertex-capacities {level=2}
Suppose that each vertex $v \ne s, t$ also has a capacity $c(v)$, a bound on the flow through it. Reduce the problem to an ordinary network by splitting each vertex into two. Then prove Menger's theorem for vertices, for a graph $G$ with no arc $(s, t)$. The largest number of paths from $s$ to $t$ that share no inner vertex equals the least number of vertices other than $s$ and $t$ whose removal leaves no path from $s$ to $t$.
:::

::: exercise exr:flw-multi-source {level=2}
A network has several sources $s_1, \dots, s_k$ and several sinks $t_1, \dots, t_l$. A flow obeys conservation at all other vertices, and its value is the total net outflow of the sources. Reduce the problem of a maximum flow to the case of one source and one sink. How do you handle a bound on what each source can supply?
:::

::: exercise exr:flw-decomposition {level=2}
Let $f$ be a flow in a network with no arc into $s$ and no arc out of $t$. Show that $f$ is a sum of at most $m$ flows, each of which sends a constant amount along a path from $s$ to $t$ or around a cycle. The amounts on the paths sum to $|f|$. Show that an integral $f$ splits into integral parts.
:::

::: exercise exr:flw-konig-matrix {level=2}
In a matrix of zeros and ones, a line is a row or a column. Show by @prop:flw-konig that the least number of lines that cover all ones equals the largest number of ones with no two in a line. Find both numbers for the matrix with the rows $1100$, $1000$, $0111$, $1000$.
:::

::: exercise exr:flw-distances-to-t {level=3}
Let $\bar d_f(v)$ be the distance from $v$ to $t$ in $N_f$. Show that one augmentation of @alg:flw-edmonds-karp never lowers $\bar d_f(v)$, for any vertex $v$. Adapt the proof of @lem:flw-distances, and say where it uses that the augmenting path is a shortest path.
:::

::: exercise exr:flw-menger-undirected {level=3}
Prove Menger's theorem for edges in an undirected graph: the largest number of paths from $s$ to $t$ that pairwise share no edge equals the least number of edges whose removal disconnects $s$ from $t$. Replace each edge $uv$ by the two arcs $(u, v)$ and $(v, u)$, and explain what to do with a flow that uses both.
:::

::: exercise exr:flw-lower-bounds {level=3}
Each arc now also has a lower bound $\ell(u, v) \le c(u, v)$, and a circulation must satisfy $\ell(u, v) \le f(u, v) \le c(u, v)$ besides the demands. Reduce this problem to a circulation with demands and no lower bounds (@def:flw-circulation). Then decide whether a flow from $s$ to $t$ with lower bounds exists, by adding an arc $(t, s)$.
:::

::: exercise exr:flw-elimination {level=3}
In the network of team elimination in @sec:flw-applications, suppose that the maximum flow is less than the number of games left among the other teams. Let $R$ be the set of teams in $S$ for a minimum cut $(S, T)$. Show that the teams of $R$ have, now and in their games among themselves, more than $|R| W$ wins together, so some team of $R$ ends above $W$. Apply this to four teams $A, B, C, D$ with $18, 17, 17, 15$ wins. One game is left between $A$ and $B$, one between $A$ and $C$, two between $B$ and $C$, and one between $D$ and each of the others. Is $D$ out?
:::

::: exercise exr:flw-hall-deficiency {level=3}
Let $G$ be a bipartite graph with the parts $U$ and $W$. Show from the minimum cut of the proof of @prop:flw-hall that the largest size of a matching is
$$|U| - \max_{X \subseteq U} \bigl( |X| - |N(X)| \bigr).$$
Check the formula on @fig:flw-matching.
:::

::: exercise exr:flw-ford-paper {level=4 source=ford1956}
Ford and Fulkerson [@ford1956] treat a flow as a sum of flows along paths from $s$ to $t$. Let no arc enter $s$ and no arc leave $t$. Show that the largest total of such path flows, within the capacities, equals the largest value of a flow in the sense of @def:flw-flow. Then find in the paper who posed the problem to the authors.
:::

::: exercise exr:flw-elias-paper {level=4 source=elias1956}
Elias, Feinstein and Shannon [@elias1956] state the theorem for a cut as a set of arcs whose removal leaves no path from the source to the sink. Show that each such set that is minimal under inclusion is the set of forward arcs of an $s$-$t$ cut $(S, T)$. Conclude that their minimum equals the minimum of @def:flw-cut when all capacities are positive.
:::

::: exercise exr:flw-edmonds-karp-paper {level=4 source=edmonds1972}
Edmonds and Karp [@edmonds1972] also study the rule that augments along a path of largest residual capacity. With integer capacities and a maximum value $|f^*|$, show that such a path has residual capacity at least $(|f^*| - |f|)/(2m)$. Conclude that the rule makes $O(m \log |f^*|)$ augmentations, and give a way to find such a path.
:::

::: exercise exr:flw-history {level=4 source=schrijver2002}
Read the account of Schrijver [@schrijver2002]. Which network did Harris and Ross study, for whom, and what did they want to find? What did the transportation problem ask, and how does it relate to flows? Give the dates of the first proofs of the max-flow min-cut theorem.
:::

::: exercise exr:flw-dinitz-paper {level=4 source=dinitz2006}
Dinitz [@dinitz2006] describes his algorithm of 1970 with layered networks. Prove the claim of @sec:flw-edmonds-karp that after each phase of @alg:flw-dinitz the distance $d_f(t)$ grows, so that there are at most $n - 1$ phases.
:::

::: exercise exr:flw-random-compute {level=2 compute=true}
Build random networks with $n = 250, 500, 1000, 2000$ vertices, in which each vertex has arcs to five random vertices, with random capacities from 1 to 100. Take the source 0 and the sink $n - 1$. Run `EdmondsKarp` and `Dinitz`, and count the augmentations, the phases and the paths. Compare them with the bounds $nm$ of @thm:flw-edmonds-karp and $n - 1$ for the phases.
:::
