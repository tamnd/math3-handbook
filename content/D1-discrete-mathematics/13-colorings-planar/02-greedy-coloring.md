---
title: The greedy algorithm and the bound Δ + 1
---

An upper bound needs only one coloring, and the easiest way to find one is to color the vertices one at a time and never look back. This is the **greedy coloring**: each vertex in turn takes the least color that none of its colored neighbours has.

## The algorithm

We write $\Delta(G)$ for the largest degree of a vertex of $G$. The vertices are taken in an order $v_1, v_2, \dots, v_n$ that we fix in advance, and the colors are the positive integers.

::: algorithm alg:greedy-coloring (Greedy coloring)
Input: a graph $G$ and an order $v_1, \dots, v_n$ of its vertices.

1. for $i$ from 1 to $n$:
2. $\quad$ let $U$ be the set of the colors of the neighbours of $v_i$ among $v_1, \dots, v_{i-1}$
3. $\quad$ $c(v_i) \gets$ the least positive integer that is not in $U$
4. return $c$
:::

::: lean alg:greedy-coloring
:::

The Go version below numbers the vertices and the colors from 0. A vertex of degree $d$ has at most $d$ colored neighbours, so one of the colors $0, \dots, d$ is free, and the slice `used` has $d + 1$ places.

```go file=examples/D1/coloring/coloring.go region=greedy
c := make([]int, g.N())
for v := range c {
    c[v] = -1 // not colored yet
}
for _, v := range order {
    used := make([]bool, g.Degree(v)+1) // colors 0..deg(v) suffice
    for _, u := range g.Neighbors(v) {
        if c[u] >= 0 && c[u] < len(used) {
            used[c[u]] = true
        }
    }
    k := 0
    for used[k] { // the least free color
        k++
    }
    c[v] = k
}
return c
```

::: theorem thm:greedy-bound (The greedy bound)
For every order of the vertices, @alg:greedy-coloring returns a coloring of $G$ with at most $\Delta(G) + 1$ colors. In particular $\chi(G) \le \Delta(G) + 1$.
:::

::: proof
When the algorithm colors $v_i$, it gives $v_i$ a color that no earlier neighbour has. Take an edge $v_i v_j$ with $i < j$. When $v_j$ is colored, $v_i$ is an earlier neighbour, so $c(v_j) \ne c(v_i)$. So $c$ is a coloring. The set $U$ in step 2 has at most $\deg(v_i) \le \Delta(G)$ elements, so one of the numbers $1, \dots, \Delta(G) + 1$ is not in $U$, and the least free color is at most $\Delta(G) + 1$.
:::

::: lean thm:greedy-bound
:::

The bound is attained by the complete graph $K_n$, which has $\Delta = n - 1$ and $\chi = n$. For many graphs it is far from the truth: a star with $n - 1$ leaves has $\Delta = n - 1$ and $\chi = 2$.

## The order matters

The result of greedy depends on the order, as @fig:greedy-order shows.

::: figure fig:greedy-order {fig=d1-greedy-order width=1.0}
The crown graph on eight vertices: $a_i$ is joined to $b_j$ when $i \ne j$. The small grey numbers give the order of the vertices. (a) In the order $a_1, b_1, a_2, b_2, \dots$ each pair $a_i, b_i$ gets a new color, and greedy uses 4 colors. (b) In the order $a_1, \dots, a_4, b_1, \dots, b_4$ greedy uses 2 colors.
:::

::: example ex:col-crown (The crown graph)
The crown graph on $2m$ vertices has the vertices $a_1, \dots, a_m$ and $b_1, \dots, b_m$, and an edge $a_i b_j$ for each $i \ne j$. It is bipartite, so its chromatic number is 2. In the order $a_1, b_1, a_2, b_2, \dots, a_m, b_m$ the greedy algorithm gives $a_i$ and $b_i$ the color $i$. To see this, suppose it holds for the pairs before $i$. Then $a_i$ sees the colors $1, \dots, i - 1$ on $b_1, \dots, b_{i-1}$, so it takes $i$, and $b_i$ sees the same colors on $a_1, \dots, a_{i-1}$ and takes $i$ too. So greedy uses $m$ colors where 2 suffice.
:::

::: proposition prop:col-good-order (A good order exists)
Every graph $G$ has an order of its vertices for which @alg:greedy-coloring uses exactly $\chi(G)$ colors.
:::

::: proof
Let $k = \chi(G)$ and fix a coloring $c$ with $k$ colors. Order the vertices so that all vertices of color 1 under $c$ come first, then all of color 2, and so on. We prove that greedy gives each vertex $v$ a color at most $c(v)$. Suppose this holds for all vertices before $v$, and let $c(v) = j$. The neighbours of $v$ colored before $v$ have $c$-colors less than $j$, since the class of $v$ is an independent set. By the assumption, greedy gave them colors in $\{1, \dots, j - 1\}$. So at most $j - 1$ colors are blocked for $v$, and the least free color is at most $j$. Thus greedy uses at most $k$ colors, and it cannot use fewer, since $k = \chi(G)$.
:::

::: lean prop:col-good-order
:::

The proof does not help in practice, since it starts from a best coloring, and no fast method is known that finds the chromatic number of every graph. We can only try orders that tend to work well.

## The Welsh-Powell order

A vertex of large degree is hard to color late, when many of its neighbours hold colors. D. Welsh and M. Powell [@welsh1967] proposed to color the vertices in order of decreasing degree.

```go file=examples/D1/coloring/coloring.go region=welshpowell
order := make([]int, g.N())
for v := range order {
    order[v] = v
}
slices.SortStableFunc(order, func(u, v int) int {
    return g.Degree(v) - g.Degree(u) // larger degree first
})
return order
```

::: proposition prop:col-welsh-powell (The Welsh-Powell bound)
Let the vertices be ordered so that $\deg(v_1) \ge \deg(v_2) \ge \dots \ge \deg(v_n)$. Then greedy in this order uses at most
$$ \max_{1 \le i \le n} \min\bigl(\deg(v_i) + 1, \; i\bigr) $$ {#eq:col-welsh-powell}
colors. So $\chi(G)$ is at most this number.
:::

::: proof
When $v_i$ is colored, the set $U$ of step 2 has at most $\deg(v_i)$ elements, and also at most $i - 1$ elements, since only $i - 1$ vertices come before $v_i$. So $c(v_i) \le \min(\deg(v_i), i - 1) + 1$, which is the term for $i$ in @eq:col-welsh-powell.
:::

::: lean prop:col-welsh-powell
:::

The bound is never worse than $\Delta(G) + 1$, and it is better when few vertices have large degree. For the wheel $W_5$ the degrees are $5, 3, 3, 3, 3, 3$, the terms are $1, 2, 3, 4, 4, 4$, and the bound is 4, which is $\chi(W_5)$. @exr:col-random-orders tries many random orders.

::: pitfall pit:col-greedy-optimal (Greedy gives an upper bound, not the answer)
When greedy uses 5 colors, it does not follow that $\chi(G) = 5$: greedy gives only an upper bound. To prove $\chi(G) \ge 5$ you need a separate argument, such as a clique of size 5.
:::

::: check chk:col-greedy
1. Run greedy on the path with vertices $1, 2, 3, 4$ (edges $12, 23, 34$) in the order $1, 4, 2, 3$. How many colors does it use? Give an order that uses 2 colors.
2. What does @thm:greedy-bound give for the Petersen graph, in which each vertex has degree 3?
3. A graph has the degrees $6, 6, 2, 2, 2, 2, 2, 2$. What bound does @eq:col-welsh-powell give?
:::
