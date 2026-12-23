---
title: Applications
---

## Kruskal's algorithm

Kruskal's algorithm (@alg:kruskal) sorts the $m$ edges of a graph on $n$ vertices and takes each edge whose ends lie in different trees. D1 proved that it returns a minimum spanning tree (@thm:kruskal-correct). With a disjoint-set forest, the test is a union that reports whether the two roots were different:

```go file=examples/D12/unionfind/apps.go region=kruskal
f := New(n, Compress)
var tree []Edge
total := 0.0
for _, e := range sorted { // the edges by increasing weight
    if f.Union(e.U, e.V) { // the ends lie in different trees: take e
        tree = append(tree, e)
        total += e.W
    }
}
```

The loop does $n$ MakeSet operations and $m$ unions, so it costs $O(m \, \alpha(n))$ by @thm:dsu-alpha. The sort costs $O(m \log m)$ steps and dominates. So Kruskal's algorithm takes $O(m \log m)$ steps, and $O(m \, \alpha(n))$ steps if the edges come sorted. @fig:dsu-kruskal shows the trees of the forest during a run on a grid.

::: figure fig:dsu-kruskal {fig=d12-dsu-kruskal width=0.9}
Kruskal's algorithm on an 8 by 8 grid graph with random weights. On the left, the forest after the first 40 edges of the tree, with each tree in its own colour and the single vertices in grey. On the right, the minimum spanning tree with its 63 edges.
:::

## Offline least common ancestors

In a rooted tree, the least common ancestor of two nodes $u$ and $v$ is the deepest node that is an ancestor of both. A node is an ancestor of itself. In the offline problem, the tree and a list of $q$ pairs are given in advance, and the answers may come in any order. The following algorithm visits the tree once in depth-first order. CLRS calls it Tarjan's offline algorithm [@cormen2022, Problem 19-3]. It keeps the nodes of each finished subtree in a set, together with the ancestor $\mathrm{anc}$ that names the set.

::: algorithm alg:dsu-offline-lca (Offline least common ancestors)
Input: a rooted tree with $n$ nodes, and a list of pairs $\{u, v\}$ of nodes.

1. Visit($u$):
2. $\quad$ $\mathrm{MakeSet}(u)$, and set $\mathrm{anc}(u) = u$
3. $\quad$ for each child $v$ of $u$:
4. $\quad\quad$ Visit($v$)
5. $\quad\quad$ $\mathrm{Union}(u, v)$, and set $\mathrm{anc}(\mathrm{Find}(u)) = u$
6. $\quad$ mark $u$ as finished
7. $\quad$ for each pair $\{u, v\}$ of the list such that $v$ is finished:
8. $\quad\quad$ the answer for $\{u, v\}$ is $\mathrm{anc}(\mathrm{Find}(v))$
9. call Visit at the root
:::

Here is the body of Visit in Go. The forest makes the sets of all nodes at the start:

```go file=examples/D12/unionfind/apps.go region=lca
anc[u] = u
for _, v := range children[u] {
    visit(v)
    f.Union(u, v) // the finished subtree of v joins the set of u
    anc[f.Find(u)] = u
}
done[u] = true
for _, i := range ask[u] {
    v := queries[i][0] + queries[i][1] - u
    if done[v] {
        ans[i] = anc[f.Find(v)]
    }
}
```

::: theorem thm:dsu-lca (Offline least common ancestors) {lean="none: this library has not stated the offline algorithm of Tarjan for least common ancestors yet"}
@alg:dsu-offline-lca gives the least common ancestor of each pair of the list. For a tree of $n$ nodes and $q$ pairs, it takes $O((n + q) \, \alpha(n))$ steps.
:::

::: proof
At each moment, let $a_0, a_1, \dots, a_d$ be the nodes whose visit has started and not ended, from the root $a_0$ down. For each $i$, let $S_i$ be $a_i$ together with the subtrees of the finished children of $a_i$. We claim that the sets of the forest that hold started nodes are exactly $S_0, \dots, S_d$, and that $\mathrm{anc}(\mathrm{Find}(z)) = a_i$ for each $z$ in $S_i$.

The claim holds after line 2, when $u$ becomes $a_d$ with $S_d = \{u\}$. When Visit($v$) ends, all children of $v$ are finished, so the set of $v$ is the whole subtree of $v$. Line 5 joins this subtree to the set of $u$ and names the union by $u$. That is the new $S_d$ for $u = a_d$.

Now take the pair $\{u, v\}$ in line 8. There $u = a_d$ and $v$ is finished. Let $v$ lie in $S_i$. If $i = d$, then $v$ lies in the subtree of $u$, and the answer is $u$. If $i < d$, then $v$ lies in the subtree of $a_i$ but not in the subtree of its child $a_{i+1}$, which holds $u$. In both cases $a_i$ is the least common ancestor. Each pair gets its answer at the end of the visit of its second node, since the first node is then finished.

The visit costs $O(n + q)$ steps outside the forest. The forest does $n$ MakeSet operations, $n - 1$ unions and at most $n - 1 + q$ further finds. By @thm:dsu-alpha, these cost $O((n + q) \, \alpha(n))$ steps.
:::

A. V. Aho, J. E. Hopcroft and J. D. Ullman also solved the offline problem with disjoint sets in 1976 [@aho1976].

## Percolation

Open each site of an $L$ by $L$ grid with the probability $p$, independently. Two open sites that share a side are joined, and the clusters are the components of the open sites. S. R. Broadbent and J. M. Hammersley introduced this model of a porous stone in 1957 [@broadbent1957]. A liquid enters at the top row and runs through open sites. The question is whether a cluster joins the top row to the bottom row. For $L$ large, this happens with a probability near 0 for $p$ below a threshold $p_c$, and near 1 above it.

M. E. J. Newman and R. M. Ziff opened the sites one at a time in a random order and kept the clusters in a disjoint-set forest [@newman2000]. Each new open site joins its open neighbours by unions. Two extra elements stand for the top row and the bottom row, so one test tells whether a cluster crosses.

::: algorithm alg:dsu-percolation (Percolation threshold of one run)
Input: the size $L$ of a grid with $L^2$ sites.

1. make a set for each site, and two sets $\mathit{top}$ and $\mathit{bottom}$
2. for $k = 1, \dots, L^2$, with the site $x$ that comes $k$-th in a random order:
3. $\quad$ open $x$
4. $\quad$ if $x$ is in the top row: $\mathrm{Union}(x, \mathit{top})$; if $x$ is in the bottom row: $\mathrm{Union}(x, \mathit{bottom})$
5. $\quad$ for each open neighbour $y$ of $x$: $\mathrm{Union}(x, y)$
6. $\quad$ if $\mathrm{Find}(\mathit{top}) = \mathrm{Find}(\mathit{bottom})$: return $k / L^2$
:::

```go file=examples/D12/unionfind/apps.go region=percolation
top, bottom := L*L, L*L+1 // two extra elements for the top and the bottom rows
f := New(L*L+2, Compress)
open := make([]bool, L*L)
for k, x := range rnd.Perm(L * L) { // open the sites in a random order
    open[x] = true
    i, j := x/L, x%L
    if i == 0 {
        f.Union(x, top)
    }
    if i == L-1 {
        f.Union(x, bottom)
    }
    for _, y := range [4]int{x - L, x + L, x - 1, x + 1} {
        if y >= 0 && y < L*L && open[y] && (y/L == i || y%L == j) {
            f.Union(x, y)
        }
    }
    if f.Same(top, bottom) {
        return float64(k+1) / float64(L*L)
    }
}
```

A run costs $O(L^2 \, \alpha(L^2))$ steps, so it costs about one step for each site. It returns the fraction of open sites at the moment when the first crossing appears. The mean of this fraction over many runs estimates $p_c$. Newman and Ziff found $p_c \approx 0.59274621$ for this grid [@newman2000]. @fig:dsu-percolation shows the clusters at three values of $p$, and @exr:dsu-percolation-compute estimates $p_c$ from 1,000 runs.

::: figure fig:dsu-percolation {fig=d12-dsu-percolation width=0.9}
A 40 by 40 grid with the sites opened in one random order, at the densities $p = 0.45$, $0.59$ and $0.70$. The open sites have the colours of their clusters, as union-find finds them, and the largest cluster is dark. At $p = 0.45$ the clusters are small. At $p = 0.59$, near $p_c$, the largest cluster is thin, but it crosses from top to bottom. At $p = 0.70$ one cluster holds most open sites.
:::

## Components of an image

A black and white image is a grid of pixels, and the black pixels that share a side form regions. The same unions label the regions. Join each black pixel to its black neighbours on the right and below, then name each pixel by the root of its tree. The function `Clusters` of examples/D12/unionfind does this, and @fig:dsu-percolation was coloured by it. It visits each pixel twice, and it costs $O(N \, \alpha(N))$ steps for $N$ pixels.

::: check chk:dsu-applications
1. Kruskal's algorithm runs on a graph whose edges come sorted by weight. What is its cost?
2. In @alg:dsu-offline-lca for a path $1, 2, 3$ with the root 1, when is the pair $\{1, 3\}$ answered, and what is the answer?
3. Why does @alg:dsu-percolation need the two extra sets, and not a search of the top row?
:::
