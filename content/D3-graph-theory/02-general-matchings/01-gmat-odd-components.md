---
title: Odd cycles and odd components
---

The matchings of D1 live in every graph, but its search for augmenting paths needs a bipartite graph. Odd cycles break the search, and odd components block perfect matchings.

## Maximum matchings

Recall that a [[matching|matching]] $M$ of $G$ is a set of edges without common ends (@def:matching). A vertex is covered by $M$ when it is an end of an edge of $M$, and free otherwise. A **maximum matching** of $G$ is a matching with the largest number of edges. This number is the **matching number** $\nu(G)$. A maximum matching need not be unique, and a matching to which no edge can be added need not be maximum.

Berge's theorem (@thm:berge) holds in every graph: a matching $M$ is maximum if and only if $G$ has no [[augmenting-path|augmenting path]] for $M$. To find a maximum matching it is enough to find augmenting paths. In a bipartite graph the search of @alg:bipartite-matching finds them. In a general graph it can fail, as @fig:gmat-odd-cycle shows.

::: figure fig:gmat-odd-cycle {fig=d3-gmat-odd-cycle width=0.5}
The search of D1 on the 5-cycle $r\,a\,b\,c\,d$ with the extra vertex $f$ and $M = \{ab, cd\}$. The arrows show its order. It reaches $d$ last and stops, but $r\,d\,c\,b\,a\,f$ is an augmenting path.
:::

@fig:gmat-odd-cycle repeats the example of @pit:match-odd-cycles. The search from $r$ visits each vertex once. It reaches $a$ by an edge outside $M$, so it may leave $a$ only along the edge $ab$ of $M$. The augmenting path reaches $a$ by the edge $ba$ of $M$, and leaves along $af$. In a bipartite graph each vertex lies at an even place on every alternating path from $r$, or at an odd place on every one. An odd cycle through $r$ gives each of its vertices both kinds of place. @sec:gmat-blossom repairs the search by shrinking odd cycles.

## Odd components and the deficiency

An **odd component** of a graph $H$ is a [[connected-component|component]] of $H$ with an odd number of vertices, and $\operatorname{odd}(H)$ is the number of odd components of $H$. D1 proved Tutte's condition @eq:match-tutte-condition for a graph with a perfect matching: each odd component of $G - S$ sends one vertex to its own partner in $S$. The same count bounds every matching.

::: definition def:gmat-deficiency (Deficiency)
For a set $S$ of vertices of a graph $G$, let $\operatorname{def}_G(S) = \operatorname{odd}(G - S) - \lvert S \rvert$. The **deficiency** of $G$ is
$$ \operatorname{def}(G) = \max_{S \subseteq V(G)} \bigl( \operatorname{odd}(G - S) - \lvert S \rvert \bigr) , $$
where $S$ runs over all sets of vertices, the empty set included.
:::

::: lean def:gmat-deficiency
:::

The empty set gives $\operatorname{def}(G) \ge \operatorname{odd}(G) \ge 0$. Tutte's condition says that $\operatorname{def}(G) = 0$.

::: proposition prop:gmat-deficiency-parity (The deficiency bound)
Let $G$ have $n$ vertices, and let $S$ be a set of vertices.

1. $\operatorname{odd}(G - S) - \lvert S \rvert \equiv n \pmod 2$.
2. Every matching of $G$ leaves at least $\operatorname{odd}(G - S) - \lvert S \rvert$ vertices free. So $\nu(G) \le \bigl( n - \operatorname{def}(G) \bigr)/2$.
:::

::: proof
The vertex count is $n = \lvert S \rvert + \sum_K \lvert K \rvert$, summed over the components $K$ of $G - S$. Modulo 2 the sum is $\operatorname{odd}(G - S)$, and $\lvert S \rvert \equiv -\lvert S \rvert$. This gives the first part.

Let $M$ be a matching. If an odd component $K$ is covered by edges of $M$ inside $K$, then $\lvert K \rvert$ is even. So each odd component has a vertex that is free or matched to a vertex outside $K$. That vertex lies in $S$, since no edge joins two components of $G - S$. At most $\lvert S \rvert$ odd components get a partner in $S$, so at least $\operatorname{odd}(G - S) - \lvert S \rvert$ of them contain a free vertex. A matching covers $2\lvert M \rvert$ vertices, so $2\lvert M \rvert \le n - \operatorname{def}_G(S)$ for every $S$.
:::

::: lean prop:gmat-deficiency-parity
:::

::: example
In @fig:gmat-opening the set $S = \{s, t\}$ gives $\operatorname{odd}(G - S) - \lvert S \rvert = 4 - 2 = 2$. So every matching leaves at least two students free, and $\nu(G) \le 5$. The matching $\{sa, bc, de, tf, hi\}$ has five edges, so $\nu(G) = 5$ and $\operatorname{def}(G) = 2$.
:::

@sec:gmat-tutte-berge proves that the bound of the proposition is always attained. Some set $S$ makes the count exact.

::: check chk:gmat-odd-components
1. Find $\nu$ and $\operatorname{def}$ of the star $K_{1,3}$ and of the path $P_5$.
2. In @fig:gmat-odd-cycle, which matching does a switch along the path $r\,d\,c\,b\,a\,f$ give?
3. Let $n$ be even. Show that $\operatorname{odd}(G - S)$ and $\lvert S \rvert$ have the same parity for every set $S$.
:::
