---
title: Metric spaces
---

The definition takes the three rules of @sec:ms-distances and asks nothing else. The set can be any set, and its points can be numbers, points of a sphere, sequences, functions or words.

::: definition def:ms-metric-space (Metric space)
Let $X$ be a set. A **metric** on $X$ is a function $d \colon X \times X \to \mathbb{R}$ with these three properties, for all $x$, $y$ and $z$ in $X$:

1. (positivity) $d(x, y) \ge 0$, and $d(x, y) = 0$ exactly when $x = y$;
2. (symmetry) $d(x, y) = d(y, x)$;
3. (triangle inequality) $d(x, z) \le d(x, y) + d(y, z)$.

A **metric space** is a pair $(X, d)$ of a set $X$ and a metric $d$ on $X$. The number $d(x, y)$ is the distance between $x$ and $y$.
:::

::: lean def:ms-metric-space
:::

A metric is also called a **distance function**. When the metric is clear from the context, we write $X$ for the metric space $(X, d)$. One set can carry many metrics, and then we must name the metric: the plane with $d_1$ and the plane with $d_2$ are two different metric spaces on the same set.

The first examples are those of @sec:ms-distances. The line $\mathbb{R}$ with $d(x, y) = |x - y|$ is a metric space, and when we speak of $\mathbb{R}$ as a metric space we mean this metric. The space $\mathbb{R}^n$ with $d_1$, with $d_2$ or with $d_\infty$ is a metric space, by @prop:ms-euclidean-triangle and the argument before it. When we speak of $\mathbb{R}^n$ as a metric space with no metric named, we mean $d_2$.

::: example ex:ms-metric-from-injection (A metric from an injective function)
Let $f \colon X \to \mathbb{R}$ be an injective function on a set $X$ (@def:injective), and put $d_f(x, y) = |f(x) - f(y)|$. This is a metric on $X$. Symmetry and the triangle inequality come from the line. Positivity needs the injectivity: $d_f(x, y) = 0$ means $f(x) = f(y)$, and that forces $x = y$.

For instance $d(x, y) = |\arctan x - \arctan y|$ is a metric on $\mathbb{R}$. In this metric each two real numbers are at distance less than $\pi$, and the numbers $n$ and $n + 1$ come closer and closer as $n$ grows. So a set can have two metrics with different notions of "far". Without injectivity the first rule fails: $|x^2 - y^2|$ is 0 for $x = 1$ and $y = -1$.
:::

## The discrete metric

On each set there is a metric that ignores all structure.

::: example ex:ms-discrete-metric (The discrete metric)
Let $X$ be any set, and put $d(x, y) = 0$ for $x = y$ and $d(x, y) = 1$ for $x \ne y$. This is the **discrete metric** on $X$. Positivity and symmetry hold by the definition. For the triangle inequality, let $x \ne z$, so that the left side $d(x, z)$ is 1. Then $y$ differs from $x$ or from $z$, so at least one term on the right is 1.
:::

The discrete metric is useful as a test. A statement about all metric spaces must hold for it, and it is often the first place where a hasty guess fails. In it each two different points are at distance 1, so no sequence of different points can come close to a point.

## Subspaces

A part of a metric space is a metric space in its own right, with the same distances.

::: definition def:ms-subspace-metric (Subspace)
Let $(X, d)$ be a metric space and $Y \subseteq X$. The restriction of $d$ to $Y \times Y$ is a metric on $Y$, the **subspace metric**. The set $Y$ with this metric is a **metric subspace** of $X$, or a **subspace**.
:::

::: lean def:ms-subspace-metric
:::

The three rules hold for points of $Y$ since they hold for all points of $X$. So the rational numbers $\mathbb{Q}$, the interval $[0, 1]$ and the integers $\mathbb{Z}$ are subspaces of $\mathbb{R}$. The unit circle $\{x \in \mathbb{R}^2 : x_1^2 + x_2^2 = 1\}$ is a subspace of the plane. Its subspace metric measures the chord between two points of the circle, not the arc. The arc gives another metric, as the sphere shows next.

## The great-circle distance

The unit sphere $S^2$ is the set of the points $u = (u_1, u_2, u_3)$ of $\mathbb{R}^3$ with $u_1^2 + u_2^2 + u_3^2 = 1$. A ship or a plane that travels on the surface of the Earth does not use the chord through the inside of the Earth. Its shortest way runs along a great circle, the circle cut from the sphere by a plane through the centre.

For $u$ and $w$ in $S^2$, put $u \cdot w = u_1 w_1 + u_2 w_2 + u_3 w_3$. By @lem:ms-cauchy-schwarz-sums, $|u \cdot w| \le 1$, so we can define
$$ d(u, w) = \arccos (u \cdot w) \in [0, \pi] . $$ {#eq:ms-great-circle}
This number is the angle between the radii to $u$ and to $w$. On the unit sphere an arc of a great circle with angle $\theta$ has length $\theta$. So $d(u, w)$ is the length of the shorter arc of the great circle through $u$ and $w$ (@fig:ms-great-circle).

::: figure fig:ms-great-circle {fig=n3-ms-great-circle width=0.55}
Two points $u$ and $w$ of the unit sphere and the great circle through them. The thick arc has length $d(u, w)$, the angle between the radii $Ou$ and $Ow$. The dashed chord has the Euclidean length $\lVert u - w \rVert$, which is shorter.
:::

::: proposition prop:ms-great-circle (The great-circle distance)
The function $d$ of @eq:ms-great-circle is a metric on $S^2$.
:::

::: proof
Symmetry holds since $u \cdot w = w \cdot u$. For positivity, $d(u, w) \ge 0$, and $d(u, w) = 0$ means $u \cdot w = 1$. Then the sum of the squares of the coordinates of $u - w$ is $1 - 2\, u \cdot w + 1 = 0$, so $u = w$.

For the triangle inequality, take $u$, $v$ and $w$ in $S^2$, and put $a = d(u, v)$ and $b = d(v, w)$. We must show $d(u, w) \le a + b$. If $a + b \ge \pi$, this holds since $d(u, w) \le \pi$. If $a = 0$, then $u = v$, and the claim reads $d(v, w) \le b$. So let $0 < a$ and $a + b < \pi$; then $\sin a > 0$. Put
$$ p = \frac{u - (\cos a)\, v}{\sin a} . $$
Since $u \cdot v = \cos a$ and $u \cdot u = v \cdot v = 1$, we get $p \cdot v = 0$ and $p \cdot p = (1 - 2\cos^2 a + \cos^2 a)/\sin^2 a = 1$. So $u = (\cos a)\, v + (\sin a)\, p$ with a unit vector $p$ orthogonal to $v$. In the same way $w = (\cos b)\, v + (\sin b)\, q$ with a unit vector $q$ orthogonal to $v$; for $b = 0$ take $q = p$. Multiplying out,
$$ u \cdot w = \cos a \cos b + \sin a \sin b \, (p \cdot q) \ge \cos a \cos b - \sin a \sin b = \cos(a + b) , $$
since $p \cdot q \ge -1$ by @lem:ms-cauchy-schwarz-sums and $\sin a \sin b \ge 0$. The arccosine is decreasing on $[-1, 1]$, and $a + b$ lies in $[0, \pi]$. So $d(u, w) = \arccos(u \cdot w) \le a + b$.
:::

The proof shows when equality holds: when $p \cdot q = -1$, that is, when $v$ lies on the shorter arc from $u$ to $w$. This is the analogue of @fig:ms-triangle (b) on the sphere. The great-circle distance and the chord are close to each other, as @exr:ms-chord-arc shows.

## Roads and networks

A map of roads gives a metric of another kind. Take a finite set $X$ of towns, joined by roads of positive lengths so that each town can be reached from each other one. Let $d(x, y)$ be the least total length of a route from $x$ to $y$, with $d(x, x) = 0$. A route gone backwards is a route back, so $d$ is symmetric, and a route between two different towns has positive length. A shortest route from $x$ to $y$ followed by a shortest route from $y$ to $z$ is a route from $x$ to $z$, which gives the triangle inequality. With all roads of length 1, this is the distance in a graph, which D1 studies.

The triangle inequality in a metric space gives a bound in the other direction too.

::: proposition prop:ms-reverse-triangle (Reverse triangle inequality)
In a metric space $(X, d)$, for all $x$, $y$ and $z$,
$$ |d(x, z) - d(y, z)| \le d(x, y) . $$
:::

::: proof
The triangle inequality gives $d(x, z) \le d(x, y) + d(y, z)$, so $d(x, z) - d(y, z) \le d(x, y)$. Exchanging $x$ and $y$ and using symmetry gives $d(y, z) - d(x, z) \le d(x, y)$. The two inequalities together are the claim.
:::

::: lean prop:ms-reverse-triangle
:::

In words: two points that are close have nearly the same distance to each third point. This is the first sign that the function $x \mapsto d(x, z)$ is continuous, and @sec:ms-balls proves the same for the distance to a set.

::: check chk:ms-metric-spaces
1. Decide whether $d(x, y) = (x - y)^2$ is a metric on $\mathbb{R}$. Test the triangle inequality with $x = 0$, $y = 1$ and $z = 2$.
2. Compute the great-circle distance between the north pole $(0, 0, 1)$ and the point $(1, 0, 0)$ of the equator, and the length of the chord between them.
3. Let $d$ be the discrete metric on a set $X$ and let $Y \subseteq X$. Describe the subspace metric on $Y$.
:::
