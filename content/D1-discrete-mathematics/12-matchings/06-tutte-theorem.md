---
title: Tutte's theorem
---

Hall's theorem is about bipartite graphs. For a general graph, the obstacles to a perfect matching come from odd components. For a graph $H$ let $\operatorname{odd}(H)$ be the number of components of $H$ with an odd number of vertices. For a set $S$ of vertices of $G$, the graph $G - S$ is $G$ with the vertices of $S$ and their edges removed.

## Tutte's condition

Let $G$ have a perfect matching $M$, and let $S$ be a set of vertices. A component $H$ of $G - S$ with an odd number of vertices cannot be covered by edges inside $H$. So some vertex of $H$ has its partner outside $H$, and this partner is in $S$, since no edge joins two components of $G - S$. Different odd components use different vertices of $S$. So
$$ \operatorname{odd}(G - S) \le \lvert S \rvert \quad \text{for every set } S \text{ of vertices of } G . $$ {#eq:match-tutte-condition}
For $S = \emptyset$ the condition says that each component of $G$ has an even number of vertices. Tutte proved in 1947 that the condition is also sufficient [@tutte1947].

::: theorem thm:tutte (Tutte's theorem)
A graph $G$ has a perfect matching if and only if @eq:match-tutte-condition holds.
:::

::: lean thm:tutte
:::

We proved above that the condition is necessary. The proof that it is sufficient is longer, and we leave it to the books in the notes of this chapter. For a bipartite graph, @thm:hall gives a shorter route (@exr:match-tutte-hall).

@fig:tutte-odd shows a use of the theorem. The graph has 16 vertices, and each vertex has degree 3. Let $S = \{s\}$ be the centre. Then $G - S$ has three components with 5 vertices each, so $\operatorname{odd}(G - S) = 3 > 1 = \lvert S \rvert$. So the graph has no perfect matching. Each of the three edges at $s$ is a [bridge]{.idx}: its removal disconnects the graph (@def:bridge).

::: figure fig:tutte-odd {fig=d1-tutte-odd width=0.45}
A graph in which each vertex has degree 3, with no perfect matching. The removal of the centre $s$ leaves three components with 5 vertices each. At most one of them can be matched to $s$.
:::

::: pitfall pit:match-even-not-enough (An even number of vertices is not enough)
A connected graph with an even number of vertices satisfies the condition for $S = \emptyset$, but it may still fail for other sets. The star $K_{1,3}$ has four vertices, and the removal of the centre leaves three components with one vertex each. So $K_{1,3}$ has no perfect matching. In the same way, @fig:tutte-odd shows that a regular graph need not have a perfect matching, although a regular bipartite graph has one (@cor:match-regular).
:::

## Petersen's theorem

The graph of @fig:tutte-odd has bridges. Petersen proved in 1891 that without bridges this cannot happen [@petersen1891].

::: theorem thm:match-petersen (Petersen's theorem) {lean="none: Mathlib has Tutte's theorem, but the parity count of the edges from each odd component is a proof of about 200 lines"}
Every graph in which each vertex has degree 3 and no edge is a bridge has a perfect matching.
:::

::: proof
We check @eq:match-tutte-condition and use @thm:tutte. Let $S$ be a set of vertices, and let $H$ be an odd component of $G - S$, with $k$ vertices and $m_H$ edges to $S$. The degrees of the vertices of $H$ add up to $3k$. Each edge inside $H$ adds 2 to this sum, and each edge from $H$ to $S$ adds 1. So $3k = 2 e + m_H$, where $e$ is the number of edges inside $H$. Since $k$ is odd, $m_H$ is odd, so $m_H \ge 1$. If $m_H = 1$, then this edge is a bridge, since $H$ meets the rest of $G$ only through it. So $m_H \ge 3$.

Each vertex of $S$ is an end of at most 3 edges, so at most $3 \lvert S \rvert$ edges end in $S$. The edges from the odd components to $S$ are among them, so
$$ 3 \operatorname{odd}(G - S) \le \sum_{H} m_H \le 3 \lvert S \rvert . $$
So $\operatorname{odd}(G - S) \le \lvert S \rvert$.
:::

The Petersen graph (@def:graph-petersen) has no bridge, so it has a perfect matching. The five edges that join the outer cycle to the inner star form one.

The proof of @thm:tutte that is left out also gives a formula for $\nu(G)$. This is the [Tutte-Berge formula]{.idx}: a maximum matching leaves exactly $\max_S \bigl( \operatorname{odd}(G - S) - \lvert S \rvert \bigr)$ vertices free. The algorithm of Edmonds (@pit:match-odd-cycles) finds a maximum matching and a set $S$ that attains this maximum.

::: check chk:match-tutte
1. Use @eq:match-tutte-condition to show that the star $K_{1,5}$ and the path $P_5$ have no perfect matching.
2. In the Petersen graph let $S$ be the five vertices of the outer cycle. Find $\operatorname{odd}(G - S)$.
3. Let $G$ be connected with an even number of vertices, and let $v$ be a vertex. Show that $\operatorname{odd}(G - v)$ is odd.
:::
