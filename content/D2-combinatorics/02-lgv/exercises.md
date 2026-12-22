---
title: Exercises
---

::: exercise exr:lgv-small-matrices {level=1}
1. Find the path matrix and its determinant for the sources $A_1 = (0, 1)$, $A_2 = (1, 0)$ and the sinks $B_1 = (2, 3)$, $B_2 = (3, 2)$ in the lattice.
2. Give each step E at the height $y$ the weight $q^y$ and each step N the weight 1. List the six paths from $(0, 0)$ to $(2, 2)$ with their weights, and find $m\bigl((0, 0), (2, 2)\bigr)$.
:::

::: exercise exr:lgv-bareiss-run {level=1}
Run @alg:lgv-bareiss by hand on the path matrix $M$ of @fig:lgv-path-matrix. Write down the matrix after each step and check that the result is 6.
:::

::: exercise exr:lgv-pascal-matrix {level=1}
Compute $\det \bigl(\binom{i+j}{i}\bigr)_{i,j=0}^{2}$. Then take the sources $(-i, 0)$ and the sinks $(0, j)$ for $i, j = 0, 1, 2$, check that the path matrix is this matrix, and draw a nonintersecting family.
:::

::: exercise exr:lgv-hexagon-count {level=1}
1. Draw the two lozenge tilings of $H(1, 1, 1)$, and the cubes and plane partitions that they show.
2. Count the plane partitions in the $2 \times 2 \times 2$ box by the value of $\pi_{11} + \pi_{12} + \pi_{21} + \pi_{22}$, and check that there are 20 of them.
:::

::: exercise exr:lgv-tableau-small {level=1}
List the semistandard tableaux of shape $(2, 2)$ with entries at most 3, and compare their number with @eq:lgv-tableau-det.
:::

::: exercise exr:lgv-one-row {level=2}
Show that $\operatorname{PP}(1, b, c) = \binom{b + c}{b}$ in two ways: by the path of @prop:lgv-plane-partition-tiling, and by the lozenge tilings of $H(1, b, c)$.
:::

::: exercise exr:lgv-swap-involution {level=2}
1. Show that a path family and its image under the tail swap in the proof of @thm:lgv-lemma have the same set of vertices that lie on two or more paths.
2. Change the rule: let $i$ be as in the proof, let $j$ be the least index such that $P_j$ meets $P_i$, and swap at the last common vertex of $P_i$ and $P_j$. Show that this is not an involution, with three lattice paths.
:::

::: exercise exr:lgv-log-concave {level=2}
1. Show that $\binom{m}{k}^2 \ge \binom{m-1}{k} \binom{m+1}{k}$ for $m > k \ge 0$, so a column of the Pascal triangle is log-concave. Use the sources $(0, 1)$, $(0, 0)$ and the sinks $(k, m - k + 1)$, $(k, m - k)$.
2. Show that $\binom{n}{k} \binom{n}{l} \ge \binom{n}{k-1} \binom{n}{l+1}$ for $1 \le k \le l < n$.
:::

::: exercise exr:lgv-hankel-shifted {level=2 compute=true}
Prove $\det(C_{i+j+1})_{i,j=0}^{n-1} = 1$ with the sources $A_i = (-2i, 0)$ and the sinks $B_j = (2j + 2, 0)$. Then check $\det(C_{i+j+2})_{i,j=0}^{n-1} = n + 1$ for $n \le 4$ by computer.
:::

::: exercise exr:lgv-other-involution {level=3 lean=true}
Prove @thm:lgv-lemma with another involution. Fix a topological order. In a family where two paths meet, let $v$ be the first vertex in this order that lies on two or more paths. Let $i < j$ be the two least indices of paths through $v$, and swap the tails of $P_i$ and $P_j$ at $v$. Show that this map is an involution that keeps the weight and reverses the sign.
:::

::: lean exr:lgv-other-involution
:::

::: exercise exr:lgv-macmahon-two {level=3 compute=true}
Show that for $a = 2$ both sides of @eq:lgv-macmahon equal
$$ \binom{b + c}{b} \frac{(b + c + 1)!}{(b + 1)!\,(c + 1)!} . $$
Check the result against `PlanePartitions` for $b, c \le 6$.
:::

::: exercise exr:lgv-motzkin-hankel {level=3 compute=true}
1. Compute $\det(M_{i+j+1})_{i,j=0}^{n-1}$ for $n \le 12$, and find the pattern.
2. For $n = 2$, find all nonintersecting families for the sources $(0, 0)$, $(-1, 0)$ and the sinks $(1, 0)$, $(2, 0)$ in the Motzkin graph, with their signs.
:::

::: exercise exr:lgv-shape-two-one {level=3}
Show that there are $n(n^2 - 1)/3$ semistandard tableaux of shape $(2, 1)$ with entries at most $n$, by @thm:lgv-tableau-count and by a direct count.
:::

::: exercise exr:lgv-binomial-determinants {level=4 source=gessel1985}
Let $0 \le a_1 < \dots < a_k$ and $0 \le b_1 < \dots < b_k$ be integers. Show that $\det\bigl(\binom{a_i}{b_j}\bigr)_{i,j=1}^{k} \ge 0$, and that it is positive if and only if $b_i \le a_i$ for all $i$.
:::

::: exercise exr:lgv-calissons {level=4 source=david1989}
Show that every lozenge tiling of $H(a, b, c)$ has $ab$, $bc$ and $ca$ lozenges of the three kinds. Then show that any two tilings are joined by a sequence of moves, each of which turns the three lozenges of a small hexagon of side 1 by $180°$.
:::

::: exercise exr:lgv-karlin-mcgregor {level=4 source=karlin1959}
Let $k$ walkers start at the even integers $x_1 < \dots < x_k$. At each time step each walker moves by $+1$ or $-1$, each with the probability $\frac{1}{2}$, independently. Let $p_t(x, y)$ be the probability that one walker goes from $x$ to $y$ in $t$ steps. Show that the probability that the walkers end at $y_1 < \dots < y_k$ at time $t$ and that no two of them are ever at the same place at the same time is $\det\bigl(p_t(x_i, y_j)\bigr)$.
:::
