---
title: Limits of deletion
---

The Ramsey number $R(3, k)$ is the least $n$ such that each graph on $n$ vertices has a triangle or an independent set of $k$ vertices. A random graph with a small $p$ has few triangles, and the deletion method removes them. We may also remove a vertex from each large independent set, but this costs too much unless such sets are rare. So $p$ must be small for the triangles and large for the independent sets.

::: proposition prop:altr-r3k (Deletion for $R(3, k)$)
For every $k \ge 11$,
$$ R(3, k) > \frac{1}{300} \left( \frac{k}{\ln k} \right)^{3/2} . $$
:::

::: proof
*A graph for each $n$.* Let $n \ge 3$, let $p = n^{-2/3}$, and let $k(n) = \lceil 4 n^{2/3} \ln n \rceil + 1$. Take $G(n, p)$. Let $T$ be the number of triangles, and $J$ the number of independent sets of $k(n)$ vertices. By linearity of expectation,
$$ \mathbb{E}[T] = \binom{n}{3} p^3 \le \frac{n^3 p^3}{6} = \frac{n}{6} . $$
Write $a = k(n)$. A set of $a$ vertices is independent with probability $(1 - p)^{\binom{a}{2}}$, and $\binom{n}{a} \le n^a$, so with $1 - p \le e^{-p}$,
$$ \mathbb{E}[J] \le \left( n \, e^{-p (a - 1)/2} \right)^a . $$
Since $a - 1 \ge 4 n^{2/3} \ln n$, we have $p (a - 1)/2 \ge 2 \ln n$, and the base is at most $1/n$. So $\mathbb{E}[J] \le n^{-a} \le 1/3$. Remove one vertex from each triangle and from each independent $a$-set. The graph that remains has no triangle, no independent set of $a$ vertices, and at least $n - T - J$ vertices. The mean of $n - T - J$ is at least $n - n/6 - 1/3$, which is more than $n/2$. So for some outcome the graph has more than $n/2$ vertices, and $R(3, k(n)) > n/2$.

*From $n$ to $k$.* Let $k \ge 11$. Since $k(3) = 11$, there is a largest $n \ge 3$ with $k(n) \le k$. Then $R(3, k) \ge R(3, k(n)) > n/2$. Since $k(n) > n^{2/3}$, we have $n < k^{3/2}$, and $n + 1 \le 2n \le k^2$. Since $k(n + 1) > k$,
$$ k - 2 < 4 (n + 1)^{2/3} \ln(n + 1) \le 4 \cdot 2^{2/3} n^{2/3} \cdot 2 \ln k < 13 \, n^{2/3} \ln k . $$
For $k \ge 11$ we have $k - 2 > k/2$, so $n^{2/3} > k / (26 \ln k)$. Hence
$$ R(3, k) > \frac{n}{2} > \frac{1}{2 \cdot 26^{3/2}} \left( \frac{k}{\ln k} \right)^{3/2} > \frac{1}{300} \left( \frac{k}{\ln k} \right)^{3/2} . $$
:::

The exponent $3/2$ comes from the balance in the proof. The triangles force $p \le c \, n^{-2/3}$, and then the independent sets force $k \ge c' \, n^{2/3} \ln n$. Without the deletion, the mean number of triangles must be less than 1. That forces $p$ to be of order at most $1/n$, and then a random graph has independent sets of linear size, which gives no useful bound.

## Better bounds

The truth is larger. The local lemma of Chapter 5 gives $R(3, k) \ge c (k / \ln k)^2$, as J. Spencer showed [@spencer1977]. J. H. Kim found the right order $k^2 / \ln k$ in 1995 by a random process with many small steps. The triangle-free process adds random edges one by one and never closes a triangle. T. Bohman used it to prove the same order [@bohman2009], and later work improved the constant. The upper bound $R(3, k) \le (1 + o(1)) k^2 / \ln k$ is due to J. B. Shearer. So the deletion method gives the wrong exponent here. The reason is that it repairs each bad event on its own, and it pays for all of them, while most bad events are far from each other. The local lemma uses this independence.

## What the chapter did not cover

The deletion method has many more uses. It gives lower bounds for the Turán numbers of hypergraphs and for the extremal numbers of bipartite graphs, and it gives sets with no three points in arithmetic progression. Rödl's nibble chooses a small random part of the object in each of many rounds and deletes the conflicts, and it finds almost perfect matchings in hypergraphs. The book of Alon and Spencer [@alon2016, Chapter 3] has more examples, and the book of Molloy and Reed [@molloy2002] uses the nibble for graph colorings.

::: check chk:altr-limits
1. Where does the proof of @prop:altr-r3k use that $p (a - 1)/2 \ge 2 \ln n$?
2. Why is an independent set of the graph that remains also an independent set of the random graph?
3. Compare $(k / \ln k)^{3/2}$ and $(k / \ln k)^2$ for $k = 1000$.
:::
