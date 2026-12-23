---
title: Matchings by flows
---

Five workers apply for five jobs, and each worker can do only some of the jobs. How many workers can get a job, with at most one worker per job? D1 solved this problem with augmenting paths (@alg:bipartite-matching). Flows solve it again, and the max-flow min-cut theorem then gives the theorems of Kőnig and Hall in a few lines.

## The network of a bipartite graph

Let $G$ be a bipartite graph with the parts $U$ and $W$ and the edge set $E$. Build a network $N_G$ with the vertices $U \cup W$ and two new vertices $s$ and $t$. It has the arcs

- $(s, u)$ of capacity 1 for each $u \in U$;
- $(u, w)$ of capacity 1 for each edge $uw \in E$ with $u \in U$ and $w \in W$;
- $(w, t)$ of capacity 1 for each $w \in W$.

@fig:flw-matching shows the network of a graph with five vertices on each side and nine edges.

::: figure fig:flw-matching {fig=d12-flw-matching width=0.9}
The network of a bipartite graph with the parts $\{u_1, \dots, u_5\}$ and $\{v_1, \dots, v_5\}$ and nine edges, all arcs of capacity 1. The four edges $u_1 v_2$, $u_2 v_1$, $u_3 v_3$, $u_5 v_4$ in the accent colour form a largest matching, and the arcs with flow 1 are in the same colour. The vertices $u_2$ and $u_4$ have the single neighbour $v_1$, so no matching covers both.
:::

::: theorem thm:flw-bipartite-matching (Matchings are integral flows) {lean="none: the proof needs integral maximum flows, which this library has not stated yet"}
The largest size of a [[matching]] of $G$ equals the value of a maximum flow in $N_G$. If $f$ is an integral maximum flow, then the edges $uw$ with $f(u, w) = 1$ form a largest matching. The Ford-Fulkerson method finds one in $O(n(n + m))$ steps, for $n$ vertices and $m$ edges of $G$.
:::

::: proof
Let $M$ be a matching. Send one unit along $s, u, w, t$ for each edge $uw \in M$. The edges of $M$ share no vertex, so each arc gets at most one unit, and this is a flow of value $|M|$.

Conversely, let $f$ be an integral flow, so that each arc carries 0 or 1. A vertex $u \in U$ receives at most 1, along $(s, u)$, so it sends 1 along at most one arc $(u, w)$. In the same way a vertex $w \in W$ sends at most 1, along $(w, t)$, so it receives 1 along at most one arc $(u, w)$. So the edges $uw$ with $f(u, w) = 1$ share no vertex and form a matching $M$. Apply @lem:flw-cut-flow to the cut with $S = \{s\} \cup U$. No arc goes from $T$ to $S$, and the arcs from $S$ to $T$ are the arcs $(u, w)$. So $|f| = f(S, T) = |M|$.

By @thm:flw-integrality, some maximum flow is integral, and the method finds one. Its matching has the size of a maximum flow, and no matching is larger, by the first part. The value is at most $|U| \le n$, so there are at most $n$ augmentations, of $O(n + m)$ steps each.
:::

::: algorithm alg:flw-bipartite-matching (Bipartite matching by a flow)
Input: a bipartite graph $G$ with the parts $U$ and $W$.

1. build the network $N_G$
2. find an integral maximum flow $f$ in $N_G$ by @alg:flw-edmonds-karp
3. return the edges $uw$ with $f(u, w) = 1$
:::

The Go function `BipartiteMatching` numbers the left vertices $0, \dots, n_l - 1$, the right vertices $n_l, \dots, n_l + n_r - 1$, then $s$ and $t$. It remembers the index of the arc of each edge and reads the flow on it at the end.

```go file=examples/D12/flow/matching.go region=bipartite-matching
s, t := nl+nr, nl+nr+1
g := New(nl + nr + 2)
for u := range nl {
    g.AddArc(s, u, 1)
}
for v := range nr {
    g.AddArc(nl+v, t, 1)
}
idx := make([]int, len(edges))
for k, e := range edges {
    idx[k] = g.AddArc(e[0], nl+e[1], 1) // each edge becomes an arc from left to right
}
EdmondsKarp(g, s, t)
var m [][2]int
for k, e := range edges {
    if g.Arcs[idx[k]].Flow == 1 { // the arcs with flow 1 form the matching
        m = append(m, e)
    }
}
return m
```

The test `TestBipartiteMatching` compares the size of the result with a search of all subsets of edges, on random bipartite graphs with up to 6 vertices on each side.

An augmenting path in $N_f$ is an augmenting path for the matching in the sense of D1 (@def:augmenting-path). It leaves $s$ to a vertex $u$ that no edge of $M$ covers, and it reaches $t$ from a vertex $w$ that no edge of $M$ covers. In between it goes forward along edges not in $M$, from $U$ to $W$, and backward along edges of $M$, from $W$ to $U$. So the method of D1 is the Ford-Fulkerson method on $N_G$.

## Kőnig's theorem and Hall's theorem

A minimum cut of $N_G$ gives a smallest [[vertex-cover|vertex cover]] (@def:vertex-cover). The proof is cleaner if the arcs $(u, w)$ have a capacity larger than $|U|$, for example $n + 1$. This changes no flow of the proof of @thm:flw-bipartite-matching, since a vertex $u$ still receives at most 1 and the flows stay the same.

::: proposition prop:flw-konig (Kőnig's theorem) {lean="none: the proof needs integral maximum flows, which this library has not stated yet"}
In a bipartite graph, the largest size of a matching equals the least size of a vertex cover.
:::

::: proof
Each edge of a matching $M$ needs its own vertex in a cover $C$, since no vertex covers two edges of $M$. So $|M| \le |C|$.

Give the arcs $(u, w)$ the capacity $n + 1$, and let $(S, T)$ be a minimum cut of $N_G$. The cut with $S = \{s\}$ has capacity $|U| \le n$, so $(S, T)$ has no forward arc $(u, w)$. Set $C = (U \cap T) \cup (W \cap S)$. Its forward arcs are the arcs $(s, u)$ with $u \in U \cap T$ and $(w, t)$ with $w \in W \cap S$, so $c(S, T) = |C|$. The set $C$ is a vertex cover. An edge $uw$ with $u \notin C$ and $w \notin C$ would have $u \in S$ and $w \in T$, and its arc would be a forward arc of the cut. By @thm:flw-max-flow-min-cut and @thm:flw-bipartite-matching, a largest matching has the size $c(S, T) = |C|$.
:::

This is the theorem of D1 (@thm:konig), now as a case of max-flow min-cut. In @fig:flw-matching the minimum cut has $S = \{s, u_2, u_4, v_1\}$, and it gives the cover $\{u_1, u_3, u_5, v_1\}$ of size 4. For a set $X \subseteq U$, let $N(X)$ be the set of vertices of $W$ with a neighbour in $X$. Hall's condition follows from the same cut.

::: proposition prop:flw-hall (Hall's theorem)
A bipartite graph with the parts $U$ and $W$ has a matching that covers $U$ exactly when $|N(X)| \ge |X|$ for each $X \subseteq U$.
:::

::: proof
If a matching covers $U$, it maps $X$ to $|X|$ different vertices of $N(X)$. Conversely, suppose that no matching covers $U$. Then the maximum flow of $N_G$, with the capacity $n + 1$ on the arcs $(u, w)$, has a value below $|U|$. Let $(S, T)$ be a minimum cut, so that $c(S, T) < |U|$, and let $X = U \cap S$. The cut has no forward arc $(u, w)$, so $N(X) \subseteq W \cap S$. Thus
$$|U| > c(S, T) = |U \setminus X| + |W \cap S| \ge |U| - |X| + |N(X)|,$$
and $|N(X)| < |X|$.
:::

::: lean prop:flw-hall
:::

In @fig:flw-matching the set $X = \{u_2, u_4\}$ has $N(X) = \{v_1\}$, so no matching covers all five left vertices, and the largest matching has size 4. @sec:flw-lean states Hall's theorem in the form of Mathlib.

## Faster matching

@thm:flw-bipartite-matching gives $O(nm)$ steps when each vertex has an edge. J. E. Hopcroft and R. M. Karp found an algorithm that takes $O(m \sqrt{n})$ steps [@hopcroft1973]. In each round it augments along a largest set of shortest augmenting paths that share no vertex, and $O(\sqrt{n})$ rounds suffice. In the language of flows, it is Dinitz's algorithm on $N_G$: a round is a phase, and the paths of a phase form a blocking flow.

::: check chk:flw-matching
1. In @fig:flw-matching, give a second largest matching, and check that the cover $\{u_1, u_3, u_5, v_1\}$ meets all nine edges.
2. Why does the proof of @prop:flw-konig need the large capacity on the arcs $(u, w)$?
3. Add the edge $u_4 v_5$ to the graph of @fig:flw-matching. Is there now a perfect matching?
:::
