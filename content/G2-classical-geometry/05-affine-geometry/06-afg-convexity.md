---
title: Convex sets
---

In this section $\mathcal{A}$ is an affine space over $\mathbb{R}$ of dimension $n$, such as $\mathbb{R}^n$. The segment from $P$ to $Q$ is the set of the points $(1 - t) P + t Q$ with $0 \le t \le 1$.

A set $C$ of points is [convex]{.idx sub="set"} if it contains the segment between each two of its points. An affine combination $\sum_i \lambda_i P_i$ with all $\lambda_i \ge 0$ is a [convex combination]{.idx}. Discs, half-planes and affine subspaces are convex, and an intersection of convex sets is convex.

::: proposition prop:afg-convex-combinations (Convex sets and combinations)
A convex set contains each convex combination of its points.
:::

::: proof
By induction on the number $k$ of points. Let $X = \sum_{i=1}^{k} \lambda_i P_i$ with $\lambda_i \ge 0$ and $\lambda_k < 1$, and let $s = 1 - \lambda_k$. Then $Y = \sum_{i < k} (\lambda_i / s) P_i$ is a convex combination of $k - 1$ points, so $Y \in C$, and $X = sY + (1 - s) P_k$ lies on the segment from $Y$ to $P_k$. If $\lambda_k = 1$, then $X = P_k$.
:::

::: lean prop:afg-convex-combinations
:::

::: definition def:afg-convex-hull (Convex hull)
The **convex hull** $\operatorname{conv} X$ of a set $X$ of points is the intersection of all convex sets that contain $X$.
:::

::: lean def:afg-convex-hull
:::

By @prop:afg-convex-combinations, $\operatorname{conv} X$ is the set of the convex combinations of points of $X$. An affine map $f$ keeps convex combinations, so $f(\operatorname{conv} X) = \operatorname{conv} f(X)$.

::: theorem thm:afg-caratheodory (Carathéodory's theorem)
Each point of $\operatorname{conv} X$ is a convex combination of at most $n + 1$ points of $X$.
:::

::: lean thm:afg-caratheodory
:::

The proof is @exr:afg-caratheodory. Constantin Carathéodory proved the theorem in 1907 [@caratheodory1907].

## Radon's theorem

::: theorem thm:afg-radon (Radon's theorem)
Each list of $n + 2$ points of $\mathcal{A}$ can be split into two parts whose convex hulls meet.
:::

::: proof
The $n + 1$ vectors $X_i - X_1$, $i \ge 2$, in a space of dimension $n$ are dependent, so $\sum_i c_i X_i = 0$ for weights $c_i$ with sum $0$, not all zero. Let $I$ be the set of the $i$ with $c_i > 0$ and $J$ the rest. Both are nonempty, and
$$ s = \sum_{i \in I} c_i = - \sum_{j \in J} c_j > 0 . $$
Move the terms of $J$ to the other side and divide by $s$:
$$ \sum_{i \in I} \frac{c_i}{s} X_i = \sum_{j \in J} \frac{-c_j}{s} X_j . $$
Both sides are convex combinations, so the point they name lies in both convex hulls.
:::

::: lean thm:afg-radon
:::

The split of the theorem is a [Radon partition]{.idx}. @fig:afg-radon shows the three kinds of partitions of points in the plane.

::: figure fig:afg-radon {fig=g2-afg-radon}
Radon partitions in the plane. (a) One point lies in the triangle of the other three. (b) The two diagonals of a convex quadrilateral cross. (c) In a convex pentagon, a dependence of all five points gives a segment that crosses a triangle.
:::

## Helly's theorem

Three convex sets in the plane can meet two by two and have no common point, as the strips of @fig:afg-helly (a) show.

::: theorem thm:afg-helly (Helly's theorem)
Let $C_1, \dots, C_m$ be convex sets in $\mathcal{A}$ with $m \ge n + 1$. If each $n + 1$ of them have a common point, then all $m$ of them have a common point.
:::

::: proof
By induction on $m$. For $m = n + 1$ the claim is the hypothesis. Let $m \ge n + 2$, and suppose the claim holds for $m - 1$ sets. For each $k$, the $m - 1$ sets other than $C_k$ have a common point $X_k$. There are $m \ge n + 2$ points $X_1, \dots, X_m$, so they are affinely dependent, and the proof of @thm:afg-radon splits the indices into two parts $I$ and $J$ with a point $X$ in $\operatorname{conv} \{ X_i : i \in I \}$ and in $\operatorname{conv} \{ X_j : j \in J \}$.

We show that $X$ lies in each $C_k$. If $k \notin I$, then each $X_i$ with $i \in I$ lies in $C_k$, since $X_i$ lies in all sets except possibly $C_i$. As $C_k$ is convex, it contains $\operatorname{conv} \{ X_i : i \in I \}$, and so $X$. If $k \in I$, then $k \notin J$, and the same argument with $J$ shows $X \in C_k$.
:::

::: lean thm:afg-helly
:::

::: figure fig:afg-helly {fig=g2-afg-helly}
Helly's theorem in the plane. (a) Three strips meet two by two, but no point lies in all three. (b) Four discs, each three of which meet, so all four meet.
:::

Eduard Helly published it in 1923 [@helly1923], after Johann Radon had proved it in 1921 by the argument above [@radon1921].

::: check chk:afg-convexity
1. Is the set $\{ (x, y) : xy \ge 1, \ x > 0 \}$ convex? Is $\{ (x, y) : xy \ge 1 \}$?
2. Find a Radon partition of the points $(0, 0)$, $(2, 0)$, $(0, 2)$, $(2, 2)$.
3. Four convex sets in the plane are given, and each three of them have a common point. Must all four have a common point? Is the same true for four convex sets in space?
:::
