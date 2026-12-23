---
title: The convex distance
---

How far is $x$ from a set $A$ in a product space? The Hamming distance counts the coordinates that we must change to go from $x$ to $A$. Each change has the price $1$. Now an opponent sets the prices $\alpha_1, \ldots, \alpha_n \ge 0$. He sees $x$ and $A$, and he wants to make the walk expensive. Then we choose the cheapest point $y$ of $A$. To keep the prices bounded we ask for $\sum \alpha_i^2 = 1$.

::: definition def:tcd-convex-distance (Convex distance on a product space) {lean="none: a new definition of the handbook, not in Mathlib"}
Let $x \in S$ and let $A \subseteq S$ be nonempty. The **convex distance on a product space** from $x$ to $A$ is
$$ d_T(x, A) = \sup \Big\{ \min_{y \in A} \sum_{i=1}^n \alpha_i \mathbf{1}_{x_i \ne y_i} : \alpha \in \mathbb{R}^n, \ \alpha_i \ge 0, \ \lvert \alpha \rvert = 1 \Big\} . $$ {#eq:tcd-convex-distance}
:::

The minimum exists, since the sum takes only finitely many values for a fixed $\alpha$. The definition does not use the distance between $x_i$ and $y_i$ in $S_i$. It asks only whether they are equal.

Take $\alpha_i = 1/\sqrt n$ for all $i$. Then the minimum is $d_H(x, A)/\sqrt n$. For an upper bound take $y \in A$ with $d_H(x, y) = d_H(x, A)$. By the Cauchy-Schwarz inequality its sum is at most $\sqrt{d_H(x, y)}$ for each $\alpha$. So
$$ \frac{d_H(x, A)}{\sqrt n} \le d_T(x, A) \le \sqrt{d_H(x, A)} . $$ {#eq:tcd-compare}
Two more facts follow from the definition. The distance is $0$ exactly for $x \in A$, and a larger set has a smaller distance: if $A \subseteq B$ then $d_T(x, B) \le d_T(x, A)$.

::: example ex:tcd-one-point (A set with one point)
Let $A = \{y\}$. The best prices are equal on the coordinates in which $x$ and $y$ differ and $0$ elsewhere. They reach the upper bound of @eq:tcd-compare, so $d_T(x, \{y\})^2 = d_H(x, y)$, the number of differences.
:::

## The nearest point to the origin

The supremum in the definition looks hard to compute. A second description turns it into a minimum. The *pattern of difference* $h(x, y) \in \{0, 1\}^n$ has the coordinates $\mathbf{1}_{x_i \ne y_i}$, and
$$ U(x, A) = \{ h(x, y) : y \in A \} , \qquad V(x, A) = \Big\{ \sum_j \lambda_j u_j : u_j \in U(x, A), \ \lambda_j \ge 0, \ \sum_j \lambda_j = 1 \Big\} . $$ {#eq:tcd-patterns}
The set $U(x, A)$ has at most $2^n$ points, and $V(x, A)$ is its convex hull, the smallest convex set that contains it. @fig:tcd-hull shows two examples.

::: figure fig:tcd-hull {fig=p8-tcd-hull width=1.0 panels=2}
The patterns (dots), their convex hull $V$ (shaded or thick) and the shortest vector from $0$ to $V$ (arrow). Left: $n = 2$ with the patterns $(1, 0)$, $(0, 1)$ and $(1, 1)$. The nearest point is $(\frac12, \frac12)$, and the convex distance is $0.707$. Right: $n = 3$ with the patterns $(1, 1, 0)$ and $(0, 0, 1)$. The nearest point is $(\frac13, \frac13, \frac23)$, and the convex distance is $0.816$.
:::

::: proposition prop:tcd-hull (The nearest point of the hull) {lean="none: a new tie, planned for this chapter"}
For $x \in S$ and a nonempty $A \subseteq S$,
$$ d_T(x, A) = \min \{ \lvert v \rvert : v \in V(x, A) \} . $$ {#eq:tcd-hull}
If $v$ is the nearest point to $0$ and $v \ne 0$, then $\alpha = v/\lvert v \rvert$ attains the supremum in @eq:tcd-convex-distance.
:::

The minimum over $A$ is the same as the minimum of $\langle \alpha, u \rangle$ over $U(x, A)$, or over $V(x, A)$. The Cauchy-Schwarz inequality gives one direction. For the other one, the hull is on the far side of the hyperplane through $v$ that is orthogonal to $v$. @exr:tcd-hull has the steps.

::: example ex:tcd-two-points (A point and a set with two points)
Let $x = (1, 1, 1)$ and $A = \{(0, 0, 1), (1, 1, 0)\}$. The patterns are $(1, 1, 0)$ and $(0, 0, 1)$, so $d_H(x, A) = 1$. A point of the hull is $v = (\lambda, \lambda, 1 - \lambda)$, and $\lvert v \rvert^2 = 2\lambda^2 + (1 - \lambda)^2$ is least for $\lambda = \frac13$. So
$$ d_T(x, A) = \sqrt{\tfrac23} = 0.816 , \qquad \alpha = \tfrac1{\sqrt6} (1, 1, 2) . $$
With these prices each of the two points costs $\frac2{\sqrt6} = 0.816$. With equal prices the point $(1, 1, 0)$ would cost only $\frac1{\sqrt3} = 0.577$.
:::

::: example ex:tcd-levels (The levels of the cube)
Let $S = \{0, 1\}^n$, let $0 \le m < j \le n$, and let $A$ be the set of the points with at most $m$ ones. Let $x$ have $j$ ones. We show that
$$ d_T(x, A) = \frac{j - m}{\sqrt j} . $$ {#eq:tcd-levels}
Put $\alpha_i = 1/\sqrt j$ on the ones of $x$ and $0$ elsewhere. Each $y \in A$ has at least $j - m$ zeros among these places, so $d_T(x, A)$ is at least the right side. For the other direction, change $j - m$ of the ones of $x$ to $0$. The average of the patterns over all choices is the vector with $\frac{j-m}j$ on the ones of $x$, and its length is the right side. For $m = \frac n2$ this is the distance from $x$ to the convex set $K$ in @eq:tcd-hull-distance, and not the distance to $A$.
:::

The last example is not an accident. The coordinates of $\mathbb{R}^n$ appear twice here, as the prices and as the places of the cube. @sec:tcd-convex proves that in a cube $d_T(x, A)$ is at least the Euclidean distance from $x$ to the convex hull of $A$.

::: check chk:tcd-distance
1. Let $x = (0, 0)$ in $\{0, 1\}^2$. Find $d_T(x, A)$ for $A = \{(1, 0)\}$, for $A = \{(1, 1)\}$ and for $A = \{(1, 0), (0, 1)\}$.
2. Is $d_T(x, \{y\})$ a metric on $S$?
3. Let $A = \{ y : y_1 = 0 \} \subseteq \{0, 1\}^n$ and $x_1 = 1$. Find $d_T(x, A)$ and the best prices.
:::
