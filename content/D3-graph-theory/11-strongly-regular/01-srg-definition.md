---
title: Strongly regular graphs
---

A regular graph has the same number of neighbours at each vertex. A strongly regular graph asks for more: the same number of common neighbours at each pair of vertices of one kind.

::: definition def:srg-strongly-regular (Strongly regular graph)
Let $G$ be a graph with $n$ vertices that is neither complete nor without edges. $G$ is a **strongly regular graph** with the parameters $(n, k, a, c)$ if:

1. every vertex has degree $k$;
2. every two adjacent vertices have exactly $a$ common neighbours;
3. every two distinct nonadjacent vertices have exactly $c$ common neighbours.
:::

::: lean def:srg-strongly-regular
:::

We exclude $K_n$ and its complement, because one of $a$ and $c$ has no meaning for them.

## Examples

The cycle $C_5$ is strongly regular with the parameters $(5, 2, 0, 1)$. Two adjacent vertices have no common neighbour, and two nonadjacent vertices have the vertex between them.

The vertices of the Petersen graph are the 2-subsets of $\{1, \dots, 5\}$, and disjoint subsets are adjacent (@def:graph-petersen). Two disjoint subsets $A$ and $B$ cover four of the five elements, so no 2-subset is disjoint from both. Two subsets $A$ and $B$ with one common element cover three elements, and the other two elements form the only 2-subset disjoint from both. So the Petersen graph has the parameters $(10, 3, 0, 1)$.

The **rook's graph** of the $m \times m$ board has the $m^2$ squares as its vertices, and two squares are adjacent when they lie in one row or in one column. So a rook moves along the edges. Each square has $2(m - 1)$ neighbours. Two squares in one row have the other $m - 2$ squares of the row as their common neighbours. The squares $(i, j)$ and $(i', j')$ with $i \ne i'$ and $j \ne j'$ have the two common neighbours $(i, j')$ and $(i', j)$. So the parameters are $(m^2, 2(m - 1), m - 2, 2)$.

The **triangular graph** $T(m)$ for $m \ge 4$ is the line graph of $K_m$ (@def:ecol-line-graph). Its vertices are the 2-subsets of $\{1, \dots, m\}$, and two subsets are adjacent when they meet. The subset $\{i, j\}$ meets $2(m - 2)$ others. The adjacent vertices $\{i, j\}$ and $\{i, l\}$ have the common neighbours $\{j, l\}$ and $\{i, x\}$ for the $m - 3$ elements $x \notin \{i, j, l\}$. Disjoint subsets $\{i, j\}$ and $\{l, x\}$ have the four common neighbours $\{i, l\}$, $\{i, x\}$, $\{j, l\}$ and $\{j, x\}$. So $T(m)$ has the parameters $(m(m - 1)/2, 2(m - 2), m - 2, 4)$. Two subsets meet in $T(5)$ exactly when they are not adjacent in the Petersen graph, so $T(5)$ is the complement of the Petersen graph. @fig:srg-examples shows three of these graphs.

::: figure fig:srg-examples {fig=d3-srg-examples width=0.9}
Three strongly regular graphs and their parameters. Left: the cycle $C_5$, $(5, 2, 0, 1)$. Middle: the rook's graph of the $3 \times 3$ board, $(9, 4, 1, 2)$. Right: the triangular graph $T(5)$, $(10, 6, 3, 4)$, with the vertex $ij$ for the subset $\{i, j\}$.
:::

The Clebsch graph has the 16 binary words of length 4 as its vertices, and two words are adjacent when they differ in one place or in all four places. It has the parameters $(16, 5, 0, 2)$ (@exr:srg-clebsch). Two families are strongly regular in a degenerate way. A disjoint union of two or more copies of $K_r$ with $r \ge 2$ has $c = 0$, and its complement, a complete multipartite graph, has $c = k$ (@exr:srg-disconnected).

## The complement and the parameter relation

::: proposition prop:srg-complement (The complement)
The complement of a strongly regular graph with the parameters $(n, k, a, c)$ is strongly regular with the parameters $(n, n - k - 1, n - 2k + c - 2, n - 2k + a)$.
:::

::: proof
The complement $\bar G$ is $(n - k - 1)$-regular, and it is neither complete nor without edges. Let $u$ and $v$ be distinct. A common neighbour of $u$ and $v$ in $\bar G$ is a vertex other than $u$ and $v$ outside $N(u) \cup N(v)$. If $u$ and $v$ are adjacent in $\bar G$, then $N(u) \cup N(v)$ has $2k - c$ elements, none of them $u$ or $v$, and $n - 2 - (2k - c)$ vertices remain. If $u$ and $v$ are adjacent in $G$, then $N(u) \cup N(v)$ has $2k - a$ elements, two of them $u$ and $v$, and $n - 2 - (2k - a - 2)$ vertices remain.
:::

::: lean prop:srg-complement
:::

The Petersen graph gives $(10, 6, 3, 4)$, the parameters of $T(5)$, as it must. The four parameters are not independent.

::: theorem thm:srg-parameter-relation (The parameter relation)
A strongly regular graph with the parameters $(n, k, a, c)$ satisfies
$$ k(k - a - 1) = (n - k - 1)c . $$ {#eq:srg-relation}
:::

::: proof
Fix a vertex $v$. Let $N$ be the set of its $k$ neighbours and $M$ the set of the $n - k - 1$ other vertices that are not adjacent to $v$. We count the edges between $N$ and $M$ in two ways (@fig:srg-double-count). A vertex $w \in N$ has $k$ neighbours: $v$, then $a$ vertices in $N$, since these are the common neighbours of $v$ and $w$, and the other $k - a - 1$ in $M$. A vertex $x \in M$ has exactly $c$ neighbours in $N$, the common neighbours of $v$ and $x$. So the number of edges is $k(k - a - 1) = (n - k - 1)c$.
:::

::: lean thm:srg-parameter-relation
:::

::: figure fig:srg-double-count {fig=d3-srg-double-count width=0.55}
The double count of @thm:srg-parameter-relation for the Petersen graph. Each of the $k = 3$ neighbours of $v$ has $k - a - 1 = 2$ edges down to the six other vertices, and each of these has $c = 1$ edge up. So $3 \cdot 2 = 6 \cdot 1$.
:::

So $n = 1 + k + k(k - a - 1)/c$ when $c > 0$, and three parameters fix the fourth.

## A test

The function `Parameters` in `examples/D3/srg` tests whether a graph is strongly regular. It counts the common neighbours of each pair of vertices and keeps the first count of each kind:

```go file=examples/D3/srg/srg.go region=parameters
for u := 0; u < n; u++ {
    if g.Degree(u) != p.K {
        return p, false
    }
    for v := u + 1; v < n; v++ {
        common := 0
        for w := 0; w < n; w++ {
            common += m[u][w] * m[v][w]
        }
        x := &p.C // the slot for this pair: a if u and v are adjacent, c if not
        if m[u][v] == 1 {
            x = &p.A
        }
        if *x >= 0 && *x != common {
            return p, false
        }
        *x = common
    }
}
```

This takes time proportional to $n^3$. The tests run it on the examples of this section, and on their complements against @prop:srg-complement.

::: check chk:srg-definition
1. Is $K_{3,3}$ strongly regular? If so, find its parameters.
2. Find the parameters of the complement of $C_5$. Which graph is it?
3. A strongly regular graph has $k = 4$, $a = 1$ and $c = 2$. Find $n$.
:::
