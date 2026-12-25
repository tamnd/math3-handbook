---
title: Graphs in a computer
---

The algorithms of the next five chapters read a graph, look at the neighbours of a vertex, and ask whether two vertices are adjacent. This section gives two ways to store a graph and compares their costs. It then gives the graph type that the programs of Chapters 9 to 14 share.

## Lists and tables

We number the vertices $0, 1, \dots, n - 1$, as a program does. The first way to store the graph keeps, for each vertex, the list of its neighbours.

::: definition def:adjacency-list (Adjacency lists)
The **adjacency list** of a vertex $v$ is a list of the neighbours of $v$ in some order. A graph is stored by its adjacency lists when there is one such list for each vertex.
:::

::: lean def:adjacency-list
:::

Each edge $uv$ appears twice, once in the list of $u$ and once in the list of $v$. By @thm:handshake, the lists hold $\sum_v \deg v = 2m$ entries together. The second way is a table with $n$ rows and $n$ columns, with a 1 in row $u$ and column $v$ when $uv$ is an edge and a 0 when it is not. We call it the [adjacency table]{.idx}. The table is symmetric, since $uv$ and $vu$ are the same edge, and its diagonal is 0, since there are no loops. The sum of row $v$ is $\deg v$. @fig:adjacency shows both ways for the graph of @ex:graph-small.

::: figure fig:adjacency {fig=d1-adjacency width=1.0}
Left: the graph with the vertices 1 to 5 and the edges $12$, $13$, $23$, $34$, $45$. Middle: its adjacency lists. Right: its adjacency table, with a tinted cell for each 1. The row sums $2, 2, 3, 2, 1$ are the degrees and the lengths of the lists.
:::

The two ways cost different amounts of memory and time. The table below counts the steps for a graph with $n$ vertices and $m$ edges.

| Task | Adjacency lists | Adjacency table |
|---|---|---|
| memory | $n + 2m$ | $n^2$ |
| is $uv$ an edge? | up to $\deg u$ steps | 1 step |
| list the neighbours of $v$ | $\deg v$ steps | $n$ steps |
| visit all edges | $n + 2m$ steps | $n^2$ steps |

The graphs that we meet in practice are often [sparse]{.idx}: $m$ is much smaller than $n^2$. A road map of a country with a million crossings has about two or three million roads, because few roads meet at a crossing. Its lists hold a few million entries, and its table would hold $10^{12}$. The algorithms of Chapters 10 to 12 visit each vertex and each edge a fixed number of times, so with lists they take time in proportion to $n + m$. The table is better for a [dense]{.idx} graph, with $m$ near $\binom{n}{2}$, and for a program that asks many questions "is $uv$ an edge?".

## The graph type

The programs of Chapters 9 to 14 share one graph type, in `examples/D1/graphs`. It stores the adjacency lists and the number of edges. The function `AddEdge` refuses a loop, an edge that is already there, and a vertex that does not exist, so a `Graph` is always a simple graph.

```go file=examples/D1/graphs/graphs.go region=type
// Graph is a simple graph: no loops and no multiple edges.
type Graph struct {
    adj [][]int // adj[v] lists the neighbours of v
    m   int     // the number of edges
}

// New returns the graph with the vertices 0, ..., n-1 and no edges.
func New(n int) *Graph {
    return &Graph{adj: make([][]int, n)}
}

// AddEdge adds the edge {u, v}. It refuses a loop, an edge that is already
// there and a vertex that does not exist, so the graph stays simple.
func (g *Graph) AddEdge(u, v int) error {
    switch {
    case u < 0 || v < 0 || u >= len(g.adj) || v >= len(g.adj):
        return fmt.Errorf("edge %d %d: no such vertex", u, v)
    case u == v:
        return fmt.Errorf("edge %d %d: a loop", u, v)
    case g.HasEdge(u, v):
        return fmt.Errorf("edge %d %d: already there", u, v)
    }
    g.adj[u] = append(g.adj[u], v) // the edge goes in both lists
    g.adj[v] = append(g.adj[v], u)
    g.m++
    return nil
}

```

The test for an edge that is already there takes up to $\deg u$ steps, which is fast enough for the graphs of this book. A graph comes from a text file in a plain format. The first line gives $n$, and each later line gives one edge as two numbers. A line that starts with `#` is a comment. The path $0, 1, 2$ is the file with the three lines `3`, `0 1` and `1 2`.

::: algorithm alg:graph-type (Read a graph)
1. read the first line that is not empty and not a comment; it gives $n$
2. make $n$ empty adjacency lists
3. for each later line that is not empty and not a comment:
4. $\quad$ read two numbers $u$ and $v$
5. $\quad$ if $u$ or $v$ is not in $\{0, \dots, n - 1\}$, or $u = v$, or $uv$ is already an edge, stop with an error
6. $\quad$ add $v$ to the list of $u$ and $u$ to the list of $v$
:::

::: lean alg:graph-type
:::

The function `Read` follows these steps. The package also builds the graphs of @sec:special-graphs, the complement, induced subgraphs and the adjacency table, and `String` writes a graph in the text format.

::: pitfall pit:graph-zero-based (Vertex numbers start at 0)
The text of this book names vertices $1, \dots, n$, and the programs name them $0, \dots, n - 1$. When you type a graph of the book into a file, subtract 1 from each name. A file that uses the name $n$ gives the error "no such vertex".
:::

::: check chk:graph-adjacency
1. Write the adjacency lists and the adjacency table of the cycle $C_4$ with the vertices $1, 2, 3, 4$ in this order.
2. A graph has 1000 vertices and 3000 edges. How many entries do its adjacency lists hold together, and how many cells does its adjacency table have?
3. How can you read the number of edges from the adjacency table?
:::

## Powers of the table {#sec:graph-walks-link link=A1}

This section uses matrices from A1. The adjacency table of a graph is its [[adjacency-matrix]] $A$, and the [[matrix-product]] of $A$ with itself counts in the graph. The entry $(u, v)$ of $A^2$ is
$$ (A^2)_{uv} = \sum_{w} a_{uw} a_{wv} , $$
and the term for $w$ is 1 when $w$ is adjacent to both $u$ and $v$, and 0 otherwise. So $(A^2)_{uv}$ is the number of common neighbours of $u$ and $v$. For $u = v$ it is the number of neighbours of $v$, which is $\deg v$.

More generally, a [walk]{.idx} of length $k$ is a list of vertices $v_0, v_1, \dots, v_k$ in which each two neighbours in the list are adjacent. A1 proves that $(A^k)_{uv}$ is the number of walks of length $k$ from $u$ to $v$, and Chapter 10 studies walks with no matrix. A walk of length 3 from $v$ back to $v$ is a triangle through $v$, gone round in one of its two directions. So $(A^3)_{vv}$ is twice the number of triangles at $v$. Each triangle has three vertices, so the sum of the diagonal of $A^3$ is $6$ times the number of triangles. For the graph of @fig:adjacency,
$$ A^2 = \begin{bmatrix} 2 & 1 & 1 & 1 & 0 \\ 1 & 2 & 1 & 1 & 0 \\ 1 & 1 & 3 & 0 & 1 \\ 1 & 1 & 0 & 2 & 0 \\ 0 & 0 & 1 & 0 & 1 \end{bmatrix} , $$
with the degrees on the diagonal. The diagonal of $A^3$ is $(2, 2, 2, 0, 0)$, with the sum $6$, for the one triangle $\{1, 2, 3\}$.
