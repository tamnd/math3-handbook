---
title: Two more proofs
---

Turán's theorem says that a graph with few missing edges has a large clique. Pass to the complement, and it says that a graph with few edges has a large independent set. This section proves the complement form with a random order, and then proves the theorem a fourth time with a quadratic form.

## The Caro-Wei bound

::: theorem thm:tur-caro-wei (The Caro-Wei bound)
Every graph $G$ satisfies
$$ \alpha(G) \ge \sum_{v} \frac{1}{\deg v + 1} . $$
:::

::: lean thm:tur-caro-wei
:::

The sum on the right is the **Caro-Wei bound** of $G$. For $K_n$ it is $n \cdot \frac{1}{n} = 1$, and for a graph with no edges it is $n$; both are exact.

::: proof
Put the vertices in a random order, with all $n!$ orders equally likely. Let $S$ be the set of vertices that come before all their neighbours. If $u$ and $v$ are adjacent, one of them comes first, so they are not both in $S$. So $S$ is independent.

Fix a vertex $v$. The vertex $v$ and its $\deg v$ neighbours appear in the order in some sequence, and each of these $\deg v + 1$ vertices is equally likely to be the first of them. So $v \in S$ with probability $1/(\deg v + 1)$. Let $X_v$ be the indicator of the event $v \in S$. By linearity of expectation (@thm:linearity-expectation-finite),
$$ \mathbb{E}\,|S| = \sum_v \mathbb{E}\, X_v = \sum_v \frac{1}{\deg v + 1} . $$
By @prop:dp-first-moment, some order gives $|S| \ge \mathbb{E}\,|S|$, and this $S$ is an independent set.
:::

@fig:tur-caro-wei shows one order. The proof is a randomized algorithm, and its expected output size is the bound.

::: figure fig:tur-caro-wei {fig=d3-tur-caro-wei width=0.62}
A random order of the eight vertices, written as the numbers 1 to 8. The filled vertices come before all their neighbours. They form an independent set of size 3, above the Caro-Wei bound $\frac{137}{60} \approx 2.28$ of this graph.
:::

::: algorithm alg:tur-caro-wei (The Caro-Wei random order)
Input: a graph $G$.

1. choose an order $v_1, \dots, v_n$ of the vertices at random
2. return the set $S$ of the $v_i$ such that every neighbour of $v_i$ is a $v_j$ with $j > i$
:::

In `examples/D3/extremal` the function `CaroWei` takes the order as input:

```go file=examples/D3/extremal/extremal.go region=carowei
var s []int
for _, v := range order {
    first := true
    for _, w := range g.Neighbors(v) {
        if pos[w] < pos[v] {
            first = false
            break
        }
    }
    if first {
        s = append(s, v)
    }
}
```

The test runs it on all $n!$ orders of random graphs with $n \le 7$. Every output is independent, and the mean of $|S|$ equals the Caro-Wei bound exactly, as the proof says.

::: corollary cor:tur-independence (Average degree)
A graph with $n$ vertices and average degree $d$ has $\alpha(G) \ge \dfrac{n}{d + 1}$.
:::

::: proof
By Cauchy-Schwarz for the vectors with the entries $(\deg v + 1)^{-1/2}$ and $(\deg v + 1)^{1/2}$,
$$ n^2 \le \sum_v \frac{1}{\deg v + 1} \cdot \sum_v (\deg v + 1) = \sum_v \frac{1}{\deg v + 1} \cdot n(d + 1) . $$
Divide by $n(d+1)$ and use @thm:tur-caro-wei.
:::

::: lean cor:tur-independence
:::

## Turán from Caro-Wei

Let $G$ have $n$ vertices, $m$ edges and no $K_{r+1}$. Its complement $\overline{G}$ has $\alpha(\overline{G}) = \omega(G) \le r$. The average degree of $\overline{G}$ is $n - 1 - d$, where $d = 2m/n$ is the average degree of $G$. By @cor:tur-independence,
$$ r \ge \alpha(\overline{G}) \ge \frac{n}{n - d} , $$
so $n - d \ge n/r$, and $m = nd/2 \le \left(1 - \frac{1}{r}\right) \frac{n^2}{2}$. This is the bound of Turán's theorem when $r$ divides $n$. For other $n$ it is slightly weaker than $t_r(n)$, but it comes from a statement about all graphs, not only those with no $K_{r+1}$.

## The Motzkin-Straus theorem

The fourth proof turns the graph into a function. Let $G$ have the vertices $1, \dots, n$ and the adjacency matrix $A$. On the simplex
$$ \Delta = \{ x \in \mathbb{R}^n : x_v \ge 0 \text{ for all } v, \ x_1 + \dots + x_n = 1 \} $$
consider the quadratic form
$$ f(x) = \sum_{uv \in E} x_u x_v = \tfrac{1}{2}\, x^{\mathsf{T}} A x . $$
Think of $x$ as a way to share a unit of weight among the vertices; then $f(x)$ is the weight that the edges collect.

::: theorem thm:tur-motzkin-straus (The Motzkin-Straus theorem) {lean="none: an optimization over the simplex; the proof is long"}
For every graph $G$ with at least one vertex,
$$ \max_{x \in \Delta} f(x) = \frac{1}{2}\left(1 - \frac{1}{\omega(G)}\right) . $$
:::

The lower bound is easy. Put the weight $1/\omega$ on each vertex of a largest clique $K$ and $0$ elsewhere. Then $f(x) = \binom{\omega}{2} / \omega^2 = \frac{1}{2}(1 - 1/\omega)$. The upper bound moves weight between two vertices that are not adjacent, as symmetrization moves edges (@exr:tur-motzkin-straus).

Now let $G$ have no $K_{r+1}$, so $\omega(G) \le r$. Put the weight $1/n$ on every vertex. Then $f(x) = m/n^2$, and the theorem gives $m/n^2 \le \frac{1}{2}(1 - 1/r)$. This is Turán's bound $m \le (1 - 1/r)\, n^2/2$ once more. Chapter 10 returns to this form with the eigenvalues of $A$.

::: check chk:tur-more-proofs
1. Compute the Caro-Wei bound of the star $K_{1,n}$ and compare it with $\alpha(K_{1,n})$.
2. Compute the Caro-Wei bound of $T_r(n)$ when $r$ divides $n$. What is $\alpha(T_r(n))$?
3. Find a point $x \in \Delta$ with $f(x) = \frac{1}{4}$ for the 5-cycle. Is there a point with a larger value?
:::
