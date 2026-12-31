---
title: Exercises
---

::: exercise exr:majz-order-five {level=1}
Order the lists $a = (4, 4, 4)$, $b = (6, 4, 2)$, $c = (6, 6, 0)$, $d = (8, 2, 2)$ and $e = (7, 5, 0)$ by majorization. Which pairs are not comparable?
:::

::: exercise exr:majz-transfer-three {level=1}
Run the proof of part 1 of @lem:majz-transfers for $x = (3, 3, 3)$ and $y = (5, 3, 1)$. Write each T-transform as a matrix.
:::

::: exercise exr:majz-birkhoff-three {level=1}
Write $D = \begin{pmatrix} 1/3 & 2/3 & 0 \\ 1/3 & 0 & 2/3 \\ 1/3 & 1/3 & 1/3 \end{pmatrix}$ as a convex combination of permutation matrices.
:::

::: exercise exr:majz-entropy-max {level=1}
Fix $1/3 \le m \le 1$. Among the probability vectors $p$ of length $3$ with largest entry $m$, find those with the largest and the smallest entropy. Hint: find one such vector that is majorized by all the others, and one that majorizes all the others.
:::

::: exercise exr:majz-antisymmetric {level=2}
Let $x \prec y$ and $y \prec x$. Show that $x^\downarrow = y^\downarrow$, so $x$ is a permutation of $y$.
:::

::: exercise exr:majz-variance {level=2}
Let $\bar x = (x_1 + \dots + x_n)/n$. Show that $f(x) = \sum_i (x_i - \bar x)^2$ is Schur-convex on $\mathbb{R}^n$.
:::

::: exercise exr:majz-sum-sorted {level=2}
Show that $x + y \prec x^\downarrow + y^\downarrow$ for all $x, y \in \mathbb{R}^n$.
:::

::: exercise exr:majz-difference {level=2}
Show that $x^\downarrow - y^\downarrow \prec x - y$ for all $x, y \in \mathbb{R}^n$. Hint: reduce to a decreasing $x$. If two entries of $y$ are in the wrong order, exchange them, and show that the new list $x - y$ is a T-transform of the old one.
:::

::: exercise exr:majz-hull {level=2}
Let $y \in \mathbb{R}^n$. Show that the convex hull of the lists $Py$, for all permutation matrices $P$, is the set of all $x$ with $\sum_i x_i = \sum_i y_i$ and $\sum_{i \in I} x_i \le S_{|I|}(y)$ for each nonempty $I \subseteq \{1, \dots, n\}$.
:::

::: exercise exr:majz-esym {level=2}
Show that $e_k$ is Schur-concave on $[0, \infty)^n$. Hint: $\partial_i e_k - \partial_j e_k = (x_j - x_i) e_{k - 2}(x^{(ij)})$ for $k \ge 2$, where $x^{(ij)}$ omits the entries $i$ and $j$. Then add $\varepsilon\mathbf{1}$.
:::

::: exercise exr:majz-caratheodory {level=3}
This exercise improves the bound on the number of permutation matrices in @thm:majz-birkhoff to $(n - 1)^2 + 1$.

1. Show that the real $n \times n$ matrices whose rows and columns all have the sum $0$ form a space of dimension $(n - 1)^2$.
2. Let $D = \sum_{k = 1}^m \theta_kP_k$, a convex combination with $m > (n - 1)^2 + 1$. Find numbers $\lambda_k$, not all $0$, with $\sum_k \lambda_kP_k = 0$ and $\sum_k \lambda_k = 0$, and use them to remove one $P_k$.

This step is the theorem of Carathéodory. In a space of dimension $d$, each point of the convex hull of a set is a convex combination of at most $d + 1$ points of the set.
:::

::: exercise exr:majz-substochastic {level=3}
Let $S$ be doubly substochastic. Show that there is a doubly stochastic $D$ with $S \le D$ entry by entry. Hint: if a row sum is less than $1$, then so is a column sum.
:::

::: exercise exr:majz-regular {level=3 source=konig1916}
Let $M$ be a square matrix with entries in $\{0, 1, 2, \dots\}$ whose rows and columns all have the sum $k > 0$. Show that $M$ is a sum of $k$ permutation matrices.
:::

::: exercise exr:majz-karamata {level=3}
Prove @cor:majz-convex-interval from part 5 of @thm:majz-hlp, without Birkhoff's theorem. Hint: let $\psi$ agree with $\varphi$ at the entries of $x$ and $y$, be linear between them, and continue the end segments to lines. Use @lem:mvt-three-chords. Then prove the converse for the convex functions on $I$.
:::

::: exercise exr:majz-degree {level=4}
A graph on the vertices $1, \dots, n$ is a set of pairs $\{i, j\}$ with $i \ne j$, the edges. The degree $d_i$ is the number of edges that contain $i$. Let $d$ be decreasing, and let $d^*_j$ be the number of $i$ with $d_i \ge j$, for $j = 1, \dots, n$.

1. Show that $\sum_{j \le k} d^*_j = \sum_i \min(d_i, k)$.
2. Count the edges inside $\{1, \dots, k\}$ and those that leave it, and show $S_k(d) \le \sum_{i \le k} \min(d_i, k - 1) + \sum_{i > k} \min(d_i, k)$.
3. Deduce that $d \prec d^*$.
:::

::: exercise exr:majz-lean-t-transform {level=2 lean=true}
Use the set `doublyStochastic ℝ (Fin n)` of Mathlib. Prove in Lean that each permutation matrix is doubly stochastic. Then prove that $tI + (1 - t)P$ is doubly stochastic for each permutation matrix $P$ and each $t \in [0, 1]$.
:::

## Talk about it

- Explain to a friend, with @fig:majz-transfer, why a transfer from a richer person to a poorer one must be at most the difference of the two amounts.
- The lists $(6, 1, 1)$ and $(5, 3, 0)$ are not comparable. Do the variance and the entropy of the probability vectors $p = x/8$ rank them in the same way?
- Small project: with `examples/A17/majorize`, take random doubly stochastic $4 \times 4$ matrices with rational entries, decompose them by the method of @thm:majz-birkhoff, and compare the number of permutation matrices with the bound $(n - 1)^2 + 1 = 10$.
