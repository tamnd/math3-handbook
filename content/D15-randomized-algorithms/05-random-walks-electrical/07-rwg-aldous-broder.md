---
title: Random spanning trees by walks
---

A [[spanning-tree|spanning tree]] of $G$ is a set of $n - 1$ edges that connects all vertices. Let $\tau(G)$ be the number of spanning trees. The matrix-tree theorem of D3 Chapter 10 computes it (@thm:gmx-matrix-tree): $\tau(G)$ is any cofactor of the Laplacian. A uniform spanning tree is a random spanning tree with the law $1/\tau(G)$ on each tree. The determinant counts the trees, but it does not draw one. A walk can draw one.

The **Aldous-Broder algorithm** has one rule. Run the walk from a vertex $u$ until it has visited all vertices. For each vertex $y \ne u$, keep the edge on which the walk entered $y$ for the first time.

The kept edges form a spanning tree. Each $y \ne u$ has one kept edge to a vertex that the walk saw before $y$. So when we follow the kept edges from $y$, the first visit times go down, and we reach $u$ after at most $n - 1$ steps. Thus the $n - 1$ kept edges connect all vertices, and they form a tree. The number of steps is the time to cover the graph from $u$, so the mean time is $t_{\mathrm{cov}}(u) \le 2m(n - 1)$ by @prop:rwg-cover-upper.

It is not clear that each tree has the same chance. The algorithm and the proof that the tree is uniform are due to Aldous [@aldous1990] and to Broder [@broder1989]. We follow the proof by a walk on rooted trees that runs backwards, as Lyons and Peres give it [@lyonsperes2016].

A rooted tree $(T, r)$ is a spanning tree $T$ and a vertex $r$, the root. We orient each edge of $T$ toward $r$. So each vertex $y \ne r$ has one out-edge, to its parent, and $r$ has none. Let $x_0, x_1, x_2, \dots$ be a walk in $G$ that visits every vertex. Its first-entrance tree $F(x_0, x_1, \dots)$ is the rooted tree with root $x_0$ in which each $y \ne x_0$ has the out-edge $y \to x_{t-1}$, where $t$ is the first time with $x_t = y$. The Aldous-Broder tree is the first-entrance tree of the walk from $u$, without the orientation.

Compare $F(x_0, x_1, \dots)$ with the tree $T' = F(x_1, x_2, \dots)$ of the walk that starts one step later. A vertex $y \notin \{x_0, x_1\}$ has its first visit at the same time in both walks, with the same vertex before it, so it has the same out-edge. In $T'$ the vertex $x_1$ is the root, and in $F(x_0, x_1, \dots)$ it has the out-edge $x_1 \to x_0$. In $F(x_0, x_1, \dots)$ the vertex $x_0$ is the root, and in $T'$ it has an out-edge. So
$$ F(x_0, x_1, \dots) = T' + (x_1 \to x_0) - (\text{the out-edge of } x_0 \text{ in } T') . $$ {#eq:rwg-tree-shift}
This gives a Markov chain on rooted trees. From the state $(T', y)$, choose a uniform random neighbour $x$ of $y$, and go to the state $(T, x)$, where $T = T' + (y \to x) - (\text{the out-edge of } x \text{ in } T')$. Call its transition matrix $Q$. The tree $T$ is a spanning tree rooted at $x$: the out-edge of $x$ is gone, and the new edge sends the old root $y$ to $x$.

::: theorem thm:rwg-aldous-broder (Aldous and Broder) {lean="none: planned for Math3/D15/Ch05RandomWalks.lean"}
Let $G$ be a finite connected simple graph with $n \ge 2$ vertices, and let $u$ be a vertex. Each spanning tree of $G$ is the output of the Aldous-Broder algorithm from $u$ with probability $1/\tau(G)$.
:::

::: proof
*A stationary law.* Let $\nu(T, r) = d(r)/(2m\tau(G))$. These numbers sum to $1$, since $\sum_r d(r) = 2m$. Fix a state $(T, x)$, and find the states $(T', y)$ from which $Q$ goes to it. By the rule, $y \to x$ is an edge of $T$, and $T' = T - (y \to x) + (x \to w)$, where $w$ is a neighbour of $x$. For $T'$ to be a tree, $w$ must lie in the part of $T - (y \to x)$ that contains $y$, that is, in the branch of $y$ below $x$. Conversely, each such pair gives a predecessor. Since $x$ is the root of $T$, each neighbour $w$ of $x$ lies in exactly one branch below $x$, and this branch fixes $y$. So $(T, x)$ has exactly $d(x)$ predecessors $(T'_w, y_w)$, one for each neighbour $w$ of $x$. The step from $(T'_w, y_w)$ has probability $1/d(y_w)$. So
$$ (\nu Q)(T, x) = \sum_{w \sim x}\frac{d(y_w)}{2m\tau(G)}\cdot\frac{1}{d(y_w)} = \frac{d(x)}{2m\tau(G)} = \nu(T, x) . $$

*$Q$ is irreducible.* Let $(T, y)$ and $(T^*, x)$ be two states. The closed walk around $T^*$ in the proof of @prop:rwg-cover-upper starts at $x$, visits every vertex, and enters each vertex $z \ne x$ first from its parent in $T^*$. Extend it by a path in $G$ to a neighbour of $y$, and call the result $w_0 = x, w_1, \dots, w_M$. Run $Q$ from $(T, y)$ with the neighbours $w_M, w_{M-1}, \dots, w_0$, which has positive probability. By @eq:rwg-tree-shift, read from right to left, the state after these $M + 1$ steps is the first-entrance tree of a walk $w_0, w_1, \dots, w_M, y, \dots$, rooted at $w_0 = x$. This tree is $T^*$, since $w_0, \dots, w_M$ already visit every vertex. So $Q$ is irreducible, and $\nu$ is its only stationary law by @thm:stationary-exists-unique.

*A second stationary law.* Let $X_0, X_1, \dots$ be the walk with $X_0$ drawn from $\pi(x) = d(x)/2m$, which is stationary by @prop:rwg-stationary. The walk visits every vertex with probability $1$, since its cover time is finite. Let $F_t = F(X_t, X_{t+1}, \dots)$. The law of $(X_t, X_{t+1}, \dots)$ does not depend on $t$, so the law $\mu$ of $(F_t, X_t)$ does not depend on $t$. By @eq:rwg-tree-shift, $(F_t, X_t)$ is the result of a step of the rule above from $(F_{t+1}, X_{t+1})$ with the neighbour $X_t$. Given $X_{t+1} = y$ and the whole future $X_{t+2}, X_{t+3}, \dots$, the past and the future are independent, so for $x \sim y$
$$ \mathbb{P}(X_t = x \mid X_{t+1} = y, X_{t+2}, \dots) = \frac{\pi(x)P(x, y)}{\pi(y)} = \frac{1/(2m)}{d(y)/(2m)} = \frac{1}{d(y)} . $$
So the neighbour is uniform, and it is independent of $F_{t+1}$ given $X_{t+1}$. Hence $\mu = \mu Q$, and $\mu = \nu$.

*The end.* We have $\mathbb{P}(F_0 = T, X_0 = u) = d(u)/(2m\tau(G))$ for every spanning tree $T$, and $\mathbb{P}(X_0 = u) = d(u)/2m$. Divide: $\mathbb{P}(F_0 = T \mid X_0 = u) = 1/\tau(G)$. Given $X_0 = u$, the walk is the walk from $u$, and $F_0$ is its Aldous-Broder tree with the edges oriented.
:::

The tests draw trees on small graphs and compare the shares with $1/\tau(G)$. The drawback of the algorithm is its time: on the lollipop graph the cover time is of order $n^3$.

::: check chk:rwg-aldous-broder

1. The walk $0, 1, 0, 3, 2$ on $C_4$ has covered the graph. Which tree does the algorithm return?
2. In the proof, why does the root of $(F_t, X_t)$ move from $X_{t+1}$ to $X_t$, against the direction of time?
:::
