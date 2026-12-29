---
title: Contraction as a spanning tree
---

Each round of @alg:mcut-contract merges two groups of vertices. The groups after $j$ rounds are the vertex sets of a forest: each round joins two groups by one edge of $G$, so each group is spanned by the edges that were picked inside it. The algorithm of Kruskal (@alg:kruskal) builds a forest in the same way. It looks at the edges one by one, and it takes an edge when its ends are in different trees. So we can let Kruskal run the contraction for us.

::: proposition prop:mcut-kruskal (Kruskal on a random order) {lean="none: planned for Math3/D15/Ch01MinCut.lean, which is not written yet"}
Let $G$ be a connected multigraph with $n \ge 2$ vertices and $m$ edges. Put the edges in a uniformly random order, one of the $m!$ orders, each with probability $1/m!$. Run the algorithm of Kruskal on this order, and stop when two trees are left. Then the cut between the two trees has the same law as the cut that @alg:mcut-contract returns on $G$.
:::

::: proof
Call the vertex sets of the trees the groups, and let $P_j$ be the partition into groups after Kruskal has taken $j$ edges. Let $G_j$ be the multigraph whose vertices are the groups of $P_j$ and whose edges are the edges of $G$ with ends in two different groups. This is the multigraph that $j$ contractions give in @alg:mcut-contract, if they merge the same groups in the same way. We show that, given $P_0, \dots, P_j$, the next edge that Kruskal takes is a uniform edge of $G_j$.

Let $j \le n - 3$, and fix the first edges of the order, up to and with the $j$-th edge that Kruskal takes. Given this start, all orders of the other edges are equally likely, since each of the $m!$ orders of all edges has the same probability. Each edge of $G_j$ is among the other edges. Indeed, an edge that Kruskal has looked at was taken, or it was dropped since its ends were in one tree. In both cases its ends are in one group now, and it is not an edge of $G_j$. Kruskal looks at the other edges in their order, drops each edge with its ends in one group, and takes the first edge of $G_j$ that comes. In a uniformly random order of a set, the first element of a fixed subset is uniform on that subset. So, given the start, the next edge taken is each edge of $G_j$ with probability $1/|E(G_j)|$.

This law depends on the start only through $P_j$. So, given $P_0, \dots, P_j$, the next edge taken is a uniform edge of $G_j$, and $P_{j+1}$ merges its two ends. Round $j + 1$ of @alg:mcut-contract does the same: it picks a uniform edge of $G_j$, the multigraph after $j$ rounds, and merges its two ends. Hence the sequences $P_0, P_1, \dots, P_{n-2}$ of the two processes have the same law, by induction on $j$. Both stop at $n - 2$ merges with two groups, and both return the cut between them.
:::

The program needs only a union-find structure for the trees. The loop below stops as soon as two trees are left, so the edges after that point are not even read.

```go file=examples/D15/mincut/mincut.go region=kruskal
func KruskalCut(g Graph, order []int) []bool {
    parent, size := make([]int, g.N), make([]int, g.N)
    for v := range parent {
        parent[v], size[v] = v, 1
    }
    find := func(v int) int {
        for parent[v] != v {
            parent[v] = parent[parent[v]] // path halving
            v = parent[v]
        }
        return v
    }
    trees := g.N
    for _, i := range order {
        if trees == 2 {
            break
        }
        a, b := find(g.Edges[i].U), find(g.Edges[i].V)
        if a == b {
            continue // the edge is a loop of the contracted multigraph
        }
        if size[a] < size[b] {
            a, b = b, a
        }
        parent[b], size[a] = a, size[a]+size[b] // union by size
        trees--
    }
    side := make([]bool, g.N)
    for v := range side {
        side[v] = find(v) == find(0)
    }
    return side
}
```

The tests of the program check @prop:mcut-kruskal exactly on four small multigraphs: they run the code on all $m!$ orders and compare the counts with the law of @alg:mcut-contract, computed with fractions. @fig:mcut-kruskal shows one run on a graph with 7 vertices and 11 edges.

::: figure fig:mcut-kruskal {fig=d15-mcut-kruskal width=0.8}
One run of the algorithm of Kruskal on a random order of the 11 edges of a graph, stopped at two trees. The numbers on the edges are their places in the order. The edges at the places 1 and 4, on the left, and 2, 3 and 7, on the right, are taken and form two trees. The edges at the places 5 and 6 are dropped, since their ends are already in one tree. The run stops after place 7. The edges at the places 10 and 11 join the two trees and form the cut, a minimum cut of size 2. The edges at the places 8 and 9 are never looked at.
:::

## The time of one run

A uniformly random order of $m$ edges costs $O(m)$ steps by the shuffle that swaps each place with a uniform place at or before it. The loop does at most $2m + 2n$ finds, two for each edge that it looks at and the rest to read off the sides, and $n - 2$ unions. With union by rank and path compression, all of them take $O(m \, \alpha(n))$ steps by @thm:dsu-alpha, where $\alpha(n)$ is the inverse of Ackermann's function of D12 Chapter 5. The code uses union by size and path halving, which are shorter to write; D12 Chapter 5 reports that Tarjan and van Leeuwen proved the same bound for them. So one run of the contraction algorithm takes $O(m \, \alpha(n))$ steps, against $O(n^2)$ for the table of @exr:mcut-matrix. If the order comes from sorting random weights, as below, the sort costs $O(m \log m)$ steps.

The last cut is not the only cut that the run gives. If Kruskal stops at $t$ trees, the same proof shows that the $t$ trees have the law of the groups of @alg:mcut-contract stopped at $t$ groups. So one run of Kruskal can feed line 5 of @alg:mcut-karger-stein.

## Random weights and the minimum spanning tree

Give each edge of $G$ a weight, drawn uniformly from the interval $[0, 1]$, independently for all edges. With probability 1 the $m$ weights are distinct, and then the order by increasing weight is uniform, since all $m!$ orders have the same probability by symmetry. Kruskal works on a multigraph as it is. Of each set of parallel edges it takes at most the lightest one, and no spanning tree of minimum weight contains a heavier one. So we may keep only the lightest edge of each set, and the two results that follow, stated for graphs, apply. By @prop:grd-mst-unique, the distinct weights give exactly one minimum spanning tree $T$, and Kruskal on the order by weight builds $T$ (@thm:kruskal-correct).

Kruskal takes the edges of $T$ in the order of their weights. The run of @prop:mcut-kruskal stops before the last edge of $T$, which is the heaviest edge $f$ of $T$. So the two trees are the two parts of $T$ without $f$, and the cut of the contraction algorithm is the cut between them. In words: draw random weights, find the minimum spanning tree, and remove its heaviest edge. The contraction to $t$ groups removes the $t - 1$ heaviest edges of $T$ in the same way.

This view gives another form of the event of @thm:mcut-karger. Each spanning tree has at least one edge in a cut $C$, since it joins the two sides. The run returns $C$ exactly when $T$ has only one edge in $C$ and this edge is the heaviest edge of $T$. @exr:mcut-kruskal-ties looks at weights with ties.

::: example ex:mcut-kruskal-bridge (The bridge, by spanning trees)
Take the graph of @ex:mcut-bridge: two copies $A$ and $B$ of $K_4$, and the bridge $b$ between them. Give the 13 edges independent weights, uniform on $[0, 1]$. Each spanning tree contains $b$, so the run returns the bridge exactly when $b$ is the heaviest edge of $T$. The other edges of $T$ form a minimum spanning tree $T_A$ of $A$ and a minimum spanning tree $T_B$ of $B$. Indeed, Kruskal treats the edges of each copy as it would treat them in that copy by itself.

Let $0 \le u \le 1$. All edges of $T_A$ weigh less than $u$ exactly when the edges of $A$ that weigh less than $u$ connect the four vertices of $A$. If they connect them, Kruskal has a spanning tree of $A$ before it looks at an edge of $A$ of weight $u$ or more. Conversely, if all edges of $T_A$ weigh less than $u$, then these edges connect $A$.

Each edge of $A$ weighs less than $u$ with probability $u$, independently of the other edges. A connected spanning subgraph of $K_4$ has 3, 4, 5 or 6 edges. There are 16 of them with 3 edges, the spanning trees: 12 paths and 4 stars. Each set of 4 or more of the 6 edges is connected, since 3 vertices carry at most 3 edges. So the edges below $u$ connect $A$ with probability
$$ R(u) = 16u^3(1-u)^3 + 15u^4(1-u)^2 + 6u^5(1-u) + u^6 = 16u^3 - 33u^4 + 24u^5 - 6u^6 . $$
Given the weight $u$ of $b$, the events for $A$ and for $B$ are independent, and each has probability $R(u)$. Ties have probability 0. So the run returns the bridge with probability $\int_0^1 R(u)^2 \, du$. Here
$$ R(u)^2 = 256u^6 - 1056u^7 + 1857u^8 - 1776u^9 + 972u^{10} - 288u^{11} + 36u^{12} , $$
and term by term
$$ \int_0^1 R(u)^2 \, du = \frac{256}{7} - 132 + \frac{619}{3} - \frac{888}{5} + \frac{972}{11} - 24 + \frac{36}{13} = \frac{6571}{15015} . $$
This is the value of @ex:mcut-bridge, which came from a table over the contracted multigraphs. The two computations share no step.
:::

::: check chk:mcut-kruskal

1. In @fig:mcut-kruskal, which edge of the minimum spanning tree for these places as weights is missing from the two trees?
2. On the cycle $C_n$, show that Kruskal on a uniform order takes the first $n - 2$ edges of the order. Which cut does it return, and with which probability does it return a fixed minimum cut?
3. Kruskal is stopped at $t$ trees. Which algorithm of this chapter does it run?
:::
