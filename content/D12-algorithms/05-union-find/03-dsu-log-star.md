---
title: Path compression and the bound log* n
---

A find climbs a path from a node to its root. After the climb, the find knows the root, and it can hang each node of the path directly below the root. This is **path compression**. It at most doubles the cost of the find, and later finds from these nodes take one step.

::: algorithm alg:dsu-find (Find with path compression)
Input: an element $x$ of a disjoint-set forest.

1. set $r = x$
2. while $p(r) \neq r$: set $r = p(r)$
3. while $p(x) \neq r$:
4. $\quad$ set $y = p(x)$, then $p(x) = r$, then $x = y$
5. return $r$
:::

Lines 1 and 2 climb to the root. Lines 3 and 4 climb the path a second time and set each parent to the root. @fig:dsu-compression shows the effect on a path of five nodes. Here is the find in Go:

```go file=examples/D12/unionfind/forest.go region=find
root := x
f.Steps++
for f.parent[root] != root { // climb to the root
    root = f.parent[root]
    f.Steps++
}
for f.parent[x] != root { // path compression: hang each node of the path below the root
    next := f.parent[x]
    f.parent[x] = root
    f.Changes++
    x = next
}
return root
```

::: figure fig:dsu-compression {fig=d12-dsu-compression width=0.9}
A find at $x_0$ before and after path compression. The path $x_0, x_1, x_2, x_3, x_4$ climbs to the root $x_4$, and the subtrees $T_0, \dots, T_3$ hang off it. After the find, each node of the path is a child of the root. The ranks, in the nodes, do not change.
:::

With path compression, the bound of @sec:dsu-rank is still valid, since compression does not change ranks. The bound is now far from tight. The opening figure shows that the mean path of a find stays near 2 nodes for $n = 10^6$. This section proves the bound $O(m \log^{*} n)$ of J. E. Hopcroft and J. D. Ullman [@hopcroft1973b]. @sec:dsu-alpha proves the better bound $O(m \, \alpha(n))$.

## The iterated logarithm

::: definition def:dsu-log-star (Iterated logarithm and tower)
Let $\log_2^{(0)} x = x$ and $\log_2^{(i)} x = \log_2 \log_2^{(i-1)} x$, as long as $\log_2^{(i-1)} x > 0$. The **iterated logarithm** of a real number $x \geq 1$ is
$$ \log^{*} x = \min \{ i \geq 0 : \log_2^{(i)} x \le 1 \} . $$
The tower function is $t(0) = 1$ and $t(j) = 2^{t(j-1)}$ for $j \geq 1$.
:::

::: lean def:dsu-log-star
:::

The iterated logarithm counts how often $\log_2$ must be applied to bring $x$ down to at most 1. The tower starts $1, 2, 4, 16, 65536, 2^{65536}$, and $t(5)$ has 19,729 decimal digits. The two functions are inverse to each other in this sense: $\log^{*} x \le j$ exactly when $x \le t(j)$. To see this, use induction on $j$. The case $j = 0$ is the definition. For $x > 1$, $\log^{*} x = 1 + \log^{*}(\log_2 x)$, and $\log_2 x \le t(j - 1)$ exactly when $x \le t(j)$.

So $\log^{*} x = 4$ for $17 \le x \le 65536$, and $\log^{*} x = 5$ for $65536 < x \le 2^{65536}$. The number of atoms in the observable universe is about $10^{80} < 2^{266}$, so $\log^{*}$ of each number that a computer can hold is at most 5.

## Blocks of ranks

Hopcroft and Ullman cut the ranks into blocks. The rank $r$ lies in the block $B(r) = \log^{*} r$ for $r \geq 1$, and the rank 0 lies in the block 0. So the block 0 is $\{0, 1\}$, and for $j \geq 1$ the block $j$ is the interval from $t(j - 1) + 1$ to $t(j)$. @fig:dsu-rank-blocks shows the first five blocks.

::: figure fig:dsu-rank-blocks {fig=d12-dsu-rank-blocks width=0.9}
The ranks from 0 to 65536 cut into the blocks of $\log^{*}$. The block $j \geq 1$ runs from $t(j - 1) + 1$ to $t(j)$, and the widths of the blocks 2 to 4 follow $\log_2 \log_2$ of the rank. Below each block is the bound $n/t(j)$ on its nodes from @lem:dsu-rank-count, and the bound $t(j)$ on the charges to each node.
:::

By @prop:dsu-rank-properties, each rank is at most $\log_2 n$. For $n \geq 2$, the largest block is then at most $\log^{*}(\log_2 n) = \log^{*} n - 1$, so the ranks use at most $\log^{*} n$ blocks. The block $j \ge 1$ holds few nodes, by @lem:dsu-rank-count:
$$ \sum_{r = t(j-1)+1}^{t(j)} \frac{n}{2^r} < \frac{n}{2^{t(j-1)}} = \frac{n}{t(j)} . $$

::: theorem thm:dsu-log-star (Hopcroft and Ullman) {lean="none: the proof needs the cost of path compression over a sequence of operations, which this library has not stated yet"}
Use union by rank and path compression on $n \geq 2$ elements. Then $m$ operations visit at most $2m(\log^{*} n + 1) + n \log^{*} n$ nodes on their find paths, so they cost $O(m \log^{*} n)$ steps.
:::

::: proof
Each operation does at most two finds, and the rest of each operation costs $O(1)$ steps. Take a find whose path is $x_0, x_1, \dots, x_s$, where $x_s$ is the root. Charge each node of the path either to the find or to the node.

Charge the root $x_s$ and its child $x_{s-1}$ to the find. Charge also each node $x_i$ whose parent $x_{i+1}$ lies in a different block. The ranks grow along the path by @prop:dsu-rank-properties, so the block changes at most $\log^{*} n - 1$ times. So each find has at most $\log^{*} n + 1$ charges, and all finds have at most $2m(\log^{*} n + 1)$.

Charge each other node $x_i$ to the node itself. Such a node and its parent are not roots, and they lie in one block. Path compression makes the root $x_s$ the new parent of $x_i$. The old parent $x_{i+1}$ is not the root, so the rank of the parent of $x_i$ grows by at least 1.

Now count the charges to one node $x$ of rank $r$. Since $x$ is not a root, $r$ stays fixed. Each charge comes when $\mathrm{rank}(p(x))$ lies in the block of $r$, and each charge raises $\mathrm{rank}(p(x))$. The block 0 has 2 ranks, so $x$ gets at most 1 charge if $r$ lies in it. A rank $r$ in the block $j \geq 1$ leaves fewer than $t(j)$ larger ranks in the block, so $x$ gets fewer than $t(j)$ charges.

The nodes that get charges are not roots at the end, and they keep their ranks. By the sum above, the block $j \geq 1$ holds fewer than $n/t(j)$ of them, so they get fewer than $n$ charges in all. The block 0 holds at most $n$ nodes, with at most 1 charge each. There are at most $\log^{*} n$ blocks, so the nodes get at most $n \log^{*} n$ charges. Add the charges to the finds, and use $n \le m$.
:::

The proof does not use the order of the operations. It needs only three facts: ranks grow along paths, few nodes have high ranks, and each charge to a node raises the rank of its parent. The proof of @sec:dsu-alpha uses the same three facts, but measures the growth of the parent's rank with a function that grows much faster than the tower.

::: check chk:dsu-log-star
1. Compute $\log^{*} 3$, $\log^{*} 16$, $\log^{*} 17$ and $\log^{*} 10^{9}$.
2. In which blocks are the ranks 1, 2, 5 and 20?
3. In the proof, why is the root $x_s$ charged to the find, and not to a node?
:::
