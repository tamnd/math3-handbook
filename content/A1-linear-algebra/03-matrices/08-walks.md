---
title: Walks in a graph
---

A matrix product counts. The entry $\sum_k a_{ik}b_{kj}$ adds up, over all middle points $k$, the products of two numbers. When the numbers count ways to go from $i$ to $k$ and from $k$ to $j$, the sum counts the ways to go from $i$ to $j$. This section uses the idea on a network.

## The adjacency matrix

A [graph]{.idx} is a finite set of points, the [vertices]{.idx}, with some pairs of distinct vertices joined by [edges]{.idx}. Think of towns joined by roads, or of people joined by friendships. We number the vertices $1, \dots, n$.

::: definition def:adjacency-matrix (Adjacency matrix)
Let a graph have the vertices $1, \dots, n$. Its **adjacency matrix** is the $n \times n$ matrix $A$ with $a_{ij} = 1$ if the vertices $i$ and $j$ are joined by an edge, and $a_{ij} = 0$ if not.
:::

::: lean def:adjacency-matrix
:::

An edge joins $i$ to $j$ and also $j$ to $i$, so $A$ is symmetric. No vertex is joined to itself, so the diagonal of $A$ is zero. Row $i$ of $A$ has a 1 for each neighbour of $i$, and the sum of row $i$ is the number of edges at $i$, the [degree]{.idx} of $i$.

A [walk]{.idx} of length $k$ from $i$ to $j$ is a list of vertices $i = v_0, v_1, \dots, v_k = j$ in which each two neighbours $v_{t-1}$ and $v_t$ are joined by an edge. A walk may come back to a vertex and may use an edge more than once. For example, $1, 2, 1, 3$ is a walk of length 3 when the edges $1$-$2$ and $1$-$3$ exist.

## Powers count walks

::: theorem thm:walks (Walks and powers)
Let $A$ be the adjacency matrix of a graph, and let $k \ge 1$. The entry $(i, j)$ of $A^k$ is the number of walks of length $k$ from vertex $i$ to vertex $j$.
:::

::: proof
By induction on $k$. For $k = 1$, a walk of length 1 from $i$ to $j$ is one edge, and there is one such walk if $a_{ij} = 1$ and none if $a_{ij} = 0$. Suppose the claim holds for $k$. A walk of length $k + 1$ from $i$ to $j$ is a walk of length $k$ from $i$ to some vertex $l$, followed by an edge from $l$ to $j$. For a fixed last stop $l$, the number of such walks is $(A^k)_{il} \cdot a_{lj}$: the number of walks to $l$ if $l$ is joined to $j$, and 0 if not. The walks with different $l$ are different, so the total is
$$ \sum_{l=1}^{n} (A^k)_{il}\, a_{lj} = (A^k A)_{ij} = (A^{k+1})_{ij} , $$
by @eq:product-entry.
:::

::: lean thm:walks
:::

::: example ex:graph-walks (Walks in a small graph)
Take four vertices with the edges $1$-$2$, $2$-$3$, $3$-$4$, $4$-$1$ and $1$-$3$: a square with one diagonal. Then
$$ A = \begin{bmatrix} 0 & 1 & 1 & 1 \\ 1 & 0 & 1 & 0 \\ 1 & 1 & 0 & 1 \\ 1 & 0 & 1 & 0 \end{bmatrix}, \quad A^2 = \begin{bmatrix} 3 & 1 & 2 & 1 \\ 1 & 2 & 1 & 2 \\ 2 & 1 & 3 & 1 \\ 1 & 2 & 1 & 2 \end{bmatrix}, \quad A^3 = \begin{bmatrix} 4 & 5 & 5 & 5 \\ 5 & 2 & 5 & 2 \\ 5 & 5 & 4 & 5 \\ 5 & 2 & 5 & 2 \end{bmatrix}. $$
The entry $(A^2)_{11} = 3$ counts the walks $1, l, 1$ for the three neighbours $l = 2, 3, 4$ of vertex 1. The entry $(A^3)_{24} = 2$ counts the walks $2, 1, 3, 4$ and $2, 3, 1, 4$. The entry $(A^2)_{24} = 2$ says that the vertices 2 and 4 have two common neighbours, 1 and 3.
:::

@fig:graph-walks draws the walks that one entry of $A^3$ counts.

::: figure fig:graph-walks {fig=a1-graph-walks width=1.0}
Walks and powers of the adjacency matrix for the graph of @ex:graph-walks. (a) The graph, with the two walks of length 3 from vertex 2 to vertex 4 drawn in colour. (b) The matrix $A^3$, with the entry $(2, 4)$ tinted. (c) The walks of length 3 from vertex 1 back to itself, two for each of the two triangles, which give $(A^3)_{11} = 4$.
:::

## What the counts tell

The diagonal of $A^2$ holds the degrees, since a walk $i, l, i$ goes out and back along one edge. A walk of length 3 from $i$ back to $i$ runs around a triangle, in one of two directions. Each triangle has three corners, so the sum of the diagonal of $A^3$ counts each triangle six times. For the graph of @ex:graph-walks, $4 + 2 + 4 + 2 = 12$, and $12 / 6 = 2$ triangles, $1, 2, 3$ and $1, 3, 4$.

Two vertices $i$ and $j$ are connected by a walk exactly when the entry $(i, j)$ of $A + A^2 + \dots + A^{n-1}$ is positive. A shortest walk never visits a vertex twice, so it has length at most $n - 1$. The [distance]{.idx} from $i$ to $j$ is the least $k$ with $(A^k)_{ij} > 0$.

The same products count in a [directed graph]{.idx}, where each edge has a direction, as a one-way street or a link from one web page to another. Then $a_{ij} = 1$ when there is an edge from $i$ to $j$, the matrix need not be symmetric, and the proof of @thm:walks is unchanged. Chapter 9 replaces the 1s by probabilities, and the powers of the matrix then give the probabilities of a random walk.

::: pitfall pit:walk-not-path
A walk is not a path: it may repeat vertices and edges. $(A^k)_{ij}$ counts all walks, and the number of paths, with no vertex repeated, is in general smaller. For the graph of @ex:graph-walks, $(A^3)_{11} = 4$, but no path of length 3 starts and ends at vertex 1.
:::

::: check chk:walks
1. Write the adjacency matrix of the path $1$-$2$-$3$, and compute $A^2$. What does $(A^2)_{13}$ count?
2. For the graph of @ex:graph-walks, list the five walks of length 3 from vertex 1 to vertex 2.
3. Why is $A^k$ symmetric for each $k$ when $A$ is the adjacency matrix of a graph?
:::
