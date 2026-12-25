---
title: Affine subspaces
---

A line is a point together with a direction. In this section $\mathcal{A}$ is an affine space over $V$, and a subspace of $V$ is a [[subspace]] in the sense of A1.

::: definition def:afg-affine-subspace (Affine subspace)
An **affine subspace** of $\mathcal{A}$ is a set
$$ S = P + W = \{ P + w : w \in W \} , $$
where $P$ is a point and $W$ is a subspace of $V$. The space $W$ is the direction of $S$, and $\dim S = \dim W$. An affine subspace of dimension $0$, $1$ or $2$ is a point, a line or a plane. If $\dim \mathcal{A} = n$, an affine subspace of dimension $n - 1$ is a [hyperplane]{.idx}.
:::

::: lean def:afg-affine-subspace
:::

The direction $W$ is the set of the differences $Q - R$ with $Q, R \in S$. The solutions of $Mx = b$ form an affine subspace of $F^n$ with the direction $\{ x : Mx = 0 \}$, if there are any.

::: proposition prop:afg-subspace-combinations (Subspaces and combinations)
A nonempty set $S$ of points is an affine subspace exactly when it contains each affine combination of each finite list of its points.
:::

::: proof
Let $S = P + W$ and $X_i = P + w_i$. If $\sum_i \lambda_i = 1$, then $\sum_i \lambda_i X_i = P + \sum_i \lambda_i w_i$ lies in $S$. Conversely, let $S$ hold the affine combinations of its points, fix $P \in S$, and let $W = \{ Q - P : Q \in S \}$. For $Q, R \in S$ and $t \in F$,
$$ (Q - P) + (R - P) = (Q + R - P) - P , \qquad t (Q - P) = \bigl( t Q + (1 - t) P \bigr) - P . $$
The points $Q + R - P$ and $tQ + (1 - t)P$ are affine combinations of points of $S$, so both vectors lie in $W$. Thus $W$ is a subspace, and $S = P + W$.
:::

::: lean prop:afg-subspace-combinations
:::

So an intersection of affine subspaces is empty or an affine subspace.

## Parallel subspaces

::: definition def:afg-parallel (Parallel subspaces)
**Parallel affine subspaces** are two affine subspaces whose directions $W$ and $U$ satisfy $W \subseteq U$ or $U \subseteq W$.
:::

::: lean def:afg-parallel
:::

Two lines are parallel when they have the same direction, as $\ell$ and $m$ in @fig:afg-parallel. Parallel subspaces with $W \subseteq U$ are disjoint or nested: if $X$ lies in both, then $X + W \subseteq X + U$. Through each point $Q$ passes exactly one affine subspace $Q + W$ with the direction $W$. So $F^2$ is an affine plane in the sense of @def:hax-affine-plane for each field $F$.

::: figure fig:afg-parallel {fig=g2-afg-parallel width=0.6}
Two parallel planes. The lines $\ell$ and $m$ in the two planes are parallel, and the lines $\ell$ and $n$ are skew.
:::

## The affine span and affine independence

::: definition def:afg-span (Affine span)
The **affine span** $\operatorname{aff} X$ of a nonempty set $X$ of points is the intersection of all affine subspaces that contain $X$.
:::

::: lean def:afg-span
:::

By @prop:afg-subspace-combinations, $\operatorname{aff} X$ is the set of the affine combinations of finite lists of points of $X$. If $X = \{ P_0, \dots, P_k \}$, then $\operatorname{aff} X = P_0 + \operatorname{span}(P_1 - P_0, \dots, P_k - P_0)$, with the [[span]] of A1.

::: definition def:afg-affine-independent (Affine independence and affine bases)
The points $P_0, \dots, P_k$ are **affinely independent** if the vectors $P_1 - P_0, \dots, P_k - P_0$ are linearly independent. An **affine basis** of $\mathcal{A}$ is a list of affinely independent points whose affine span is $\mathcal{A}$.
:::

::: lean def:afg-affine-independent
:::

If $\sum_i \lambda_i = 0$, then $\sum_i \lambda_i P_i = \sum_{i \ge 1} \lambda_i (P_i - P_0)$. So the points are affinely independent exactly when $\sum_i \lambda_i P_i = 0$ with $\sum_i \lambda_i = 0$ forces all $\lambda_i = 0$, and the choice of $P_0$ does not matter. An affine basis of a space of dimension $n$ has $n + 1$ points, as in @thm:afg-barycentric-unique.

## The join of two subspaces

The join $S \vee T$ of two affine subspaces is $\operatorname{aff}(S \cup T)$. We use the sum $W + U$ of two subspaces, with $\dim(W + U) = \dim W + \dim U - \dim(W \cap U)$ from A1.

::: theorem thm:afg-join-dimension (Dimension of the join)
Let $S = P + W$ and $T = Q + U$ be affine subspaces. Then
$$ \dim (S \vee T) = \begin{cases} \dim(W + U) & \text{if } S \cap T \ne \emptyset , \\ \dim(W + U) + 1 & \text{if } S \cap T = \emptyset . \end{cases} $$
:::

::: proof
First, $S$ and $T$ meet exactly when $Q - P \in W + U$. If $X$ lies in both, then $Q - P = (X - P) - (X - Q)$ is in $W + U$. If $Q - P = w - u$ with $w \in W$ and $u \in U$, then $P + w = Q + u$ lies in both.

Let $D = W + U + F (Q - P)$. We show $S \vee T = P + D$. The set $P + D$ is an affine subspace. It contains $S = P + W$, and it contains $T$, since $Q + u = P + (Q - P) + u$. Conversely, an affine subspace that contains $S$ and $T$ has the form $P + D'$. Its direction $D'$ contains $W$, the vector $Q - P$, and $(Q + u) - P$ for each $u \in U$, so it contains $U$ and $D'$ contains $D$.

So $\dim(S \vee T) = \dim D$, which is $\dim (W + U)$ when $Q - P \in W + U$ and $\dim(W + U) + 1$ otherwise.
:::

::: lean thm:afg-join-dimension
:::

::: corollary cor:afg-lines-planes (Lines and planes) {lean="none: this library has not stated it yet"}
1. Two lines in an affine plane are equal, parallel, or meet in one point.
2. Two planes in an affine space of dimension $3$ are equal, parallel, or meet in a line.
3. In an affine space of dimension $3$, two lines that do not meet and are not parallel span the whole space.
:::

::: proof
(1) Let the lines $\ell$ and $m$ have the directions $W$ and $U$ and be disjoint. Then $\dim(W + U) + 1 \le 2$, so $W + U$ has dimension $1$, and $W = U$. (2) The same count for disjoint planes gives $W = U$. If they meet and differ, $\dim(W \cap U) = 2 + 2 - 3 = 1$. (3) Here $\dim(W + U) = 2$, so the join has dimension $3$.
:::

The lines of part (3) are [skew lines]{.idx}, as $\ell$ and $n$ in @fig:afg-parallel.

::: check chk:afg-subspaces
1. Find the direction and the dimension of the set of solutions of $x + y + z = 1$ in $\mathbb{R}^3$.
2. Are the points $(1, 0, 0)$, $(0, 1, 0)$, $(0, 0, 1)$ and $(1, 1, -1)$ of $\mathbb{R}^3$ affinely independent?
3. The line $\ell$ through $(0, 0, 0)$ with the direction $(1, 0, 0)$ and the line $m$ through $(0, 1, 1)$ with the direction $(0, 1, 0)$ are given in $\mathbb{R}^3$. Do they meet? What is the dimension of $\ell \vee m$?
:::
