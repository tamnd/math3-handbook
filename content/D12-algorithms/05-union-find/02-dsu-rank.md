---
title: Forests and union by rank
---

D1 kept each set as a rooted tree (@alg:union-find). Each element $x$ stores a parent $p(x)$, and the root $r$ of a tree has $p(r) = r$. The root is the representative. $\mathrm{MakeSet}(x)$ sets $p(x) = x$. $\mathrm{Find}(x)$ follows parents from $x$ up to the root. $\mathrm{Union}(x, y)$ finds the two roots and makes one of them a child of the other. This change of one pointer is a link. The trees together are a forest, and a find costs one step for each node on its path.

A link that is done without care can build a path. Link the root of $\{1, \dots, k\}$ below $k + 1$ for $k = 1, \dots, n - 1$, and the tree is a path of $n$ nodes. Then a find at node 1 costs $n$ steps. D1 hung the smaller tree below the larger one (@prop:tree-union-size). This section uses a different measure with the same effect, the rank, because the rank behaves better under path compression in @sec:dsu-log-star.

## Union by rank

::: definition def:dsu-rank (Rank and union by rank)
Each node $x$ of a disjoint-set forest has an integer $\mathrm{rank}(x)$. $\mathrm{MakeSet}(x)$ sets $\mathrm{rank}(x) = 0$. A link of two roots $r$ and $s$ with **union by rank** makes the root of smaller rank a child of the other root. If $\mathrm{rank}(r) = \mathrm{rank}(s)$, it makes $s$ a child of $r$ and adds 1 to $\mathrm{rank}(r)$.
:::

::: lean def:dsu-rank
:::

Without path compression, the rank of a node is the height of its subtree. Path compression lowers heights but does not change ranks, so later the rank is only an upper bound on the height.

::: algorithm alg:dsu-union (Union by rank)
Input: two elements $x$ and $y$ of a disjoint-set forest.

1. set $r = \mathrm{Find}(x)$ and $s = \mathrm{Find}(y)$
2. if $r = s$: return
3. if $\mathrm{rank}(r) < \mathrm{rank}(s)$: swap $r$ and $s$
4. set $p(s) = r$
5. if $\mathrm{rank}(r) = \mathrm{rank}(s)$: add 1 to $\mathrm{rank}(r)$
:::

Here is the union in Go. The forest keeps the parents and the ranks in two arrays of length $n$:

```go file=examples/D12/unionfind/forest.go region=union
r, s := f.Find(x), f.Find(y)
if r == s {
    return false
}
if f.rank[r] < f.rank[s] { // the root of smaller rank goes below the other
    r, s = s, r
}
f.parent[s] = r
if f.rank[r] == f.rank[s] {
    f.rank[r]++
}
```

@fig:dsu-forest shows two links. A link of two roots of different ranks does not change any rank, and a link of two roots of equal rank makes the new root one rank higher.

::: figure fig:dsu-forest {fig=d12-dsu-forest width=0.9}
A forest before and after two unions by rank. The number in each node is its rank, the roots are shaded, and the two new links are in colour. The root of rank 1 goes below the root of rank 2, and no rank changes. The two roots of rank 0 make a tree whose root has rank 1.
:::

## The properties of ranks

::: proposition prop:dsu-rank-properties (Properties of ranks)
Do any sequence of operations on $n$ elements with union by rank, with or without path compression. Then at each moment:

1. $\mathrm{rank}(x) < \mathrm{rank}(p(x))$ for each node $x$ that is not a root;
2. the rank of a node does not change after the node stops being a root, and $\mathrm{rank}(p(x))$ never becomes smaller;
3. a root of rank $r$ has at least $2^r$ nodes in its tree;
4. $\mathrm{rank}(x) \le \lfloor \log_2 n \rfloor$ for each node $x$.
:::

::: proof
Ranks change only in step 5 of @alg:dsu-union, and that step adds 1 to the rank of a root. A node that is not a root never becomes a root again, so its rank stays fixed. This shows the first half of property 2.

For property 1, use induction on the operations. A link makes $s$ a child of $r$ with $\mathrm{rank}(s) \le \mathrm{rank}(r)$, and when the two are equal, $\mathrm{rank}(r)$ grows by 1. So the new pair satisfies property 1. The ranks of the other non-roots do not change, and the parents only gain rank. Path compression in @sec:dsu-log-star changes $p(x)$ into an ancestor of $p(x)$. By property 1 along the path, that ancestor has a larger rank than $p(x)$. This shows property 1 and the second half of property 2.

For property 3, path compression changes no set, so the tree of a root holds the set of the root. A new root has rank 0 and 1 node. A link of roots of ranks $a > b$ keeps the rank $a$ and adds nodes. A link of two roots of rank $r - 1$ gives the rank $r$ and at least $2^{r-1} + 2^{r-1} = 2^r$ nodes. Property 4 follows, since a node of rank $r$ had at least $2^r$ nodes in its tree when it was a root, and $2^r \le n$.
:::

::: lean prop:dsu-rank-properties
:::

Property 1 makes each find path climb through strictly growing ranks, and property 4 bounds the ranks. So a find without compression visits at most $\lfloor \log_2 n \rfloor + 1$ nodes, and $m$ operations cost $O(m \log n)$. @exr:dsu-log-path builds a forest in which a find costs $\log_2 n + 1$ steps, so this bound is tight without compression.

The next lemma counts the nodes of each rank. It is the basis of all the bounds with path compression.

::: lemma lem:dsu-rank-count (Few nodes of high rank)
At each moment, at most $n / 2^r$ nodes have the rank $r$.
:::

::: proof
Compare the forest $F$ with the forest $F'$ that the same operations build without path compression. A link depends only on the two roots and their ranks. Path compression changes neither the roots nor the ranks, so $F$ and $F'$ make the same links and have the same ranks.

In $F'$, a node changes its subtree only while it is a root, and then the subtree only grows. When a node $x$ gets the rank $r$, it is a root with at least $2^r$ nodes, by property 3. So at each later moment, the subtree of $x$ in $F'$ has at least $2^r$ nodes.

Take two different nodes $x$ and $y$ of rank $r$ at one moment. Neither is an ancestor of the other in $F'$, because ranks grow strictly along each path. So their subtrees in $F'$ are disjoint. There are $n$ nodes in all, so at most $n / 2^r$ subtrees of at least $2^r$ nodes are disjoint.
:::

::: lean lem:dsu-rank-count
:::

::: check chk:dsu-rank
1. Start from $\{1\}, \dots, \{8\}$ and do $\mathrm{Union}(1, 2)$, $\mathrm{Union}(3, 4)$, $\mathrm{Union}(1, 3)$ and $\mathrm{Union}(5, 1)$ by rank, with the first argument's root as $r$ on ties. What are the ranks of the roots?
2. Can a root of rank 3 have exactly 9 nodes? Can it have 7?
3. With $n = 1000$, what is the largest rank, and at most how many nodes have rank 5?
:::
