---
title: Augmenting paths
---

The greedy matching $\{x_1 y_1, x_2 y_3, x_3 y_2\}$ of @pit:match-greedy cannot grow by one more edge. But it can grow if we first move some edges. This section shows how to find such moves, and how they lead to an algorithm.

## Alternating and augmenting paths

Let $M$ be a matching in a graph $G$. An [alternating path]{.idx} is a path (@def:path) whose edges are in turn in $M$ and not in $M$.

::: definition def:augmenting-path (Augmenting path)
Let $M$ be a matching in a graph $G$. An **augmenting path** for $M$ is an alternating path with at least one edge whose two ends are free.
:::

::: lean def:augmenting-path
:::

The first and the last edge of an augmenting path are not in $M$, since their ends are free. So an augmenting path has $k$ edges of $M$ and $k + 1$ edges outside $M$, for some $k \ge 0$. A single edge whose ends are both free is an augmenting path with $k = 0$.

In the left panel of @fig:augmenting-path the path $(x_4, y_1, x_1, y_2, x_3, y_4)$ is augmenting for the greedy matching. Its edges $x_4 y_1$, $x_1 y_2$ and $x_3 y_4$ are outside $M$, the edges $y_1 x_1$ and $y_2 x_3$ are in $M$, and its ends $x_4$ and $y_4$ are free. We remove the two edges of $M$ on the path and add the three others. The new set has four edges, and it is the matching of @fig:matching.

::: figure fig:augmenting-path {fig=d1-augmenting-path width=0.75}
Left: the greedy matching with three edges, and an augmenting path from $x_4$ to $y_4$ (dashed edges are not in the matching). Right: the matching after the switch along the path, with four edges.
:::

For two sets of edges $A$ and $B$, the [symmetric difference]{.idx} $A \mathbin{\triangle} B$ is the set of edges in exactly one of them. The switch along a path $P$ replaces $M$ by $M \mathbin{\triangle} E(P)$, where $E(P)$ is the set of edges of $P$.

::: proposition prop:match-switch (A switch makes a larger matching)
If $P$ is an augmenting path for a matching $M$, then $M \mathbin{\triangle} E(P)$ is a matching with $\lvert M \rvert + 1$ edges.
:::

::: proof
The switch removes the $k$ edges of $M$ on $P$ and adds the $k + 1$ other edges of $P$, so the size grows by one. An inner vertex of $P$ was covered by one edge of $P$ in $M$, and after the switch it is covered by the other edge of $P$ at it. The two ends of $P$ were free, and after the switch each is covered by one edge of $P$. A vertex outside $P$ keeps its edge of $M$, if it has one, and that edge does not touch $P$. So no vertex is an end of two edges of the new set.
:::

::: lean prop:match-switch
:::

## Berge's theorem

The converse is the main fact of this section: if no augmenting path exists, then the matching is already maximum. Berge proved it in 1957 for all graphs [@berge1957].

::: theorem thm:berge (Berge's theorem) {lean="none: this library has only one direction, that a maximum matching has no augmenting path, not the converse"}
A matching $M$ in a graph $G$ is a maximum matching if and only if $G$ has no augmenting path for $M$.
:::

::: proof
If $G$ has an augmenting path for $M$, then @prop:match-switch gives a larger matching, so $M$ is not maximum.

Conversely, suppose that $M$ is not maximum, and let $M'$ be a matching with $\lvert M' \rvert > \lvert M \rvert$. Let $H$ be the graph on the vertices of $G$ with the edge set $M \mathbin{\triangle} M'$. A vertex is an end of at most one edge of $M$ and at most one edge of $M'$, so each vertex has degree at most 2 in $H$. A connected graph with all degrees at most 2 is a path or a cycle: a walk from a vertex of the smallest degree can continue until it returns or stops. Along each component of $H$ the edges are in turn from $M$ and from $M'$, since two edges of one matching have no common end. So each cycle of $H$ has even length and as many edges of $M$ as of $M'$.

The set $M \mathbin{\triangle} M'$ has more edges of $M'$ than of $M$, so some component of $H$ also has more edges of $M'$. This component is a path $P$ that starts and ends with an edge of $M'$. Let $v$ be an end of $P$. If $v$ were covered by an edge $e$ of $M$, then $e$ would not be in $M'$, since the edge of $M'$ at $v$ is on $P$ and is not in $M$. So $e$ would be an edge of $H$ at $v$, and $v$ would have degree 2 in $H$. This is false for an end of a path. So both ends of $P$ are free for $M$, and $P$ is an augmenting path for $M$.
:::

The theorem gives a method: start with any matching, find an augmenting path, switch, and repeat. Each switch adds one edge, so at most $n/2$ switches occur in a graph with $n$ vertices. The hard part is the search for an augmenting path.

## The algorithm for bipartite graphs

Let $G$ be bipartite with the sides $X$ and $Y$. An alternating path from a free vertex $u \in X$ goes from $X$ to $Y$ along edges outside $M$, and from $Y$ back to $X$ along edges of $M$. A depth-first search (@alg:dfs) from $u$ with these rules finds every vertex of $Y$ that an alternating path from $u$ reaches. Each vertex of $Y$ is visited at most once.

::: algorithm alg:bipartite-matching (Maximum matching by augmenting paths)
1. set $M = \emptyset$
2. for each vertex $u \in X$:
3. $\quad$ search from $u$, from $X$ to $Y$ along edges outside $M$ and from $Y$ to $X$ along edges of $M$, and visit each vertex of $Y$ at most once
4. $\quad$ if the search reaches a free vertex of $Y$, switch $M$ along the path from $u$ to it
5. return $M$
:::

::: lean alg:bipartite-matching
:::

The function `Max` of `examples/D1/matching` does these steps. The function `try` searches from a vertex $u$ of $X$. A neighbour $v$ ends an augmenting path if it is free. Otherwise the search continues from the partner of $v$. When the search succeeds, the recursion switches the edges on the way back:

```go file=examples/D1/matching/matching.go region=augment
var seen []bool
var try func(u int) bool
try = func(u int) bool { // look for an augmenting path from the left vertex u
    for _, v := range g.Adj[u] {
        if seen[v] {
            continue
        }
        seen[v] = true
        if matchR[v] < 0 || try(matchR[v]) { // v is free, or its partner can move on
            matchL[u], matchR[v] = v, u
            return true
        }
    }
    return false
}
for u := 0; u < g.L; u++ {
    seen = make([]bool, g.R)
    if try(u) {
        size++
    }
}
```

Each search looks at each edge at most once, so it takes time proportional to $n + m$ for $n$ vertices and $m$ edges. The whole algorithm takes time proportional to $n (n + m)$.

::: theorem thm:match-bipartite-correct (The algorithm is correct) {lean="none: needs the other direction of Berge's theorem and an invariant of the search in `matchBipartite`; the proof is long"}
For a bipartite graph, @alg:bipartite-matching returns a maximum matching.
:::

::: proof
By @prop:match-switch, $M$ stays a matching. By @thm:berge, it suffices to show that at the end no augmenting path exists. Such a path would join a free vertex of $X$ to a free vertex of $Y$, since a path with an odd number of edges in a bipartite graph changes sides. A vertex of $X$ that is free at the end was free when the search from it failed. So it suffices to show the following. Let $M$ have no augmenting path that starts at $u \in X$, and let $P$ be an augmenting path from another vertex $x' \in X$ to $y' \in Y$. Then the new matching $M' = M \mathbin{\triangle} E(P)$ has no augmenting path that starts at $u$.

Suppose that $Q$ is an augmenting path for $M'$ from $u$. The path $Q$ meets $P$, since otherwise all its edges have the same status for $M$ and $M'$, and $Q$ would be augmenting for $M$. Let $w$ be the first vertex of $Q$ on $P$. Each vertex of $P$ is covered by $M'$ by an edge of $P$. If $w$ were in $X$, then $Q$ would enter $w$ along the edge of $M'$ at $w$, which is on $P$, and an earlier vertex of $Q$ would be on $P$. So $w \in Y$, and $Q$ enters $w$ along an edge outside $M'$ and outside $P$, so outside $M$. If $w \ne y'$, the edge of $P$ from $w$ towards $y'$ is in $M$. So the part of $Q$ from $u$ to $w$, followed by the part of $P$ from $w$ to $y'$, is an alternating path for $M$. Its end $y'$ is free for $M$, and $u$ is free for $M$, since $M'$ covers all vertices that $M$ covers. So it is an augmenting path for $M$ from $u$, a contradiction.
:::

Hopcroft and Karp found in 1973 a faster method [@hopcroft1973]. Each round finds many shortest augmenting paths with no common vertex and switches all of them. Only about $2 \sqrt{n}$ rounds are needed, so the time is proportional to $m \sqrt{n}$.

## A cover from the last search

When the algorithm stops, the last searches also give a proof that the matching is maximum. Let $Z$ be the set of vertices that an alternating path from some free vertex of $X$ reaches, the free vertices of $X$ included. Let
$$ C = (X \setminus Z) \cup (Y \cap Z) , \qquad S = X \cap Z . $$

::: proposition prop:match-cover-from-search (The search gives a cover and a Hall set) {lean="none: needs the state of the last search of `matchBipartite`; the proof is long"}
Let $M$ be a maximum matching of a bipartite graph. Then $C$ is a vertex cover with $\lvert C \rvert = \lvert M \rvert$. Also $N(S) = Y \cap Z$, and $\lvert S \rvert - \lvert N(S) \rvert$ is the number of free vertices of $X$.
:::

::: proof
A vertex $y \in Y \cap Z$ is covered by $M$, since otherwise the path that reaches it is augmenting. Its partner is reached next, so it is in $Z$. A vertex of $X \cap Z$ that is covered by $M$ is reached from its partner, since the paths come back to $X$ only along edges of $M$. So the edges of $M$ pair $Y \cap Z$ with the covered vertices of $S$, and $\lvert S \rvert - \lvert Y \cap Z \rvert$ is the number of free vertices of $X$.

Let $xy$ be an edge with $x \in S$. If $xy \notin M$, then the path that reaches $x$ continues to $y$, so $y \in Z$. If $xy \in M$, then $y \in Z$ by the paragraph above. So each edge has its end in $X \setminus Z$ or in $Y \cap Z$, and $C$ is a vertex cover. Also $N(S) \subseteq Y \cap Z$, and the other inclusion holds since each vertex of $Y \cap Z$ is reached from a vertex of $S$.

Each free vertex of $X$ is in $Z$, so each vertex of $C$ is covered by $M$. No edge of $M$ has both ends in $C$, since the partner of a vertex of $Y \cap Z$ is in $Z$. So the map that sends each vertex of $C$ to its edge of $M$ is injective, and $\lvert C \rvert \le \lvert M \rvert$, and @prop:match-weak-duality gives equality.
:::

So the algorithm gives a second proof of @thm:konig. It also answers @pit:match-hall-all-sets: when $M$ does not cover $X$, the set $S$ has fewer neighbours than elements. The function `Cover` of `examples/D1/matching` computes $Z$ by a second depth-first search from all free vertices of $X$, and returns $C$.


In @fig:matching only $x_5$ is free in $X$. The alternating paths from $x_5$ reach $y_1$ and $y_3$, then their partners $x_4$ and $x_2$, and no more vertices. So $S = \{x_2, x_4, x_5\}$, as in @fig:hall-violator, and $C = \{x_1, x_3, y_1, y_3\}$, as in @fig:konig-cover.

::: pitfall pit:match-odd-cycles (The search needs a bipartite graph)
@thm:berge holds for all graphs, but the search of @alg:bipartite-matching does not. Take the cycle $(r, a, b, c, d)$, an extra vertex $f$ adjacent to $a$, and $M = \{ab, cd\}$. The path $(r, d, c, b, a, f)$ is augmenting. A search from $r$ that first visits $a$ goes on to $b$, $c$ and $d$, and then stops, since $a$ is already visited. In an odd cycle a vertex can be reached at both an odd and an even place of a path. Edmonds solved this in 1965: his algorithm shrinks such an odd cycle, called a [blossom]{.idx}, to one vertex [@edmonds1965].
:::

::: check chk:match-augmenting
1. In @fig:augmenting-path, find a second augmenting path for the greedy matching, and the matching after the switch along it.
2. In the path $P_6 = (v_1, \dots, v_6)$ let $M = \{v_2 v_3, v_4 v_5\}$. Find an augmenting path, and show that $M$ is maximal but not maximum.
3. Run @alg:bipartite-matching on $K_{3,3}$ with the vertices of $X$ in the order $x_1, x_2, x_3$ and each list of neighbours in the order $y_1, y_2, y_3$. Which matching does it return?
:::
