---
title: Computing
---

We now turn the construction of @sec:tstb-majorization into a program and compare its result with the exact number of deletions. The code is in `examples/D7/stability`. A graph with at most 32 vertices is an array of numbers, and the bits of the number for $v$ give the set $N(v)$.

## The partition as an algorithm

::: algorithm alg:tstb-partition (Partition by vertices of largest degree)
Input: a graph $G$ on a finite vertex set $V$.

1. let $U = V$ and $i = 0$
2. while $U \ne \emptyset$: let $i \leftarrow i + 1$, and choose $x_i \in U$ with the most neighbors in $U$
3. let $V_i = U \setminus N(x_i)$, let $U \leftarrow U \cap N(x_i)$, and go back to step 2
4. return $V_1, \dots, V_i$
:::

If $G$ has no $K_{r+1}$, then the loop runs at most $r$ times. By @eq:tstb-inner at most $t_r(n) - e(G)$ edges of $G$ lie inside the parts. With an adjacency matrix one round needs at most $n^2$ lookups to find the degrees in $U$, so the whole algorithm needs at most $r n^2$ of them. In Go the loop is short, because the operation `&` is the intersection of two sets.

```go file=examples/D7/stability/stability.go region=partition
for u := g.all(); u != 0; {
    best, x := -1, 0
    for t := u; t != 0; t &= t - 1 {
        v := bits.TrailingZeros32(t)
        if d := bits.OnesCount32(g[v] & u); d > best {
            best, x = d, v
        }
    }
    parts = append(parts, u&^g[x])
    u &= g[x]
}
```

::: example ex:tstb-run (A run on 8 vertices)
Let $G$ have the vertices $0, \dots, 7$, and let $i$ be adjacent to $i - 1$, $i + 1$ and $i + 4$ modulo 8. Each vertex has degree 3, so $m = 12$. There is no triangle: no three of the numbers $\pm 1, 4$, with repetition, have a sum divisible by 8. We take the smallest vertex when several are possible.

1. $U = V$. All degrees are 3, so $x_1 = 0$, with $N(0) = \{1, 4, 7\}$. Then $V_1 = \{0, 2, 3, 5, 6\}$ and $U = \{1, 4, 7\}$.
2. There is no edge inside $\{1, 4, 7\}$, so all degrees in $U$ are 0 and $x_2 = 1$. Then $V_2 = \{1, 4, 7\}$ and $U = \emptyset$. The algorithm stops.

The edges inside $V_1$ are $23$, $56$ and $26$, and $V_2$ has none. So 3 deletions are enough. The bound of @thm:tstb-furedi is $16 - 12 = 4$, and @eq:tstb-inner is $12 + 3 \le 5 \cdot 3 \le 16$. The bound of @thm:tstb-efps is $\min(6, 12 - \frac{4 \cdot 144}{64}) = 3$.

The true number is 2. With the sides $\{0, 2, 5, 7\}$ and $\{1, 3, 4, 6\}$ only the edges $07$ and $34$ lie inside a side. One deletion is not enough. For each $i$ the vertices $i, i + 1, i + 2, i + 3, i + 4$ form a 5-cycle. An edge $\{i, i + 1\}$ lies in 4 of these 8 cycles and an edge $\{i, i + 4\}$ in 2, so a 5-cycle survives each single deletion.
:::

So the algorithm is fast and has a guarantee, but it does not find the best partition. The graph of the example looks the same from each vertex, so another choice of $x_1$ would not help.

## The exact number of deletions

To find the least number of deletions we have to compare all partitions of $V$ into two sides. This is a [[max-cut|maximum cut]] problem, and no fast method is known for all graphs. For $n \le 20$ or so we can try all $2^{n-1}$ partitions. The program visits them in an order in which one vertex changes its side in each step. If $v$ changes its side, then the edges from $v$ to its old side stop lying inside a side, and the edges to its new side begin to do so. So we do not have to count again.

```go file=examples/D7/stability/stability.go region=distance
inner, s := g.Edges(), uint32(0)
least, side = inner, s
for i := uint32(1); i < 1<<(len(g)-1); i++ {
    v := bits.TrailingZeros32(i)
    same := g[v] & s
    if s>>v&1 == 0 {
        same = g[v] &^ s
    }
    inner += bits.OnesCount32(g[v]) - 2*bits.OnesCount32(same)
    s ^= 1 << v
    if inner < least {
        least, side = inner, s
    }
}
```

Here `s` is one side, `inner` is the number of edges inside the two sides, and `same` is the set of the neighbors of $v$ on the old side.

## All small triangle-free graphs

The function `TriangleFree` lists the triangle-free graphs with $n$ vertices, one from each isomorphism class. It adds one vertex after the other, and the neighborhood of a new vertex must be an independent set. The table shows what we get from these lists.

| $n$ | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- |
| triangle-free graphs | 14 | 38 | 107 | 410 | 1897 | 12172 |
| bipartite graphs | 13 | 35 | 88 | 303 | 1119 | 5479 |

For $n = 5$ the only triangle-free graph that is not bipartite is the pentagon. For $n = 10$ more than half of the graphs are not bipartite, but most of them are close to a bipartite graph. `Table(10)` gives the dots in @fig:tstb-landscape, one maximum for each number of edges. The largest value is 4, and it occurs only for $m = 20$. The conjecture of Erdős says that the value is at most $\frac{100}{25} = 4$, so for $n = 10$ the search proves the conjecture. @exr:tstb-compute-distance does the same for the smaller $n$.

::: check chk:tstb-computing
1. Run @alg:tstb-partition by hand on the pentagon with one more vertex that is joined to one vertex of the pentagon. How many edges lie inside the parts?
2. The algorithm can run on every graph. What do the vertices $x_1, x_2, \dots$ form, and what does their number say about $G$?
3. Why does `Distance` need only $2^{n-1}$ steps and not $2^n$?
:::
