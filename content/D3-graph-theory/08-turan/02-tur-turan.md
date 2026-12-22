---
title: Turán's theorem
---

Mantel's extremal graph has two parts. To avoid $K_{r+1}$, we take $r$ parts.

## The Turán graph

::: definition def:tur-complete-multipartite (Complete multipartite graph)
A graph is a **complete multipartite graph** if its vertex set has a partition into independent sets, the parts, such that any two vertices in different parts are adjacent. With $r$ parts it is a [complete $r$-partite graph]{.idx}, and with the part sizes $n_1, \dots, n_r$ we write it $K_{n_1, \dots, n_r}$.
:::

::: lean def:tur-complete-multipartite
:::

::: definition def:tur-turan-graph (Turán graph)
Let $n \ge 0$ and $r \ge 1$. The **Turán graph** $T_r(n)$ is the complete $r$-partite graph on $n$ vertices whose part sizes differ by at most 1. Its number of edges is $t_r(n)$.
:::

::: lean def:tur-turan-graph
:::

Write $n = qr + s$ with $0 \le s < r$. Then $T_r(n)$ has $s$ parts of size $q + 1$ and $r - s$ parts of size $q$. If $n < r$, some parts are empty and $T_r(n) = K_n$. @fig:tur-turan-graph shows three Turán graphs on ten vertices. The graph $T_2(n)$ is Mantel's graph $K_{\lfloor n/2 \rfloor, \lceil n/2 \rceil}$.

::: figure fig:tur-turan-graph {fig=d3-tur-turan-graph width=1.0}
The Turán graphs on ten vertices with two, three and four parts. More parts give more edges: $t_2(10) = 25$, $t_3(10) = 33$ and $t_4(10) = 37$.
:::

::: proposition prop:tur-edge-count (The Turán graph)
1. $T_r(n)$ has no $K_{r+1}$.
2. $t_r(n) = \binom{n}{2} - s \binom{q+1}{2} - (r - s) \binom{q}{2}$, and $t_r(n) \le \left(1 - \frac{1}{r}\right) \frac{n^2}{2}$, with equality when $r$ divides $n$.
3. Among the complete $r$-partite graphs on $n$ vertices, with empty parts allowed, $T_r(n)$ has the most edges, and every other one has fewer.
:::

::: proof
1. A clique has at most one vertex in each part, since a part is independent. So it has at most $r$ vertices.

2. The edges are the pairs of vertices that do not lie in one part, which gives the formula. With part sizes $n_1, \dots, n_r$, the edge count is $\frac{1}{2}\big(n^2 - \sum_i n_i^2\big)$. By Cauchy-Schwarz, $\sum_i n_i^2 \ge n^2/r$, with equality when all $n_i = n/r$.

3. Let two parts have sizes $a \ge b + 2$. Move one vertex from the part of size $a$ to the part of size $b$. The vertex loses $b$ neighbours and gains $a - 1$, so the edge count grows by $a - 1 - b \ge 1$. So a complete $r$-partite graph with the most edges has part sizes that differ by at most 1. These sizes are determined by $n$ and $r$, so the graph is $T_r(n)$.
:::

::: lean prop:tur-edge-count
:::

## Turán's theorem

::: theorem thm:tur-turan (Turán's theorem)
Let $r \ge 1$. A graph on $n$ vertices with no $K_{r+1}$ has at most $t_r(n)$ edges. So $\operatorname{ex}(n, K_{r+1}) = t_r(n) \le \left(1 - \frac{1}{r}\right) \frac{n^2}{2}$.
:::

::: lean thm:tur-turan
:::

For $r = 2$ this is Mantel's theorem, since $t_2(n) = \lfloor n^2/4 \rfloor$.

::: proof
Induction on $n$. If $n \le r$, then $t_r(n) = \binom{n}{2}$ and there is nothing to prove. Let $n > r$, and let $G$ have no $K_{r+1}$ and the largest number of edges among such graphs on $n$ vertices. Then $G$ contains a $K_r$. Indeed, $G$ is not complete. If we add a missing edge, we get a $K_{r+1}$, which must contain the new edge. Its other $r - 1$ vertices with one end of the new edge form a $K_r$ in $G$.

Let $A$ be the vertex set of a $K_r$ in $G$. A vertex outside $A$ has at most $r - 1$ neighbours in $A$, or it would form a $K_{r+1}$ with $A$. The graph $G - A$ has $n - r$ vertices and no $K_{r+1}$. So
$$ e(G) \le \binom{r}{2} + (n - r)(r - 1) + t_r(n - r) . $$
Now remove one vertex from each part of $T_r(n)$. The removed vertices form a $K_r$, each other vertex is adjacent to $r - 1$ of them, and what is left is $T_r(n - r)$. So the right side equals $t_r(n)$.
:::

The proof shows that an extremal graph contains a $K_r$ whose vertices are joined to the rest as in $T_r(n)$. With more care it shows that $T_r(n)$ is the only extremal graph (@exr:tur-turan-unique). A second proof gives the uniqueness at once.

## Zykov symmetrization

::: definition def:tur-symmetrization (Zykov symmetrization)
Let $u$ and $v$ be two vertices of a graph $G$ that are not adjacent. The **Zykov symmetrization** of $u$ to $v$ removes all edges at $u$, and joins $u$ to every neighbour of $v$. Then $u$ and $v$ have the same neighbours.
:::

::: lean def:tur-symmetrization
:::

@fig:tur-symmetrization shows one step. Two facts make it useful. First, the step changes the number of edges by $\deg v - \deg u$, since $u$ is not a neighbour of $v$. Second, it creates no new clique. A clique of the new graph that contains $u$ does not contain $v$, since $u$ and $v$ are not adjacent. Put $v$ in place of $u$, and we get a clique of $G$ of the same size.

::: figure fig:tur-symmetrization {fig=d3-tur-symmetrization width=0.75}
One step of Zykov symmetrization. (a) The vertices $u$ and $v$ are not adjacent, and $\deg u = 1 < 3 = \deg v$. (b) The vertex $u$ drops its edge to $d$ and becomes a copy of $v$. The graph still has no triangle, and it has two more edges.
:::

::: theorem thm:tur-turan-unique (The extremal graph is unique)
Let $r \ge 1$. Every graph on $n$ vertices with no $K_{r+1}$ and $t_r(n)$ edges is isomorphic to $T_r(n)$.
:::

::: proof
Let $G$ have no $K_{r+1}$ and the most edges among such graphs on $n$ vertices. By @thm:tur-turan, every graph of the statement is such a graph. We show that "equal or not adjacent" is an equivalence relation on its vertices. It is reflexive and symmetric. Suppose that it is not transitive. Then there are vertices $x$, $y$, $z$ with $y$ adjacent to neither $x$ nor $z$, but $x$ adjacent to $z$.

If $\deg y < \deg x$, the symmetrization of $y$ to $x$ gives a graph with no $K_{r+1}$ and more edges, which is impossible. In the same way $\deg y \ge \deg z$. Now symmetrize $x$ to $y$, and then $z$ to $y$. The first step removes the edge $xz$, so the second step removes $\deg z - 1$ edges. The edge count changes by
$$ (\deg y - \deg x) + (\deg y - \deg z + 1) \ge 1 , $$
again a contradiction.

So the classes of the relation are independent sets, and any two vertices in different classes are adjacent: $G$ is complete multipartite. It has no $K_{r+1}$, so it has at most $r$ parts. By @prop:tur-edge-count it is $T_r(n)$. This proves Turán's theorem again, and it shows that every graph with no $K_{r+1}$ and $t_r(n)$ edges is $T_r(n)$.
:::

::: lean thm:tur-turan-unique
:::

The proof is an algorithm, if we run the steps on any graph with no $K_{r+1}$. Each step adds at least one edge, so the loop stops after at most $\binom{n}{2}$ steps.

::: algorithm alg:tur-symmetrization (Zykov symmetrization)
Input: a graph $G$ on $n$ vertices with no $K_{r+1}$.

1. while there are $x, y, z$ with $x z \in E$ and $x y, y z \notin E$: if $\deg y < \deg x$, symmetrize $y$ to $x$; else if $\deg y < \deg z$, symmetrize $y$ to $z$; else symmetrize $x$ to $y$ and $z$ to $y$
2. now $G$ is complete multipartite with at most $r$ parts; while it has fewer than $r$ parts and a part with two vertices, move a vertex to a new part
3. while two parts have sizes $a \ge b + 2$, move a vertex from the larger part to the smaller
4. return $G$, which is $T_r(n)$
:::

In `examples/D3/extremal` the function `Symmetrize` runs this algorithm. Its main loop is step 1:

```go file=examples/D3/extremal/extremal.go region=symmetrize
for {
    x, y, z := triple(adj) // y is adjacent to neither x nor z, and x is adjacent to z
    if y < 0 {
        break
    }
    switch {
    case deg[y] < deg[x]:
        clone(y, x)
    case deg[y] < deg[z]:
        clone(y, z)
    default:
        clone(x, y)
        clone(z, y)
    }
    steps = append(steps, m)
}
```

The test starts from random graphs with no $K_{r+1}$ for $n \le 11$ and $r \le 4$. It checks that each step adds an edge and that the result is $T_r(n)$, so it checks Turán's theorem on each graph.

::: check chk:tur-turan
1. Compute $t_3(7)$ and $t_4(7)$ from the formula.
2. Show that $t_r(n) - t_r(n-1) = n - \lceil n/r \rceil$.
3. Why can the symmetrization of $u$ to $v$ not be used when $u$ and $v$ are adjacent?
:::
