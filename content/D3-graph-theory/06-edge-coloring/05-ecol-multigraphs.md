---
title: Multigraphs
---

In a [[multigraph]] two vertices may be joined by several edges. We allow no loops, since a loop cannot get a color different from itself. An edge coloring is defined as before: edges with a common end get different colors, and parallel edges share both ends. The lower bound $\chi'(G) \ge \Delta(G)$ still holds, and so does Kőnig's theorem, whose proof used only the colors at each vertex. Vizing's theorem fails.

## The Shannon triangle

@fig:ecol-shannon shows three vertices, with two parallel edges between each pair. Each vertex has degree 4, and any two of the six edges share an end. So all six edges need different colors, and $\chi' = 6 = 3\Delta/2$.

::: figure fig:ecol-shannon {fig=d3-ecol-shannon width=0.36}
The Shannon triangle with $\Delta = 4$. Any two of the six edges share an end, so the coloring needs six colors, numbered here 1 to 6.
:::

In general, the Shannon triangle with largest degree $\Delta$ has $\lfloor \Delta/2 \rfloor$, $\lfloor \Delta/2 \rfloor$ and $\lceil \Delta/2 \rceil$ edges between the three pairs. Its degrees are at most $\Delta$, and it has $\lfloor 3\Delta/2 \rfloor$ edges, which pairwise share an end. C. E. Shannon proved in 1949 that no multigraph needs more colors [@shannon1949]. His question came from the coloring of the wires of an electrical network.

::: theorem thm:ecol-shannon (Shannon's theorem) {lean="none: Mathlib has no edge colorings of multigraphs; the proof is long"}
Every multigraph $G$ without loops has $\chi'(G) \le \lfloor 3\Delta(G)/2 \rfloor$.
:::

::: proof
Let $\Delta = \Delta(G)$ and $k = \lfloor 3\Delta/2 \rfloor$. Induction on the number of edges. Let $e = uv$ be an edge. By induction, $G - e$ has an edge coloring with $k$ colors; it has largest degree at most $\Delta$. Write $F(x)$ for the set of colors free at $x$ in this coloring. The vertices $u$ and $v$ have at most $\Delta - 1$ colored edges, and every other vertex at most $\Delta$. So
$$ |F(u)| \ge k - \Delta + 1, \quad |F(v)| \ge k - \Delta + 1, \quad |F(x)| \ge k - \Delta \text{ for all } x . $$ {#eq:ecol-shannon-free}
If a color is free at $u$ and at $v$, give it to $e$. So assume that $F(u) \cap F(v) = \emptyset$. Pick $\alpha \in F(u)$ and $\beta \in F(v)$. The color $\beta$ is not free at $u$, so $u$ has an edge $uw$ of color $\beta$. Then $w \ne v$, since $\beta$ is free at $v$.

First, $F(w) \cap F(u) = \emptyset$. Otherwise give $uw$ a color $\gamma$ free at $u$ and at $w$. Then $\beta$ is free at $u$ and at $v$, and $e$ gets $\beta$.

Second, $F(w) \cap F(v) = \emptyset$. Suppose that $\gamma$ is free at $w$ and at $v$. The color $\alpha$ is not free at $w$ by the first claim, so the $\alpha\gamma$-path $P$ from $w$ exists. Its ends are $w$ and one other vertex. If $u$ is not an end of $P$, then $u$ is not on $P$, since $\alpha$ is free at $u$. Swap $\alpha$ and $\gamma$ on $P$. Then $\alpha$ is free at $w$ and still at $u$. Give $uw$ the color $\alpha$. Now $\beta$ is free at $u$, and still at $v$, since $P$ has no edge of color $\beta$. Give $e$ the color $\beta$. If $u$ is the other end of $P$, then $v$ is not on $P$, since $v$ is not an end and $\gamma$ is free at $v$. So the $\alpha\gamma$-path from $v$ is a different path, and it does not end at $u$. Swap $\alpha$ and $\gamma$ on it. Then $\alpha$ is free at $u$ and at $v$, and $e$ gets $\alpha$.

So $F(u)$, $F(v)$ and $F(w)$ are disjoint subsets of the $k$ colors, and by @eq:ecol-shannon-free
$$ 3k - 3\Delta + 2 \le |F(u)| + |F(v)| + |F(w)| \le k . $$
This gives $2k \le 3\Delta - 2$. But $k = \lfloor 3\Delta/2 \rfloor \ge (3\Delta - 1)/2$, so $2k \ge 3\Delta - 1$. This contradiction shows that one of the cases above applies, and $e$ gets a color.
:::

## Vizing's bound for multigraphs

The [multiplicity]{.idx} $\mu(G)$ of a multigraph is the largest number of edges that join two vertices. Vizing proved a second bound in the same paper of 1964 [@vizing1964]. Its proof uses fans as in @sec:ecol-vizing, with care for the parallel edges.

::: theorem thm:ecol-vizing-multigraph (Vizing's theorem for multigraphs) {lean="none: Mathlib has no edge colorings of multigraphs; the proof is long"}
Every multigraph $G$ without loops has $\chi'(G) \le \Delta(G) + \mu(G)$.
:::

For a simple graph, $\mu = 1$ and the bound is @thm:ecol-vizing. The Shannon triangle with even $\Delta$ has $\mu = \Delta/2$, and both bounds give $3\Delta/2$, which is exact. The two bounds do not compare: Vizing's bound is better when $\mu$ is small, and Shannon's when $\mu$ is large. Both are best possible.

::: check chk:ecol-multigraphs
1. Draw the Shannon triangle with $\Delta = 5$ and color its edges with seven colors.
2. A multigraph has $\Delta = 6$ and $\mu = 2$. Which of the two bounds is better?
3. Why does Kőnig's proof of @thm:ecol-konig work for bipartite multigraphs, while the fan of @def:ecol-fan needs a simple graph?
:::
