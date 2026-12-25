---
title: Minimum spanning trees
---

Back to the towns and cables of the start of the chapter. Each possible cable has a price, and we want the cheapest network that joins all towns. This section shows that a greedy choice, the cheapest edge that does no harm, always gives the cheapest network.

## The problem

A [weighted graph]{.idx} is a graph $G$ with a number $w(e)$, the weight of $e$, for each edge $e$. The weight of a subgraph $H$ is the sum $w(H)$ of the weights of its edges.

::: definition def:minimum-spanning-tree (Minimum spanning tree)
A **minimum spanning tree** of a connected weighted graph $G$ is a spanning tree $T$ of $G$ with the smallest weight $w(T)$ among all spanning trees of $G$.
:::

::: lean def:minimum-spanning-tree
:::

A connected graph has finitely many spanning trees, so a minimum spanning tree exists. There can be several, when weights are equal. Weights may be negative, and nothing below needs them to be positive.

For a set $S$ of vertices with $S \ne \emptyset$ and $S \ne V$, the [cut]{.idx} of $S$ is the set of edges with one end in $S$ and one end outside $S$. A spanning tree must contain an edge of each cut: the path in the tree from a vertex of $S$ to a vertex outside $S$ leaves $S$ at some edge.

::: theorem thm:cut-property (The cut property)
Let $G$ be a connected weighted graph, and let $F$ be a set of edges that lies in some minimum spanning tree. Let $S$ be a set of vertices with $S \ne \emptyset$, $S \ne V$, such that no edge of $F$ is in the cut of $S$. If $e$ is an edge of the cut of $S$ with the smallest weight, then $F \cup \{e\}$ lies in some minimum spanning tree.
:::

::: proof
Let $T$ be a minimum spanning tree that contains $F$. If $e \in T$ we are done. If not, let $e = uv$ with $u \in S$. By @prop:tree-exchange, $e$ and the path from $u$ to $v$ in $T$ form a cycle. The path starts in $S$ and ends outside $S$, so it has an edge $f$ in the cut of $S$. Then $T' = T + e - f$ is a spanning tree, and $w(T') = w(T) + w(e) - w(f) \le w(T)$, since $e$ has the smallest weight in the cut. So $T'$ is also a minimum spanning tree. It contains $e$, and it contains $F$, since $f$ is in the cut and no edge of $F$ is.
:::

::: lean thm:cut-property
:::

With $F = \emptyset$ the theorem says that a lightest edge of any cut lies in some minimum spanning tree. @fig:cut-property shows a cut whose lightest edge is heavier than many edges of the graph. The argument of the proof shows more: if $e$ is the only lightest edge of the cut, then $w(T') < w(T)$ for each $T$ without $e$, so every minimum spanning tree contains $e$.

::: figure fig:cut-property {fig=d1-cut-property width=0.5}
The cut of $S = \{c, f\}$ has the four dark and coloured edges. The coloured edge $ac$ of weight 7 is the lightest of them, so it lies in every minimum spanning tree. Six edges of the graph are lighter than 7, but none of them is in the cut.
:::

## Kruskal's algorithm

Kruskal's algorithm looks at the edges in the order of their weights and takes an edge when it closes no cycle with the edges taken before.

::: algorithm alg:kruskal (Kruskal's algorithm)
1. sort the edges so that $w(e_1) \le w(e_2) \le \dots \le w(e_m)$; set $F = \emptyset$
2. for $i = 1, \dots, m$:
3. $\quad$ if the ends of $e_i$ lie in different components of the graph $(V, F)$:
4. $\quad\quad$ add $e_i$ to $F$
5. return $F$
:::

::: lean alg:kruskal
:::

@fig:kruskal-steps shows a run. The algorithm takes the edges of weights 1, 2, 3, 4 and 5, rejects 6, since $b$ and $d$ are already joined, takes 7 and rejects all the rest. The tree has the weight $1 + 2 + 3 + 4 + 5 + 7 = 22$.

::: figure fig:kruskal-steps {fig=d1-kruskal-steps width=1.0}
Kruskal's algorithm in four frames. Taken edges are coloured, rejected edges are dashed, and edges not yet looked at are grey. Each rejected edge has both ends in one tree of the forest taken so far.
:::

::: theorem thm:kruskal-correct (Kruskal's algorithm is correct)
For a connected weighted graph $G$, Kruskal's algorithm returns a minimum spanning tree.
:::

::: proof
We show that after each step $F$ lies in some minimum spanning tree. This holds at the start, with $F = \emptyset$. Suppose it holds before the algorithm takes $e_i = uv$. Let $S$ be the vertex set of the component of $u$ in $(V, F)$. No edge of $F$ is in the cut of $S$, and $e_i$ is, since $v \notin S$. Each $e_j$ with $j < i$ was either taken, so it is in $F$, or rejected, so its ends were in one component of the forest at that time. Components only grow, so the ends of a rejected edge are still in one component, and that edge is not in the cut of $S$. So every edge of the cut is some $e_j$ with $j \ge i$, and $e_i$ is a lightest one. By @thm:cut-property, $F \cup \{e_i\}$ lies in some minimum spanning tree.

At the end, $F$ lies in a minimum spanning tree $T$. Suppose $F \ne T$. Then $(V, F)$ is a forest with fewer than $n - 1$ edges, so it has at least two components by @prop:tree-forest-edges. Since $G$ is connected, some edge of $G$ joins two of them. When the algorithm looked at this edge, its ends were in different components, which are smaller than the present ones, so the algorithm took it. This is a contradiction, so $F = T$.
:::

::: lean thm:kruskal-correct
:::

## Union-find

Step 3 of @alg:kruskal asks whether two vertices lie in one component of the forest built so far. The answer need not come from a search. A [union-find]{.idx} structure keeps a partition of $V$ into blocks with two operations: $\mathrm{Find}(x)$ returns a name for the block of $x$, and $\mathrm{Union}(x, y)$ joins the blocks of $x$ and $y$. Step 3 asks whether $\mathrm{Find}(u) \ne \mathrm{Find}(v)$, and step 4 calls $\mathrm{Union}(u, v)$.

::: algorithm alg:union-find (Union-find with union by size and path compression)
1. each block is a rooted tree; each element $x$ stores $\mathrm{parent}(x)$, and the root has $\mathrm{parent}(r) = r$
2. $\mathrm{Find}(x)$: follow parents from $x$ to the root $r$; then set $\mathrm{parent}(y) = r$ for each $y$ on the way; return $r$
3. $\mathrm{Union}(x, y)$: find the roots $r$ and $s$; if $r \ne s$, hang the root of the smaller tree below the other root
:::

::: lean alg:union-find
:::

The block of $x$ is named by the root of its tree. The resetting of parents in step 2 is [path compression]{.idx}, shown in @fig:union-find. The functions `Find` and `Union` of `examples/D1/mst` do these steps:

```go file=examples/D1/mst/mst.go region=unionfind

// Find returns the root of the tree of x, and hangs each vertex on the way directly below the root.
func (uf *UnionFind) Find(x int) int {
    root := x
    for uf.parent[root] != root {
        root = uf.parent[root]
    }
    for uf.parent[x] != root { // path compression
        next := uf.parent[x]
        uf.parent[x] = root
        x = next
    }
    return root
}

// Union joins the blocks of x and y, and reports whether they were different blocks.
func (uf *UnionFind) Union(x, y int) bool {
    rx, ry := uf.Find(x), uf.Find(y)
    if rx == ry {
        return false
    }
    if uf.size[rx] < uf.size[ry] { // the smaller tree goes below the root of the larger
        rx, ry = ry, rx
    }
    uf.parent[ry] = rx
    uf.size[rx] += uf.size[ry]
    return true
}

```

::: figure fig:union-find {fig=d1-union-find width=0.7}
A tree of union-find. Left: $\mathrm{Find}(5)$ climbs the coloured path to the root 1. Right: after the call, the elements of that path point directly to the root, and a later $\mathrm{Find}$ from any of them takes one step.
:::

::: proposition prop:tree-union-size (Union by size keeps trees flat)
With union by size, each tree of height $h$ has at least $2^h$ elements. So $\mathrm{Find}$ takes at most $\log_2 n$ steps up.
:::

::: proof
We use induction on the number of unions, and path compression only lowers heights. At the start each tree has height 0 and 1 element. A union hangs the root $s$ of the smaller tree, of size $b$ and height $h_s$, below the root $r$ of a tree of size $a \ge b$. The new height is at most the larger of $h_r$ and $h_s + 1$. The new tree has $a + b \ge 2b \ge 2 \cdot 2^{h_s}$ elements, and also at least $2^{h_r}$. So it has at least $2^{h}$ elements for its new height $h$. A tree has at most $n$ elements, so $2^h \le n$.
:::

::: lean prop:tree-union-size
:::

With path compression as well, Tarjan proved that $k$ operations on $n$ elements take time proportional to $k \, \alpha(n)$, where $\alpha$ grows so slowly that $\alpha(n) \le 4$ for every $n$ that fits in a computer [@tarjan1975]. Sorting the edges then costs more than the rest, and Kruskal's algorithm runs in time proportional to $m \log m$. The function `Kruskal` of `examples/D1/mst` sorts the edges and then does this:

```go file=examples/D1/mst/mst.go region=kruskal
uf := NewUnionFind(n)
var tree []Edge
total := 0.0
for _, e := range sorted { // the edges by increasing weight
    if uf.Union(e.U, e.V) { // the ends lie in different trees: take e
        tree = append(tree, e)
        total += e.W
    }
}
```

## Prim's algorithm

Prim's algorithm grows one tree from a start vertex. At each step it adds the lightest edge that leaves the tree.

::: algorithm alg:prim (Prim's algorithm)
1. set $S = \{s\}$ and $F = \emptyset$
2. while $S \ne V$:
3. $\quad$ let $e = uv$ be an edge of the cut of $S$ with the smallest weight, with $u \in S$
4. $\quad$ add $e$ to $F$ and $v$ to $S$
5. return $F$
:::

::: lean alg:prim
:::

Prim's algorithm is correct by the same argument. Before each step $F$ is a tree with the vertex set $S$, so no edge of $F$ is in the cut of $S$, and @thm:cut-property applies to the chosen edge. On the graph of @fig:kruskal-steps from $s = a$ it takes $ad$, $de$, $eg$, $ab$, $ac$ and $cf$, the same tree in another order. A [heap]{.idx} holds the edges that leave the tree and gives the lightest one fast. The function `Prim` puts each edge into the heap when its first end joins the tree. It skips an edge that comes out of the heap with both ends in the tree:

```go file=examples/D1/mst/mst.go region=prim
in := make([]bool, n) // in[v]: v is a vertex of the tree
h := &edgeHeap{}
add := func(v int) {
    in[v] = true
    for _, e := range adj[v] {
        if !in[e.V] {
            heap.Push(h, e)
        }
    }
}
var tree []Edge
total := 0.0
add(0)
for h.Len() > 0 {
    e := heap.Pop(h).(Edge) // the lightest edge in the heap
    if in[e.V] {            // both ends are in the tree by now
        continue
    }
    tree = append(tree, e)
    total += e.W
    add(e.V)
}
```

Each edge enters the heap at most once, and each heap operation takes time proportional to $\log m$, so Prim's algorithm also runs in time proportional to $m \log m$.

::: pitfall pit:tree-mst-paths (A minimum spanning tree does not give shortest paths)
The path between two towns in a minimum spanning tree can be much longer than the shortest route in the graph. In $C_n$ with all weights 1, a minimum spanning tree is a path, and two neighbours at its ends are $n - 1$ steps apart in the tree but 1 step apart in the graph. A minimum spanning tree minimises the total weight, not the distances.
:::

::: check chk:tree-mst
1. On the graph of @fig:kruskal-steps, which edges lie in every minimum spanning tree? Use the cut property with a set $S$ of one vertex.
2. Run Prim's algorithm on the same graph from $g$. In which order does it take the edges?
3. Show that if all weights are different, the minimum spanning tree is unique.
:::
