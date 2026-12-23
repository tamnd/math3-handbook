---
title: Variants and lower bounds
---

Path compression climbs each path twice: once to find the root and once to change the parents. Two variants change the parents in the first climb. Path halving makes every other node of the path a child of its grandparent. Path splitting makes every node of the path a child of its grandparent.

::: algorithm alg:dsu-halving (Find with path halving)
Input: an element $x$ of a disjoint-set forest.

1. while $p(x) \neq x$:
2. $\quad$ set $p(x) = p(p(x))$
3. $\quad$ set $x = p(x)$
4. return $x$
:::

Line 2 hangs $x$ below its grandparent, and line 3 jumps to that grandparent. So the find visits $x_0, x_2, x_4, \dots$ of the path, and each visited node moves up by one level. Path splitting replaces line 3 by a step to the old parent $p(x)$, so it visits each node of the path. Here is path halving in Go. The test `g != p` saves the write when the parent is the root:

```go file=examples/D12/unionfind/forest.go region=halving
f.Steps++
for f.parent[x] != x {
    p := f.parent[x]
    g := f.parent[p]
    if g != p { // hang x below its grandparent and jump there
        f.parent[x] = g
        f.Changes++
        f.Steps++
    }
    f.Steps++
    x = g
}
return x
```

R. E. Tarjan and J. van Leeuwen proved that path halving and path splitting with union by rank keep the bound $O(m \, \alpha(n))$ of @thm:dsu-alpha [@tarjan1984]. They also proved the same bounds for union by size, the rule of D1. @exr:dsu-halving-log-star proves the weaker bound $O(m \log^{*} n)$ for path halving, with the blocks of @sec:dsu-log-star.

Path compression without union by rank is also fast, and Tarjan and van Leeuwen analysed it as well [@tarjan1984]. @exr:dsu-compression-only proves the bound $O(m \log n)$ for it. The opening figure shows that such a structure is slower than with ranks, but only by a small factor on random unions.

## Lower bounds

Is the factor $\alpha(n)$ needed, or can a better analysis remove it? The answer is that no structure of a wide class can avoid it. Both results below state the bound with a function $\alpha(m, n)$ of two arguments [@tarjan1975]. It is also an inverse of a form of Ackermann's function, it does not grow with $m$, and like $\alpha(n)$ it is at most a small constant for all practical $m$ and $n$.

A pointer algorithm keeps the sets in nodes that point to other nodes. Each element has a node, and a find must follow pointers from the node of the element to the node of the name of its set. The forests of this chapter are pointer algorithms. Tarjan's theorem needs a condition called separability, which roughly says that the nodes of different sets do not point to each other. All the forests of this chapter satisfy it.

::: theorem thm:dsu-lower-bound (Lower bounds for disjoint sets) {lean="none: this library has no separable pointer algorithms and no cell probe model yet"}
1. Each separable pointer algorithm for the disjoint-set problem needs $\Omega(m \, \alpha(m, n))$ steps for some sequence of $n - 1$ unions and $m \geq n$ finds on $n$ elements [@tarjan1979].
2. In the cell probe model with cells of $\log_2 n$ bits, each disjoint-set structure needs $\Omega(m \, \alpha(m, n))$ cell probes for some sequence of $m \geq n$ operations on $n$ elements [@fredman1989].
:::

The cell probe model counts only the reads and writes of memory cells, and the rest of the computation is free. So the second bound holds for all structures on a word RAM with words of $\log_2 n$ bits, including those that compute addresses by arithmetic. Tarjan's paper of 1975 also proves the upper bound $O(m \, \alpha(m, n))$ for $m \geq n$ [@tarjan1975], the sharper form of @thm:dsu-alpha. So union by rank with path compression is optimal up to a constant factor.

The proofs of the lower bounds construct hard sequences of unions and finds, and they take many pages. R. Seidel and M. Sharir found a shorter proof of the upper bound in 2005 [@seidel2005]. It splits the forest into a top part and a bottom part by rank, and it bounds the cost of the finds in each part by a recurrence. That analysis is called top-down. Repeated splits lead to the same $O(m \, \alpha(n))$ bound.

::: check chk:dsu-lower-bounds
1. Run path halving from $x_0$ on the path $x_0, x_1, \dots, x_5$ with the root $x_5$. Which parents change?
2. Why does the bound of @thm:dsu-lower-bound not contradict the bound $O(1)$ for one find in the lists of @sec:dsu-problem?
3. Does the cell probe model count the comparisons of ranks?
:::
