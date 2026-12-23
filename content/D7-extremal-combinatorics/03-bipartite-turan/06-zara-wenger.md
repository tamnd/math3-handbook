---
title: Graphs from points and lines
---

We want graphs with about $n^{1 + 1/k}$ edges and without $C_{2k}$. For $k = 2$ the points and lines of a plane do this. In a space of higher dimension the points and *all* lines have too many cycles, since each plane in the space has its triangles. R. Wenger found that a few directions are enough [@wenger1991]. We describe his graphs with points and lines.

## The construction

Let $p$ be a prime and $k \ge 2$. The points are the $p^k$ vectors of $\mathbb{F}_p^k$. For $z \in \mathbb{F}_p$ let
$$ \gamma(z) = (1, z, z^2, \dots, z^{k-1}) . $$
A line with the direction $\gamma(z)$ is a set $\{x + t \, \gamma(z) : t \in \mathbb{F}_p\}$ with a point $x$. Each line has $p$ points, and through each point there is one line for each of the $p$ directions. So there are $p^{k-1}$ lines for each direction, and $p^k$ lines altogether. The graph $W_k(p)$ has the points and the lines as its vertices, and a point is adjacent to the lines through it. @fig:zara-wenger shows the lines for $k = 2$ and $p = 3$.

::: figure fig:zara-wenger {fig=d7-zara-wenger width=1}
The nine points of $\mathbb{F}_3^2$ and the lines with the directions $(1, 0)$ in (a), $(1, 1)$ in (b) and $(1, 2)$ in (c). Each panel has three lines, drawn with three styles. A line that leaves the square comes back on the opposite side. The direction $(1, 2)$ is the same as $(1, -1)$, since $2 = -1$ modulo 3. The direction $(0, 1)$ is not used.
:::

::: theorem thm:zara-wenger (Points and lines without short cycles)
Let $p$ be a prime and $k \ge 2$. The graph $W_k(p)$ is bipartite, it has $2 p^k$ vertices, every vertex has degree $p$, and there are $p^{k+1}$ edges. For $j \in \{2, 3, 5\}$ with $j \le k$ it has no cycle $C_{2j}$.
:::

A cycle in the graph is a closed walk in space whose steps have the given directions. Directions that are independent cannot cancel each other. So each direction must occur at least twice, and for a short odd number of steps there is no room for this.

::: proof
The counts are above: each of the $p^k$ points has degree $p$, and so has each of the $p^k$ lines.

*Independence.* Let $w_1, \dots, w_r$ be different elements of $\mathbb{F}_p$ with $r \le k$, and let $s_1 \gamma(w_1) + \dots + s_r \gamma(w_r) = 0$ with $s_i \in \mathbb{F}_p$. The coordinates of this equation say that $\sum_i s_i w_i^h = 0$ for $h = 0, \dots, k - 1$. So $\sum_i s_i f(w_i) = 0$ for each polynomial $f$ of degree at most $k - 1$. Take $f(X) = \prod_{l \ne i} (X - w_l)$, which has degree $r - 1$. Only the term $s_i f(w_i)$ is left, and $f(w_i) \ne 0$. So $s_i = 0$ for each $i$.

*A cycle.* Let a cycle of length $2j$ with $2 \le j \le k$ pass through the points $x_1, \dots, x_j$ and the lines $L_1, \dots, L_j$, such that $L_i$ contains $x_i$ and $x_{i+1}$, with indices modulo $j$. Let $\gamma(z_i)$ be the direction of $L_i$. Then $x_{i+1} - x_i = t_i \, \gamma(z_i)$ with $t_i \ne 0$. The sum of all differences is zero:
$$ t_1 \gamma(z_1) + \dots + t_j \gamma(z_j) = 0 . $$ {#eq:zara-closed}
The lines $L_i$ and $L_{i+1}$ are different and share the point $x_{i+1}$, so $z_i \ne z_{i+1}$ for each $i$ modulo $j$. Collect the terms of @eq:zara-closed with the same direction. There are at most $j \le k$ different directions, so by independence the sum of the $t_i$ of each direction is 0. Since no $t_i$ is 0, each value among $z_1, \dots, z_j$ occurs at least twice.

*The cases.* For $j = 2$ the two values $z_1$ and $z_2$ are different, so none occurs twice. For $j = 3$ any two of the three positions are neighbors in the cyclic order, so the three values are different. For $j = 5$ there are at most two different values, since each occurs at least twice. Neighbors have different values, so the two values alternate around a cycle of 5 positions. This is impossible because 5 is odd.
:::

For $j = 4$ the values can alternate, and they do so: $W_k(p)$ contains $C_8$ for every $k \ge 2$ (@exr:zara-eight-cycle). For $j \ge 6$ the values can be of the form $a, b, c, a, b, c$ and similar, so the argument stops there too.

::: example ex:zara-wenger-three (Two graphs)
For $k = 2$ and $p = 3$ there are 9 points, 9 lines, 18 vertices and 27 edges, and there is no $C_4$. In the language of @sec:zara-opening this is a matrix with 9 rows and 9 columns, 27 ones and no rectangle. The largest number is $z(9, 9; 2, 2) = 29$.

For $k = 3$ and $p = 5$ there are 250 vertices and 625 edges, and there is no $C_4$ and no $C_6$. The bound of @thm:zara-bondy-simonovits is $24 \cdot 250^{4/3} \approx 37\,798$. A graph with 250 vertices has at most 31 125 edges, so the bound says nothing for this $n$. The theorem is about the order for large $n$, and its constant is far from the best one.
:::

::: corollary cor:zara-three-orders (The order for three even cycles)
Let $k \in \{2, 3, 5\}$. As $n \to \infty$
$$ \left( 2^{-1 - 1/k} - o(1) \right) n^{1 + 1/k} \le \operatorname{ex}(n, C_{2k}) < 8k \, n^{1 + 1/k} . $$
:::

::: proof
The upper bound is @thm:zara-bondy-simonovits. For $n = 2p^k$ the graph $W_k(p)$ has $p^{k+1} = (n/2)^{1 + 1/k} = 2^{-1 - 1/k} \, n^{1 + 1/k}$ edges. For other $n \ge 2^{k+1}$ take the largest prime $p$ with $2p^k \le n$ and add isolated vertices. As in the proof of @cor:zara-k33, $p \ge (1 - o(1)) (n/2)^{1/k}$.
:::

## What is known for other k

C. T. Benson found graphs of girth 8 and girth 12 with the same orders $n^{4/3}$ and $n^{6/5}$ already in 1966 [@benson1966]. His graph of girth 12 has none of the cycles $C_4, C_6, C_8, C_{10}$, so it is better than $W_5(p)$, which has a $C_8$. It also gives the best known lower bound for $C_8$:
$$ c_1 \, n^{6/5} \le \operatorname{ex}(n, C_8) \le c_2 \, n^{5/4} \qquad (n \ge 2) $$
with constants $c_1, c_2 > 0$. The true exponent for $C_8$ is open. For general $k$ the best known graphs are due to F. Lazebnik, V. A. Ustimenko and A. J. Woldar [@lazebnik1995]. They have girth more than $2k$ and at least a constant times $n^{1 + 2/(3k - 3 + \varepsilon)}$ edges, where $\varepsilon = 0$ for odd $k$ and $\varepsilon = 1$ for even $k$. We state these results without proof.

::: check chk:zara-wenger
1. How many vertices and edges has $W_2(5)$? Compare the number of edges with the bound of @thm:zara-reiman for $n = 25$.
2. Why does the proof need that $j \le k$?
3. The graph $W_5(p)$ has no $C_{10}$. Does it have a $C_6$? Does it have girth more than 10?
:::
