---
title: Extreme points
---

An extreme point of a convex set $C$ is a point $x \in C$ that lies inside no segment of $C$: if $x = (1 - t)y + tz$ with $y, z \in C$ and $0 < t < 1$, then $y = z = x$. We write $\operatorname{ext} C$ for the set of extreme points. A triangle has its three corners as extreme points. The closed unit disc has the unit circle, and a closed half-plane has none. An extreme point $x$ of $\operatorname{conv} A$ lies in $A$. Indeed, write $x$ as a convex combination of points of $A$, and let $a_1$ have a weight $\lambda_1 > 0$. If $\lambda_1 = 1$, then $x = a_1$. Otherwise $x = \lambda_1 a_1 + (1 - \lambda_1)y$ with $y \in \operatorname{conv} A$, so $a_1 = x$ again.

Let $K$ be convex, and let $H = \{\langle u, x \rangle = c\}$ support $K$ with $\langle u, x \rangle \ge c$ on $K$. Then $F = K \cap H$ has $\operatorname{ext} F \subseteq \operatorname{ext} K$. Let $x \in \operatorname{ext} F$ and $x = (1 - t)y + tz$ with $y, z \in K$ and $0 < t < 1$. Then $(1 - t)\langle u, y \rangle + t\langle u, z \rangle = c$, and both terms are at least their share of $c$. So $y, z \in F$, and $y = z = x$.

::: theorem thm:cvxh-minkowski (Minkowski's theorem on extreme points) {lean="none: Mathlib has the Krein-Milman form, with a closure, as closure_convexHull_extremePoints"}
Let $K \subseteq \mathbb{R}^n$ be compact and convex. Then $K = \operatorname{conv} \operatorname{ext} K$. Each point of $K$ is a convex combination of at most $\dim K + 1$ extreme points of $K$.
:::

This is **Minkowski's theorem on extreme points**.

::: proof
Since $K$ is convex and contains $\operatorname{ext} K$, it contains $\operatorname{conv}\operatorname{ext} K$. We show $K \subseteq \operatorname{conv}\operatorname{ext} K$ by induction on $k = \dim K$. For $k = -1$ the set is empty, and for $k = 0$ it is one extreme point. Let $k \ge 1$ and $x \in K$.

If $x \notin \operatorname{relint} K$, then @thm:cvxh-support gives a supporting hyperplane $H$ at $x$ with $K \not\subseteq H$. The set $F = K \cap H$ is compact and convex. Its affine hull lies in $\operatorname{aff} K \cap H$, which is smaller than $\operatorname{aff} K$. So $\dim F < k$ by @prop:subspace-dimension. By induction $x \in \operatorname{conv}\operatorname{ext} F \subseteq \operatorname{conv}\operatorname{ext} K$.

If $x \in \operatorname{relint} K$, take $y \in K$ with $y \ne x$. The numbers $t$ with $x + t(y - x) \in K$ form a closed and bounded interval $[t_-, t_+]$, since $K$ is compact and convex. Its ends give two points $e_\pm \in K$, and $x$ lies on the segment between them. Neither end is in $\operatorname{relint} K$, since the line goes on in $\operatorname{aff} K$ beyond it. By the first case $e_\pm \in \operatorname{conv}\operatorname{ext} K$, and so $x \in \operatorname{conv}\operatorname{ext} K$.

Last, $\operatorname{ext} K \subseteq \operatorname{aff} K$, so @thm:cvxh-caratheodory gives at most $\dim K + 1$ extreme points.
:::

::: corollary cor:cvxh-linear-max (Linear functions take their maximum at extreme points) {lean="none: Mathlib does not state it in this form"}
Let $K \subseteq \mathbb{R}^n$ be nonempty, compact and convex, and let $f(x) = \langle u, x \rangle$. Then $f$ takes its largest value on $K$ at an extreme point of $K$.
:::

::: proof
By @thm:extreme-value-rn the largest value $M$ is taken at some $x \in K$. By @thm:cvxh-minkowski, $x = \sum_i \lambda_i e_i$ with extreme points $e_i$ and $\lambda_i > 0$. Then $M = \sum_i \lambda_i f(e_i)$ and $f(e_i) \le M$, so $f(e_i) = M$ for all $i$.
:::

For example, $2x + y$ on the square $[0, 1]^2$ takes the values $0, 2, 1, 3$ at the four corners, so its largest value is $3$ at $(1, 1)$.

## A set whose extreme points are not closed

The set $\operatorname{ext} K$ of a compact convex set need not be closed. Let $C$ be the circle $(x - 1)^2 + y^2 = 1$ in the plane $z = 0$, let $S$ be the segment from $(0, 0, -1)$ to $(0, 0, 1)$, and let $K = \operatorname{conv}(C \cup S)$. The set $K$ is compact by @cor:cvxh-hull-compact. The circle passes through the origin, the midpoint of $S$. We claim
$$\operatorname{ext} K = (C \setminus \{0\}) \cup \{(0, 0, 1), (0, 0, -1)\}.$$
Extreme points lie in $C \cup S$. The origin and the inner points of $S$ are midpoints of segments in $S$. Now let $q = (1 + \cos\theta, \sin\theta, 0)$ with $\theta \ne \pi$, and $f = x\cos\theta + y\sin\theta$. At the point of $C$ with the angle $\varphi$ we get $f = \cos\theta + \cos(\theta - \varphi)$, so the largest value $1 + \cos\theta > 0$ is taken only at $q$, and $f = 0$ on $S$. A combination of points of $C \cup S$ with $f = 1 + \cos\theta$ uses only $q$, so $q$ is the only point of $K$ where $f$ is largest. If $q = (1 - t)a + tb$ with $a, b \in K$ and $0 < t < 1$, then $f(a) = f(b) = f(q)$, so $a = b = q$, and $q$ is extreme. The functions $z$ and $-z$ show the same for $(0, 0, 1)$ and $(0, 0, -1)$. The points of $C$ tend to the origin, which is not extreme.

::: check chk:cvxh-extreme

1. Prove that a closed half-plane has no extreme points.
2. Find the largest value of $x - 3y$ on the triangle with the corners $(0, 0)$, $(2, 1)$ and $(1, -1)$.
3. Write the origin as the midpoint of two points of $K$ in the last example.
:::
