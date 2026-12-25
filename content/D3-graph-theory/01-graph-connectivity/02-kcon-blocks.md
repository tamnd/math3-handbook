---
title: Cut vertices and blocks
---

The vertices whose removal disconnects a graph cut it into better connected pieces, which fit together as a tree. One depth-first search finds them all.

## Cut vertices and blocks

::: definition def:kcon-cut-vertex (Cut vertex)
A vertex $v$ of a graph $G$ is a **cut vertex** when $G - v$ has more components than $G$.
:::

::: lean def:kcon-cut-vertex
:::

A cut vertex is the vertex form of a [[bridge|bridge]] (@def:bridge). If $uv$ is a bridge and $\deg u \ge 2$, then $u$ is a cut vertex, but two triangles with a common vertex have a cut vertex and no bridge.

::: definition def:kcon-block (Block)
A **block** of a graph $G$ is a maximal connected subgraph $B$ of $G$ that has no cut vertex of its own. Maximal means that no larger connected subgraph of $G$ without a cut vertex contains $B$.
:::

::: lean def:kcon-block
:::

A block with at least three vertices is 2-connected, a block with two vertices is a bridge, and a block with one vertex is an isolated vertex. @fig:kcon-blocks shows a graph with five blocks.

::: figure fig:kcon-blocks {fig=d3-kcon-blocks width=0.9}
A graph with twelve vertices and five blocks: the triangle $B_1$, the 2-connected block $B_2$ on $c, d, e, f$, the bridge $B_3 = eg$, the 4-cycle $B_4$ and the triangle $B_5$. The cut vertices $c$, $e$ and $g$ are hollow.
:::

Each edge lies in a block, and the next proposition shows that this block is unique.

::: proposition prop:kcon-blocks-meet (Two blocks meet in at most one vertex) {lean="none: Mathlib has no blocks of a graph; a block library over subgraphs is a long proof"}
Two different blocks $B_1$ and $B_2$ of $G$ share at most one vertex. If they share a vertex $v$, then $v$ is a cut vertex of $G$. Conversely, each cut vertex of $G$ lies in at least two blocks.
:::

::: proof
First a remark. Let $H_1$ and $H_2$ be connected subgraphs without cut vertices. If they share at least two vertices, then $H_1 \cup H_2$ is connected and has no cut vertex. Indeed, for each vertex $w$ the graphs $H_1 - w$ and $H_2 - w$ are connected and share a vertex.

If $B_1$ and $B_2$ share two vertices, then by the remark $B_1 \cup B_2$ is connected and has no cut vertex. By maximality $B_1 = B_1 \cup B_2 = B_2$, a contradiction.

Now let $B_1$ and $B_2$ share the vertex $v$. Neither block is the single vertex $v$, since an isolated vertex lies in no other block. So $B_1 - v$ and $B_2 - v$ are not empty. Suppose $G - v$ has a path $P$ from $B_1 - v$ to $B_2 - v$. Then $B_1 \cup B_2 \cup P$ has no cut vertex: the removal of $v$ leaves it connected through $P$, and the removal of another vertex leaves the two blocks joined at $v$, with the pieces of $P$ attached. This contradicts the maximality of $B_1$. So no such path exists, and $v$ is a cut vertex.

For the converse, let $v$ be a cut vertex, and let $x$ and $y$ be neighbours of $v$ in different components of $G - v$. The edges $vx$ and $vy$ lie on no common cycle, since the rest of such a cycle would join $x$ to $y$ in $G - v$. If they lay in one block $B$, then $B$ would have at least three vertices, so it would be 2-connected, and $B - v$ would join $x$ to $y$. So $vx$ and $vy$ lie in different blocks, and both contain $v$.
:::

## The block-cutvertex tree

::: definition def:kcon-block-graph (Block-cutvertex tree)
The **block-cutvertex tree** of a graph $G$ is the bipartite graph on the blocks and the cut vertices of $G$, with an edge between a block $B$ and a cut vertex $c$ when $c \in B$.
:::

::: lean def:kcon-block-graph
:::

::: theorem thm:kcon-block-tree (The blocks form a tree) {lean="none: Mathlib has no blocks and no block-cutvertex graph; the tree proof is long"}
If $G$ is connected, its block-cutvertex graph is a [[tree|tree]].
:::

::: proof
The graph is connected. Let $B$ and $B'$ be blocks, with $x \in B$ and $y \in B'$, and take a path from $x$ to $y$ in $G$. Each of its edges lies in one block. Where the path passes from one block to another, the two blocks share the vertex of passage. This vertex is a cut vertex by @prop:kcon-blocks-meet, adjacent to both blocks. So the blocks along the path, with these cut vertices, form a walk from $B$ to $B'$. The proof that the graph has no cycle is @exr:kcon-block-tree.
:::

@fig:kcon-block-tree shows the tree for the graph of @fig:kcon-blocks. A cut vertex has degree at least 2 in the tree, by @prop:kcon-blocks-meet, so the leaves of the tree are blocks. A [leaf block]{.idx} contains exactly one cut vertex. A [[tree|tree]] with at least two vertices has at least two [[leaf|leaves]] (@prop:tree-two-leaves). So a connected graph with a cut vertex has at least two leaf blocks.

::: figure fig:kcon-block-tree {fig=d3-kcon-block-tree width=0.75}
The block-cutvertex tree of the graph of @fig:kcon-blocks. The blocks are boxes and the cut vertices are dots. The leaves $B_1$, $B_4$ and $B_5$ are the leaf blocks.
:::

## Low-points find the blocks

D1 found the bridges with one [[depth-first-search|depth-first search]] (@alg:dfs), and the same search finds the blocks. Let the search number the vertices $1, 2, \dots$ in the order in which it reaches them, and write $\mathrm{pre}(v)$ for the number of $v$. Every edge that is not in the tree joins a vertex to one of its ancestors (@prop:conn-dfs-ancestor); we call it a [back edge]{.idx} from the lower end up to the higher. The [low-point]{.idx} $\mathrm{low}(v)$ is the least of $\mathrm{pre}(v)$ and the numbers $\mathrm{pre}(w)$ of the vertices $w$ that a back edge reaches from a descendant of $v$, with $v$ counted as its own descendant. It satisfies
$$ \mathrm{low}(u) = \min\bigl( \{\mathrm{pre}(u)\} \cup \{\mathrm{pre}(w) : uw \text{ a back edge up}\} \cup \{\mathrm{low}(v) : v \text{ a child of } u\} \bigr) , $$ {#eq:kcon-low}
so the search computes it at the end of the visit of $u$.

::: proposition prop:kcon-lowpoint (The low-point test) {lean="none: a statement about a run of depth-first search, and Mathlib has no model of this algorithm"}
Run depth-first search on a connected graph from the root $r$. Then:

1. the root $r$ is a cut vertex if and only if it has at least two children;
2. a vertex $u \ne r$ is a cut vertex if and only if it has a child $v$ with $\mathrm{low}(v) \ge \mathrm{pre}(u)$.
:::

::: proof
For a vertex $v$, let $T_v$ be the set of the descendants of $v$. By @prop:conn-dfs-ancestor, each edge from $T_v$ to the outside goes to an ancestor of $v$: it is the tree edge to the parent, or a back edge.

1. If $r$ has one child, $G - r$ contains the tree minus its root, so it is connected. If $r$ has two children $v$ and $v'$, an edge from $T_v$ to the outside goes up to an ancestor of $v$, and the only one is $r$. So $T_v$ is a component of $G - r$, and $r$ is a cut vertex.
2. Suppose $u$ has a child $v$ with $\mathrm{low}(v) \ge \mathrm{pre}(u)$. Then no back edge from $T_v$ goes above $u$, so every edge from $T_v$ to the outside ends at $u$. In $G - u$ the set $T_v$ is cut off from the root, and $u$ is a cut vertex. Conversely, if $\mathrm{low}(v) < \mathrm{pre}(u)$ for every child $v$, each $T_v$ has a back edge to a proper ancestor of $u$. So in $G - u$ each $T_v$ is joined to the root, and so is the rest through the tree.
:::

To find the blocks themselves, the search keeps a stack of edges. It pushes each tree edge when it goes down it and each back edge when it first sees it. When the visit of a child $v$ of $u$ ends with $\mathrm{low}(v) \ge \mathrm{pre}(u)$, the edges above $uv$ on the stack, together with $uv$, form one block, and the search pops them. @fig:kcon-lowpoint shows the numbers for the graph of @fig:kcon-blocks.

::: algorithm alg:kcon-blocks (Blocks by low-points)
1. set $t = 1$ and call $\mathrm{visit}(r, \text{none})$, where $\mathrm{visit}(u, p)$ does the following:
2. $\quad$ set $\mathrm{pre}(u) = \mathrm{low}(u) = t$ and add 1 to $t$
3. $\quad$ for each neighbour $v$ of $u$:
4. $\quad\quad$ if $v$ is not numbered: push $uv$, call $\mathrm{visit}(v, u)$, and set $\mathrm{low}(u) = \min(\mathrm{low}(u), \mathrm{low}(v))$
5. $\quad\quad\quad$ if $\mathrm{low}(v) \ge \mathrm{pre}(u)$: pop the edges down to $uv$; they form a block
6. $\quad\quad$ else if $v \ne p$ and $\mathrm{pre}(v) < \mathrm{pre}(u)$: push $uv$ and set $\mathrm{low}(u) = \min(\mathrm{low}(u), \mathrm{pre}(v))$
:::

```go file=examples/D3/connectivity/connectivity.go region=blocks
var visit func(u, p int)
visit = func(u, p int) {
    pre[u], low[u] = t, t
    t++
    children := 0
    for _, v := range g.Neighbors(u) {
        switch {
        case pre[v] == -1: // a tree edge from u down to v
            stack = append(stack, [2]int{u, v})
            children++
            visit(v, u)
            low[u] = min(low[u], low[v])
            if low[v] >= pre[u] { // nothing below v climbs above u: a block ends at u
                if p != -1 || children > 1 {
                    isCut[u] = true
                }
                blocks = append(blocks, pop(&stack, [2]int{u, v}))
            }
        case v != p && pre[v] < pre[u]: // a back edge from u up to v
            stack = append(stack, [2]int{u, v})
            low[u] = min(low[u], pre[v])
        }
    }
}
```

The function `Blocks` of `examples/D3/connectivity` runs this visit from each vertex that is not numbered yet. A vertex $u$ is a cut vertex when line 5 fires for it, except at the root, which needs two children. Each edge is pushed and popped once, so the time is proportional to $n + m$. This is Tarjan's method [@tarjan1972].

::: figure fig:kcon-lowpoint {fig=d3-kcon-lowpoint width=0.9}
The depth-first tree of the graph of @fig:kcon-blocks from $a$, with the back edges dashed. Each vertex shows $\mathrm{pre}$ and $\mathrm{low}$. The children $d$, $g$, $k$ and $h$ have $\mathrm{low} \ge \mathrm{pre}$ of their parents $c$, $e$, $e$ and $g$, so these are the cut vertices.
:::

::: example
In @fig:kcon-lowpoint the back edges $ec$ and $fc$ give $\mathrm{low}(d) = 3 = \mathrm{pre}(c)$, so $c$ is a cut vertex, and the edges pushed after $cd$ form the block $B_2$. The child $g$ of $e$ has $\mathrm{low}(g) = 7 > 5 = \mathrm{pre}(e)$, so $eg$ is a bridge, the rule of D1.
:::

::: check chk:kcon-blocks
1. Find the blocks and the cut vertices of the path $P_5$ and of the graph that two triangles form when they share a vertex.
2. Draw the block-cutvertex tree of the network of @fig:kcon-opening.
3. In @fig:kcon-lowpoint, which vertex $u$ and child $v$ give the block $B_5$, and why is $a$ not a cut vertex?
:::
