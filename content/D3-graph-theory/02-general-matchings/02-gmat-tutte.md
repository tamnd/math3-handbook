---
title: Tutte's theorem
---

D1 stated Tutte's theorem and proved that its condition is necessary. Here we prove that it is sufficient. The proof is the one of Lovász, in the form that Diestel gives [@diestel2017, Section 2.2].

## The proof

::: theorem thm:gmat-tutte (Tutte's theorem)
A graph $G$ has a perfect matching if and only if $\operatorname{odd}(G - S) \le \lvert S \rvert$ for every set $S$ of vertices of $G$.
:::

::: lean thm:gmat-tutte
:::

The proof adds edges to $G$ as long as no perfect matching appears. Edges do not help the condition fail. Let the edge $e$ join two components of $G - S$. Then two odd components become one even component, an odd and an even component become one odd component, or two even components become one even component. So $\operatorname{odd}(G + e - S) \le \operatorname{odd}(G - S)$ for every $S$.

::: proof
@eq:match-tutte-condition gave the necessity. For the converse, let $G$ satisfy the condition and suppose that $G$ has no perfect matching. The set $S = \emptyset$ gives $\operatorname{odd}(G) = 0$, so $n$ is even. Add edges to $G$, one at a time, as long as the graph has no perfect matching. The result is a graph $G^*$ on the vertices of $G$ with no perfect matching, in which each new edge would create one. By the remark above, $G^*$ also satisfies the condition. Let $S$ be the set of the vertices of $G^*$ that are adjacent to all other vertices.

First suppose that every component of $G^* - S$ is a complete graph. We build a perfect matching of $G^*$, a contradiction. The condition gives at most $\lvert S \rvert$ odd components. Match one vertex of each odd component to its own vertex of $S$; this is possible, since each vertex of $S$ is adjacent to all vertices. The rest of each component has an even number of vertices and is complete, so it has a perfect matching. The vertices of $S$ that are still free form a complete graph. Their number $\lvert S \rvert - \operatorname{odd}(G^* - S)$ is even by @prop:gmat-deficiency-parity, so they also have a perfect matching. @fig:gmat-tutte-proof shows this case.

::: figure fig:gmat-tutte-proof {fig=d3-gmat-tutte-proof width=0.6}
The first case of the proof. The hollow vertices $s_1$ and $s_2$ form $S$, and the components of $G^* - S$ are complete. The thick edges form the perfect matching that the proof builds: $s_1$ takes $x$, $s_2$ takes $a$ from the triangle, and the rest pairs up inside the components.
:::

Now suppose that some component $K$ of $G^* - S$ is not complete. Then $K$ has two vertices at distance 2, so there are $a, b, c \in K$ with $ab$ and $bc$ edges and $ac$ not an edge. Since $b \notin S$, some vertex $d$ is not adjacent to $b$. The vertices $a$ and $c$ are adjacent to $b$, so $d \ne a, c$. By the choice of $G^*$, the graph $G^* + ac$ has a perfect matching $M_1$, and $G^* + bd$ has a perfect matching $M_2$, with $ac \in M_1$ and $bd \in M_2$.

Start at $d$ with its edge of $M_1$, then take edges of $M_2$ and $M_1$ in turn, and stop before the first edge that is not in $G^*$. Each vertex has one edge of $M_1$ and one of $M_2$, so this walk follows a cycle of $M_1 \cup M_2$, and it cannot return to $d$, since the $M_2$-edge of $d$ is $bd$. So it is a path $P$ of $G^*$, and the edge after it is $ac$ or $bd$. If it is $bd$, then $P$ ends at $b$ with an edge of $M_1$, and $C = P + bd$ is a cycle. If it is $ac$, then $P$ ends at a vertex $v \in \{a, c\}$ with an edge of $M_2$, and $C = P + vb + bd$ is a cycle; here $b \notin P$, since $bd$ is the $M_2$-edge of $b$.

In both cases $C$ is a cycle whose edges lie alternately in $M_2$ and outside $M_2$, and $bd$ is its only edge outside $G^*$. Replace the edges of $M_2$ on $C$ by the other edges of $C$. The result is a perfect matching of $G^*$, a contradiction.
:::

The proof gives no fast way to find the matching. @sec:gmat-blossom gives one. Anderson found another short proof, by Hall's theorem (@exr:gmat-anderson).

## Petersen's theorem again

D1 derived Petersen's theorem from Tutte's theorem: a cubic graph without bridges has a perfect matching (@thm:match-petersen). The same count allows two bridges.

::: corollary cor:gmat-petersen-again (Cubic graphs with few bridges) {lean="none: Mathlib has Tutte's theorem, but the count of the edges from odd components in a cubic graph is a long proof"}
Every cubic graph with at most two bridges has a perfect matching.
:::

::: proof
Let $S$ be a set of vertices, and let $K$ be an odd component of $G - S$ with $m_K$ edges to $S$. As in the proof of @thm:match-petersen, $m_K$ is odd. If $m_K = 1$, the one edge is a bridge, and different components give different bridges. So at most two odd components have $m_K = 1$, and the others have $m_K \ge 3$. The vertices of $S$ are ends of at most $3 \lvert S \rvert$ edges, so
$$ 3 \operatorname{odd}(G - S) - 4 \le \sum_K m_K \le 3 \lvert S \rvert . $$
So $\operatorname{odd}(G - S) \le \lvert S \rvert + 4/3$, and $\operatorname{odd}(G - S) \le \lvert S \rvert + 1$. A cubic graph has $3n = 2m$, so $n$ is even, and @prop:gmat-deficiency-parity makes $\operatorname{odd}(G - S) - \lvert S \rvert$ even. So $\operatorname{odd}(G - S) \le \lvert S \rvert$, and @thm:gmat-tutte applies.
:::

Three bridges can block a perfect matching: the graph of @fig:tutte-odd in D1 is cubic and has none.

## Hall's theorem from Tutte's

Tutte's theorem contains Hall's theorem (@thm:hall).

::: proposition prop:gmat-hall-from-tutte (Hall from Tutte)
Let $G$ be bipartite with the sides $X$ and $Y$, and let $\lvert N(T) \rvert \ge \lvert T \rvert$ for every $T \subseteq X$. Then $G$ has a matching that covers $X$.
:::

::: proof
The set $T = X$ gives $\lvert Y \rvert \ge \lvert X \rvert$. Add $\lvert Y \rvert - \lvert X \rvert$ new vertices to $X$, each adjacent to all of $Y$. Hall's condition still holds, since a set with a new vertex has all of $Y$ as its neighbours. So we may assume $\lvert X \rvert = \lvert Y \rvert$. Let $H$ be $G$ with all edges between vertices of $Y$ added, and let $S$ be a set of vertices of $H$.

In $H - S$ the vertices of $Y - S$ lie in one component. Every other component is a single vertex $x \in X - S$ with $N(x) \subseteq S$. Let $T$ be the set of these vertices. Then $N(T) \subseteq S \cap Y$, and Hall's condition gives $\lvert T \rvert \le \lvert S \rvert$. So $\operatorname{odd}(H - S) \le \lvert S \rvert + 1$. Now $H$ has $2 \lvert X \rvert$ vertices, so @prop:gmat-deficiency-parity gives $\operatorname{odd}(H - S) \le \lvert S \rvert$. By @thm:gmat-tutte, $H$ has a perfect matching. No vertex of $X$ is matched inside $X$, so the $\lvert X \rvert$ vertices of $X$ use all of $Y$. So no edge inside $Y$ is used, and the matching lies in $G$.
:::

::: lean prop:gmat-hall-from-tutte
:::

::: check chk:gmat-tutte
1. Show that adding an edge between two odd components of $G - S$ lowers $\operatorname{odd}(G - S)$ by 2.
2. In the proof of @thm:gmat-tutte, why is the edge of $M_1$ at $d$ an edge of $G^*$?
3. Draw a cubic graph with exactly one bridge, and find a perfect matching of it.
:::
