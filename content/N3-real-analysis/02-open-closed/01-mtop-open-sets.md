---
title: Open sets
---

In this chapter $(X, d)$ is a metric space, and balls are the open balls $B(x, r) = \{ y \in X : d(x, y) < r \}$ of @def:ms-ball.

::: definition def:mtop-open-set (Open set)
A set $U \subseteq X$ is an **open set** of $X$ when for each $x \in U$ there is a radius $r > 0$ with $B(x, r) \subseteq U$. We then also say that $U$ is **open** in $X$.
:::

::: lean def:mtop-open-set
:::

The radius may depend on the point. In $\mathbb{R}$ the interval $(0, 1)$ is open: for $x \in (0, 1)$ the radius $r = \min(x, 1 - x)$ works. The interval $[0, 1)$ is not open, since each ball $(-r, r)$ about $0$ contains negative numbers. The words "for each $x \in U$" also make the empty set open, since it has no points to check.

::: proposition prop:mtop-ball-open (Open balls are open)
For each $x \in X$ and $r > 0$, the ball $B(x, r)$ is an open set.
:::

::: proof
Let $y \in B(x, r)$, and put $s = r - d(x, y)$, which is positive. For $z \in B(y, s)$ the triangle inequality gives
$$ d(x, z) \le d(x, y) + d(y, z) < d(x, y) + s = r , $$
so $z \in B(x, r)$. Thus $B(y, s) \subseteq B(x, r)$ (@fig:mtop-ball-is-open).
:::

::: lean prop:mtop-ball-open
:::

::: figure fig:mtop-ball-is-open {fig=n3-mtop-ball-is-open width=0.5}
The ball $B(y, s)$ with $s = r - d(x, y)$ lies inside the ball $B(x, r)$. A point $z$ of the small ball is at distance less than $d(x, y) + s = r$ from $x$.
:::

The proof uses the triangle inequality and nothing else, so it holds in each metric space. The picture is the one of the plane, but the proof does not need the picture.

## Unions and intersections

::: theorem thm:mtop-open-set-algebra (Unions and intersections of open sets)
1. The empty set and $X$ are open.
2. The union of any family of open sets is open.
3. The intersection of finitely many open sets is open.
:::

::: proof
For part 1, the empty set has no points, and each ball of $X$ lies in $X$. For part 2, let $x$ lie in the union of a family of open sets $U_i$. Then $x \in U_i$ for some $i$, and some ball $B(x, r)$ lies in $U_i$, so it lies in the union. For part 3, let $x$ lie in $U_1 \cap \dots \cap U_n$. For each $k$ there is an $r_k > 0$ with $B(x, r_k) \subseteq U_k$. The radius $r = \min(r_1, \dots, r_n)$ is positive, and $B(x, r)$ lies in each $U_k$.
:::

::: lean thm:mtop-open-set-algebra
:::

The word "finitely" matters, since the minimum of infinitely many radii can be 0. In $\mathbb{R}$ the open intervals $(-1/n, 1/n)$ have the intersection $\{0\}$, which is not open. By part 2 each union of open balls is open. Conversely, each open set $U$ is a union of balls: for each $x \in U$ choose a ball $B(x, r_x) \subseteq U$, and $U$ is the union of these balls.

::: example ex:mtop-open-sets (Open sets in several metrics)
1. In $\mathbb{R}^2$ with $d_2$, the half plane $\{ x \in \mathbb{R}^2 : x_1 > 0 \}$ is open: the ball about $x$ of radius $x_1$ lies in it. The same holds with $d_1$ and $d_\infty$, since their balls of radius $x_1$ about $x$ also lie in the half plane.
2. In the discrete metric, $B(x, 1) = \{x\}$. So each set with one point is open, and each set is open as the union of its points.
3. In the 3-adic distance on $\mathbb{Z}$, the multiples of 3 form the ball $B(0, 1)$ of @ex:ms-ball-gallery. So they form an open set. In the same way each class $a + 3^k\mathbb{Z}$ is open.
4. In $\ell^\infty$ let $U$ be the set of the sequences with $|x_k| < 1$ for each $k$. Each single condition $|x_k| < 1$ gives an open set, but $U$ is not open. The sequence $x$ with $x_k = 1 - 1/k$ lies in $U$. For each $r > 0$ the sequence $y = x + \tfrac{r}{2} (1, 1, 1, \dots)$ lies in $B(x, r)$, and $y_k > 1$ for all large $k$, so $y \notin U$. The set $U$ is the intersection of infinitely many open sets.
:::

::: check chk:mtop-open-sets
1. Show that the set $\{ (x_1, x_2) : x_1 x_2 > 0 \}$ is open in the plane, and that $\{ (x_1, x_2) : x_1 x_2 \ge 0 \}$ is not.
2. Is the set $\mathbb{Q}$ of the rational numbers open in $\mathbb{R}$? Is it open in $\mathbb{R}$ with the discrete metric?
3. In $\ell^\infty$, show that the set of the sequences with $\sup_k |x_k| < 1$ is open.
:::
