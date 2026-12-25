---
title: Mantel's theorem
---

A graph with no triangle can still have many edges: the complete bipartite graph $K_{a,b}$ has no odd cycle at all, and it has $ab$ edges. This section shows that no graph with no triangle does better than the best $K_{a,b}$.

## Extremal numbers

::: definition def:tur-extremal-number (Extremal number)
Let $H$ be a graph. A graph $G$ is [$H$-free]{.idx} if no subgraph of $G$ is isomorphic to $H$. The **extremal number** $\operatorname{ex}(n, H)$ is the largest number of edges of an $H$-free graph on $n$ vertices. An $H$-free graph on $n$ vertices with $\operatorname{ex}(n, H)$ edges is an [extremal graph]{.idx} for $H$.
:::

::: lean def:tur-extremal-number
:::

Here "subgraph" does not mean induced subgraph. A graph contains $C_4$ if it has four vertices $a, b, c, d$ with the edges $ab$, $bc$, $cd$, $da$, whether or not $ac$ and $bd$ are edges too. Every graph on $n$ vertices has at most $\binom{n}{2}$ edges, so $\operatorname{ex}(n, H) \le \binom{n}{2}$, with equality when $H$ has more than $n$ vertices.

## Three proofs

::: theorem thm:tur-mantel (Mantel's theorem)
A graph on $n$ vertices with no triangle has at most $\lfloor n^2/4 \rfloor$ edges. The only graph with no triangle and $\lfloor n^2/4 \rfloor$ edges is $K_{\lfloor n/2 \rfloor, \lceil n/2 \rceil}$. So $\operatorname{ex}(n, K_3) = \lfloor n^2/4 \rfloor$.
:::

::: lean thm:tur-mantel
:::

The first proof looks at the two ends of one edge. If $uv$ is an edge of a graph with no triangle, then no vertex is adjacent to both $u$ and $v$, as @fig:tur-mantel shows. So the neighbourhoods $N(u)$ and $N(v)$ are disjoint, and $\deg u + \deg v \le n$.

::: figure fig:tur-mantel {fig=d3-tur-mantel width=0.62}
An edge $uv$ in a graph with no triangle. The neighbourhoods of $u$ and $v$ are disjoint sets of vertices, so $\deg u + \deg v \le n$. Here $\deg u + \deg v = 4 + 5 = 9$ and $n = 10$.
:::

::: proof
**First proof, by induction on $n$.** For $n \le 2$ the bound holds. Let $n \ge 3$, and let $G$ have no triangle. If $G$ has no edge, there is nothing to prove. Otherwise take an edge $uv$. The graph $G - u - v$ has no triangle and $n - 2$ vertices, so it has at most $(n-2)^2/4$ edges. The edges at $u$ or $v$ number $\deg u + \deg v - 1 \le n - 1$. So
$$ e(G) \le \frac{(n-2)^2}{4} + n - 1 = \frac{n^2}{4} . $$
Since $e(G)$ is an integer, $e(G) \le \lfloor n^2/4 \rfloor$.

**Second proof, by the largest independent set.** Let $A$ be an independent set of $G$ of the largest size $\alpha$, and let $B$ be the set of the other $n - \alpha$ vertices. For each vertex $v$, the set $N(v)$ is independent, since an edge inside $N(v)$ would close a triangle with $v$. So $\deg v \le \alpha$. No edge has both ends in $A$, so each edge has an end in $B$, and
$$ e(G) \le \sum_{v \in B} \deg v \le (n - \alpha)\, \alpha \le \frac{n^2}{4} . $$ {#eq:tur-mantel-chain}
The last step is $(n - 2\alpha)^2 \ge 0$.

Now let $e(G) = \lfloor n^2/4 \rfloor$. Then $(n - \alpha) \alpha = \lfloor n^2/4 \rfloor$, so $\alpha$ is $\lfloor n/2 \rfloor$ or $\lceil n/2 \rceil$. The first inequality of @eq:tur-mantel-chain is an equality, so no edge has both ends in $B$. The second is an equality, so each vertex of $B$ has degree $\alpha$ and is adjacent to all of $A$. So $G$ is the complete bipartite graph with the sides $A$ and $B$.
:::

The third proof counts the edges at both ends of every edge. Each vertex $v$ is an end of $\deg v$ edges, so
$$ \sum_{uv \in E} (\deg u + \deg v) = \sum_{v} (\deg v)^2 . $$ {#eq:tur-square-sum}
By the Cauchy-Schwarz inequality for the vectors $(\deg v)_v$ and $(1, \dots, 1)$, and by the handshake lemma (@thm:handshake),
$$ \sum_v (\deg v)^2 \ge \frac{1}{n} \Big( \sum_v \deg v \Big)^2 = \frac{4 e(G)^2}{n} . $$ {#eq:tur-cs-degrees}
In a graph with no triangle each term on the left of @eq:tur-square-sum is at most $n$, so $4e(G)^2/n \le n \, e(G)$, and $e(G) \le n^2/4$. The same count gives more when the graph has triangles.

## Triangles above the bound

::: proposition prop:tur-triangle-count (Many edges give many triangles) {lean="none: a long counting argument over the edges"}
A graph $G$ with $n$ vertices and $m$ edges has at least $\dfrac{m (4m - n^2)}{3n}$ triangles.
:::

::: proof
For an edge $uv$, the sets $N(u)$ and $N(v)$ lie in a set of $n$ vertices, so they share at least $\deg u + \deg v - n$ vertices. Each common neighbour $w$ gives the triangle $uvw$. Sum over the edges. Each triangle is counted once for each of its three edges, so by @eq:tur-square-sum and @eq:tur-cs-degrees the number $T$ of triangles satisfies
$$ 3T \ge \sum_{uv \in E} (\deg u + \deg v - n) = \sum_v (\deg v)^2 - mn \ge \frac{4m^2}{n} - mn . $$
:::

For even $n$ and $m = n^2/4 + 1$ the bound gives more than $n/3$ triangles. So one edge above Mantel's bound forces many triangles, not one. The truth is $n/2$: Rademacher proved that a graph with $\lfloor n^2/4 \rfloor + 1$ edges has at least $\lfloor n/2 \rfloor$ triangles, and $K_{\lfloor n/2 \rfloor, \lceil n/2 \rceil}$ with one more edge shows this is sharp (@exr:tur-triangle-count).

::: check chk:tur-mantel
1. Find $\operatorname{ex}(5, K_3)$ and the extremal graph.
2. Where does the second proof use that $G$ has no triangle?
3. A graph has 6 vertices and 10 edges. Show that it has at least three triangles.
:::
