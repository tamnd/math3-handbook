---
title: The cover time
---

How long does a walk need to visit every vertex of a graph?

::: definition def:rwg-cover-time (Cover time) {lean="none: planned for Math3/D15/Ch05RandomWalks.lean"}
The **cover time** of the walk is $\tau_{\mathrm{cov}} = \min\{t \ge 0 : \{X_0, \dots, X_t\} = V\}$, the first time at which every vertex has been visited. Its mean from $u$ is $t_{\mathrm{cov}}(u) = \mathbb{E}_u \tau_{\mathrm{cov}}$, and $t_{\mathrm{cov}}(G) = \max_u t_{\mathrm{cov}}(u)$.
:::

The cover time is at least each hitting time: $t_{\mathrm{cov}}(u) \ge H(u, v)$ for every $v$. It is also finite, by the next proposition. Its proof walks around a [[spanning-tree|spanning tree]], which exists because $G$ is connected.

::: proposition prop:rwg-cover-upper (Cover time and a spanning tree) {lean="none: planned for Math3/D15/Ch05RandomWalks.lean"}
For each vertex $u$ of $G$, $t_{\mathrm{cov}}(u) \le 2m(n - 1)$.
:::

::: proof
Let $T$ be a spanning tree of $G$. It has $n - 1$ edges. First we show that $T$ has a closed walk $u = v_0, v_1, \dots, v_{2n-2} = u$ that uses each edge of $T$ exactly once in each direction. We use induction on the number of vertices of $T$. A tree with one vertex has the walk $v_0 = u$ of length $0$. A tree with at least two vertices has at least two leaves, so it has a leaf $\ell \ne u$. Let $p$ be its neighbour. By induction, the tree $T - \ell$ has such a walk from $u$. This walk visits $p$, since a walk that crosses each edge visits each vertex. Insert $\ell, p$ right after one visit to $p$. The new walk uses the edge $p\ell$ once in each direction, and it has $2(n - 2) + 2 = 2n - 2$ steps.

Now let the random walk start at $u$. Let $S_0 = 0$, and for $i = 1, \dots, 2n - 2$ let $S_i$ be the first time after $S_{i-1}$ at which the walk is at $v_i$. Each $S_i$ is a stopping time. At the time $S_{2n-2}$ the walk has visited $v_0, \dots, v_{2n-2}$, which are all the vertices. So $\tau_{\mathrm{cov}} \le S_{2n-2}$. By the strong Markov property (@thm:mkv-strong-markov) at $S_{i-1}$, the walk after $S_{i-1}$ is a walk from $v_{i-1}$, so $\mathbb{E}_u[S_i - S_{i-1}] = H(v_{i-1}, v_i)$. Each tree edge $xy$ appears once as a step from $x$ to $y$ and once as a step from $y$ to $x$. By @prop:rwg-edge-commute,
$$ t_{\mathrm{cov}}(u) \le \sum_{i=1}^{2n-2} H(v_{i-1}, v_i) = \sum_{xy \in T} C(x, y) \le (n - 1) \cdot 2m . $$
:::

Two examples show how good the bound is.

::: example ex:rwg-path (The path)
Take the path with the vertices $0, 1, \dots, n$, so it has $n + 1$ vertices. Let $h(k) = H(k, n)$. By @eq:rwg-first-step, $h(n) = 0$, $h(0) = 1 + h(1)$, and
$$ h(k) = 1 + \tfrac{1}{2}\bigl(h(k - 1) + h(k + 1)\bigr) \qquad (0 < k < n) . $$
The function $h(k) = n^2 - k^2$ satisfies these equations. Indeed $(k - 1)^2 + (k + 1)^2 = 2k^2 + 2$, so the right side is $1 + n^2 - k^2 - 1$. Also $1 + h(1) = 1 + n^2 - 1 = n^2 = h(0)$. By @lem:rwg-maximum the solution is unique, so $H(k, n) = n^2 - k^2$.

A walk from $k$ to $n$ must pass $k + 1$, so the strong Markov property gives $H(k, k + 1) = h(k) - h(k + 1) = 2k + 1$. The cover time from an end is $H(0, n) = n^2$, half of the bound $2n^2$ of @prop:rwg-cover-upper.
:::

On the complete graph $K_n$ every step goes to a uniform vertex other than the current one. Then the cover time is a coupon collector problem (@prop:coupon-collector). Write $H_k = 1 + \frac{1}{2} + \dots + \frac{1}{k}$ for the harmonic numbers.

::: example ex:rwg-complete (The complete graph)
Let $n \ge 2$. While exactly $i$ vertices have been visited, with $1 \le i \le n - 1$, the walker stands on one of them. Its next step goes to one of the $n - 1$ other vertices, uniformly, and $n - i$ of them are new. So, given the past, each step finds a new vertex with probability $(n - i)/(n - 1)$. The number of steps until a new vertex is found has a geometric law with the mean $(n - 1)/(n - i)$. Sum over $i$:
$$ t_{\mathrm{cov}}(K_n) = \sum_{i=1}^{n-1} \frac{n - 1}{n - i} = (n - 1) H_{n-1} . $$
For $n = 5$ this is $4 \cdot \frac{25}{12} = \frac{25}{3}$, and for $n = 10$ it is $9 \cdot \frac{7129}{2520} = \frac{7129}{280} = 25.46$. @thm:rwg-matthews gives a bound that is exact here.
:::

The program computes cover times exactly by first steps on the pairs of a visited set and a position. The tests check @ex:rwg-complete for $n \le 9$.

The cycle $C_n$ lies between the two examples. It has $m = n$, and its cover time is $n(n - 1)/2$ (@exr:rwg-cycle-cover). So the cover time can be of order $n\log n$, of order $n^2$ or, as we see in @sec:rwg-commute, of order $n^3$.

::: check chk:rwg-cover

1. On the path $0, 1, 2, 3$, find $H(1, 3)$ and $H(3, 0)$ from @ex:rwg-path.
2. In the proof of @prop:rwg-cover-upper, write down the closed walk for the star with the centre $u$ and the leaves $a$, $b$ and $c$.
:::
