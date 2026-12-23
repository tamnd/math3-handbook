---
title: Affine spaces
---

In the [[vector-space]] $\mathbb{R}^2$ the origin is special: it is the zero vector. In the plane of geometry no point is special. You cannot add two points, but the difference $Q - P$ is the vector that moves $P$ to $Q$.

::: definition def:afg-affine-space (Affine space)
Let $V$ be a vector space over a field $F$. An **affine space** over $V$ is a nonempty set $\mathcal{A}$ with a rule that adds a vector to a point: for each point $P$ and each $v \in V$ it gives a point $P + v$. The rule must satisfy three conditions.

1. $P + 0 = P$ for each point $P$.
2. $(P + u) + v = P + (u + v)$ for each point $P$ and all $u, v \in V$.
3. For any two points $P$ and $Q$ there is exactly one $v \in V$ with $P + v = Q$. We write $v = Q - P$.

The elements of $\mathcal{A}$ are points, the space $V$ is the direction of $\mathcal{A}$, and the dimension of $\mathcal{A}$ is $\dim V$.
:::

::: lean def:afg-affine-space
:::

Many books write $\overrightarrow{PQ}$ for $Q - P$.

::: example ex:afg-spaces (Three affine spaces)
1. Each vector space $V$ is an affine space over itself, with $P + v$ the sum in $V$. In particular $F^n$ is an affine space over $F^n$, and $Q - P$ is the difference of the two vectors.
2. If the set $S$ of solutions of a linear system $Mx = b$ is not empty, it is an affine space over the null space $N$ of $M$. A solution plus a vector of $N$ is a solution, and two solutions differ by a vector of $N$.
3. The plane $z = 1$ in $\mathbb{R}^3$ is an affine space over the plane $z = 0$.
:::

For points $P$, $Q$, $R$, condition 2 gives
$$ (Q - P) + (R - Q) = R - P . $$
This is the [Chasles relation]{.idx}. It gives $P - Q = -(Q - P)$.

## Affine combinations

A choice of an origin $O$ turns $\mathcal{A}$ into a copy of $V$, by $P \mapsto P - O$. Some weighted sums of points do not depend on this choice.

::: definition def:afg-affine-combination (Affine combination)
Let $P_1, \dots, P_k$ be points and $\lambda_1, \dots, \lambda_k \in F$ with $\lambda_1 + \dots + \lambda_k = 1$. The **affine combination** of the points with these weights is the point
$$ \lambda_1 P_1 + \dots + \lambda_k P_k = O + \lambda_1 (P_1 - O) + \dots + \lambda_k (P_k - O) , $$
for any point $O$.
:::

::: lean def:afg-affine-combination
:::

::: proposition prop:afg-combination-origin (Affine combinations do not depend on the origin)
If $\lambda_1 + \dots + \lambda_k = 1$, the point $O + \sum_i \lambda_i (P_i - O)$ is the same for each choice of $O$. If $\lambda_1 + \dots + \lambda_k = 0$, the vector $\sum_i \lambda_i (P_i - O)$ is the same for each choice of $O$.
:::

::: proof
Let $O'$ be a second point and $u = O - O'$. By the Chasles relation, $P_i - O' = (P_i - O) + u$. So
$$ O' + \sum_i \lambda_i (P_i - O') = O' + \Bigl( \sum_i \lambda_i \Bigr) u + \sum_i \lambda_i (P_i - O) . $$
If the weights add up to $1$, the right side is $O' + u + \sum_i \lambda_i (P_i - O) = O + \sum_i \lambda_i (P_i - O)$. If they add up to $0$, the term with $u$ is zero, and the vector part is the same for $O$ and $O'$.
:::

::: lean prop:afg-combination-origin
:::

So a sum of points with weights of sum $0$ is a vector, such as $Q - P$, and we write it as $\sum_i \lambda_i P_i$ too. Other weighted sums need an origin.

The affine combinations $(1 - t) P + t Q = P + t (Q - P)$ of two points $P \ne Q$ form the line $PQ$, as in @fig:afg-combination (a). The value $t = 1/2$ gives the midpoint. The affine combination $\tfrac13 P + \tfrac13 Q + \tfrac13 R$ of three points is their [centroid]{.idx}.

::: figure fig:afg-combination {fig=g2-afg-combination}
Affine combinations. (a) The points $(1 - t) P + t Q$ on the line $PQ$. (b) The point $X = \tfrac12 P + \tfrac14 Q + \tfrac14 R$ has positive weights and lies inside the triangle, and $Y = -\tfrac12 P + Q + \tfrac12 R$ lies outside.
:::

## Barycentric coordinates

Let $\mathcal{A}$ have the dimension $n$, and let $P_0, \dots, P_n$ be points such that the vectors $P_1 - P_0, \dots, P_n - P_0$ form a [[basis]] of $V$. Such a list is an affine basis (@def:afg-affine-independent).

::: theorem thm:afg-barycentric-unique (Barycentric coordinates)
Let $P_0, \dots, P_n$ be an affine basis of $\mathcal{A}$. Each point $X$ is an affine combination $X = \lambda_0 P_0 + \dots + \lambda_n P_n$ for exactly one list of weights $(\lambda_0, \dots, \lambda_n)$ with sum $1$.
:::

::: proof
Take $O = P_0$. Then $X = \sum_i \lambda_i P_i$ with $\sum_i \lambda_i = 1$ means $X - P_0 = \sum_{i \ge 1} \lambda_i (P_i - P_0)$ and $\lambda_0 = 1 - \lambda_1 - \dots - \lambda_n$. The vectors $P_i - P_0$ form a basis, so $X - P_0$ has exactly one list of coordinates $\lambda_1, \dots, \lambda_n$ in it, and $\lambda_0$ follows.
:::

::: lean thm:afg-barycentric-unique
:::

::: definition def:afg-barycentric (Barycentric coordinates)
The weights $(\lambda_0, \dots, \lambda_n)$ of @thm:afg-barycentric-unique are the **barycentric coordinates** of $X$ with respect to the affine basis $P_0, \dots, P_n$.
:::

::: lean def:afg-barycentric
:::

In a triangle $ABC$ the points with a coordinate $0$ form the side lines, and the points with all coordinates positive form the inside, as in @fig:afg-opening.

::: example ex:afg-barycentric-triangle (The standard triangle)
Take the affine basis $A = (0, 0)$, $B = (1, 0)$, $C = (0, 1)$ of $\mathbb{R}^2$. For $X = (x, y)$ we have $X - A = x (B - A) + y (C - A)$, so the barycentric coordinates of $X$ are $(1 - x - y, x, y)$. The point $(1, 1)$ has the coordinates $(-1, 1, 1)$ and lies beyond the side $BC$.
:::

Weights $m_i$ with the sum $m > 0$ at the points $P_i$ have the centre of mass $\sum_i (m_i / m) P_i$. August Ferdinand Möbius introduced barycentric coordinates in 1827 [@mobius1827].

::: check chk:afg-spaces
1. Is $2P - Q$ a point, a vector, or neither? And $P + Q - 2R$? And $P + Q$?
2. Find the barycentric coordinates of $(2, 3)$ with respect to the affine basis $(0, 0)$, $(1, 0)$, $(0, 1)$.
3. Which point has the barycentric coordinates $(1/2, 1/2, 0)$ with respect to a triangle $ABC$?
:::
