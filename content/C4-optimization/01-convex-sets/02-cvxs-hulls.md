---
title: Convex hulls and Carathéodory's theorem
---

Every set $S \subseteq \mathbb{R}^n$ lies in a convex set, for example in $\mathbb{R}^n$ itself. By @prop:cvxs-operations the intersection of all convex sets that contain $S$ is again convex, and it is the smallest of them.

::: definition def:cvxs-convex-hull (Convex hull)
The **convex hull** $\operatorname{conv} S$ of a set $S \subseteq \mathbb{R}^n$ is the intersection of all convex sets that contain $S$.
:::

This definition says what the hull is, but not how to find its points. The next proposition does.

::: proposition prop:cvxs-hull-combinations (The hull is the set of convex combinations)
For every $S \subseteq \mathbb{R}^n$, $\operatorname{conv} S$ is the set of all convex combinations of finitely many points of $S$.
:::

::: proof
Let $T$ be the set of convex combinations of finitely many points of $S$. Each convex set that contains $S$ contains $T$ by @lem:cvxs-combinations, so $T \subseteq \operatorname{conv} S$. Conversely, $T$ contains $S$, and $T$ is convex: let $x = \sum_i \lambda_i x_i$ and $y = \sum_j \mu_j y_j$ be in $T$ and $0 \le t \le 1$. Then
$$ (1 - t) x + t y = \sum_i (1 - t) \lambda_i x_i + \sum_j t \mu_j y_j , $$
and the weights $(1 - t) \lambda_i$ and $t \mu_j$ are nonnegative with the sum $(1 - t) + t = 1$. So $T$ is one of the sets in the intersection, and $\operatorname{conv} S \subseteq T$.
:::

The hull of finitely many points in the plane is a convex polygon, and each of its corners is one of the points. @fig:cvxs-hull-caratheodory shows twelve points and their hull, found by @alg:cvxs-hull-2d below.

::: figure fig:cvxs-hull-caratheodory {fig=c4-cvxs-hull-caratheodory width=0.8}
Twelve points in the plane and their convex hull, a hexagon with the corners $(-1, 2)$, $(0, 0)$, $(3, \frac12)$, $(4, 2)$, $(3, 4)$ and $(1, \frac72)$. The point $p = (2, 2)$ of the hull is the convex combination $\frac14 (0, 0) + \frac{5}{12} (4, 2) + \frac13 (1, \frac72)$ of three of the points, as @thm:cvxs-caratheodory promises in the plane.
:::

To find the hull of finitely many points in the plane, sort the points by their first coordinate, and by the second when the first ones are equal. Then walk from left to right and keep a chain of points that turns left at each step. This gives the lower part of the boundary. A walk back from right to left gives the upper part. The turn at $b$ on the way from $a$ to $c$ is to the left when the cross product $(b - a) \times (c - a) = (b_1 - a_1)(c_2 - a_2) - (b_2 - a_2)(c_1 - a_1)$ is positive.

::: algorithm alg:cvxs-hull-2d (The convex hull in the plane by Andrew's monotone chain)
1. sort the points $p_1, \dots, p_m$ by $(x, y)$; $h \leftarrow$ the empty list
2. for $i = 1, \dots, m$:
3. | while $h$ has two points $a, b$ at its end and $(b - a) \times (p_i - a) \le 0$: remove $b$
4. | append $p_i$ to $h$
5. for $i = m - 1, \dots, 1$: the same two steps, with the lower chain kept
6. return $h$ without its last point, which is $p_1$ again
:::

The sort costs $O(m \log m)$ operations, and each point is appended at most twice and removed at most twice, so the walks cost $O(m)$. This is A. Andrew's method [@andrew1979]. The function `Hull2D` of the package `convex` returns the corners in counterclockwise order, and leaves out the points that lie on an edge between two corners. The test `TestHull2D` checks it on seven points, one of which lies inside the hull and one on an edge.

```go file=examples/C4/convex/convex.go region=hull-2d
p := append([]Point(nil), pts...)
sort.Slice(p, func(i, j int) bool { return p[i].X < p[j].X || (p[i].X == p[j].X && p[i].Y < p[j].Y) })
if len(p) < 3 {
    return p
}
h := make([]Point, 0, 2*len(p))
for _, q := range p { // the lower hull, from left to right
    for len(h) >= 2 && cross(h[len(h)-2], h[len(h)-1], q) <= 0 {
        h = h[:len(h)-1] // the last point is not a left turn: drop it
    }
    h = append(h, q)
}
lower := len(h) + 1
for i := len(p) - 2; i >= 0; i-- { // the upper hull, from right to left
    for len(h) >= lower && cross(h[len(h)-2], h[len(h)-1], p[i]) <= 0 {
        h = h[:len(h)-1]
    }
    h = append(h, p[i])
}
```

## Carathéodory's theorem

A point of the hull of twelve points is a convex combination of the twelve, and @fig:cvxs-hull-caratheodory suggests that three of them are enough. In $\mathbb{R}^n$ the number is $n + 1$.

::: theorem thm:cvxs-caratheodory (Carathéodory's theorem)
Let $S \subseteq \mathbb{R}^n$. Every point of $\operatorname{conv} S$ is a convex combination of at most $n + 1$ points of $S$.
:::

The proof shortens a long combination one point at a time. It has three steps.

1. If more than $n + 1$ points are used, they are affinely dependent: there are numbers $\mu_i$, not all 0, with $\sum_i \mu_i x_i = 0$ and $\sum_i \mu_i = 0$.
2. Move the weights along $\mu$, as $\lambda_i - t \mu_i$. The sum of the weights stays 1 and the point does not change. Stop at the first $t$ at which a weight becomes 0.
3. That point has been dropped, so the combination is shorter. Repeat until at most $n + 1$ points are left.

::: proof
Let $x \in \operatorname{conv} S$. By @prop:cvxs-hull-combinations, $x = \sum_{i=1}^k \lambda_i x_i$ with $x_i \in S$, $\lambda_i \ge 0$ and $\sum_i \lambda_i = 1$. Choose such a combination with the smallest $k$. Then all $\lambda_i > 0$, since a point with the weight 0 could be dropped. Suppose that $k \ge n + 2$. The $k - 1 \ge n + 1$ vectors $x_2 - x_1, \dots, x_k - x_1$ of $\mathbb{R}^n$ are linearly dependent, so there are $\mu_2, \dots, \mu_k$, not all 0, with $\sum_{i \ge 2} \mu_i (x_i - x_1) = 0$. Put $\mu_1 = -\sum_{i \ge 2} \mu_i$. Then
$$ \sum_{i=1}^k \mu_i x_i = 0 \qquad \text{and} \qquad \sum_{i=1}^k \mu_i = 0 , $$
and not all $\mu_i$ are 0. Since the $\mu_i$ add up to 0, at least one of them is positive. Let
$$ t = \min \Big\{ \frac{\lambda_i}{\mu_i} : \mu_i > 0 \Big\} > 0 , $$
reached at $i = j$. Then $\lambda_i - t \mu_i \ge 0$ for every $i$: for $\mu_i \le 0$ because $t > 0$, and for $\mu_i > 0$ by the choice of $t$. Also $\lambda_j - t \mu_j = 0$, $\sum_i (\lambda_i - t \mu_i) = 1$ and $\sum_i (\lambda_i - t \mu_i) x_i = x - t \cdot 0 = x$. So $x$ is a convex combination of the $k - 1$ points $x_i$ with $i \ne j$, against the choice of $k$. Hence $k \le n + 1$.
:::

This is **Carathéodory's theorem** [@caratheodory1907]. The bound $n + 1$ is sharp: the barycentre of the $n + 1$ points $0, e_1, \dots, e_n$ needs all of them, since the hull of any $n$ of them lies in a hyperplane that misses the barycentre. The proof is an algorithm too. Each step solves one linear system for $\mu$ and drops one point.

The theorem has a first use at once. The hull of a closed set need not be closed. Let $S$ be the union of the point $(0, 0)$ and the line $y = 1$ in $\mathbb{R}^2$. Then $\operatorname{conv} S$ is the strip $0 < y \le 1$ with the point $(0, 0)$ added, which is not closed: the points $(1, \frac1k)$ are in it, and their limit $(1, 0)$ is not. For a compact set this cannot happen.

::: proposition prop:cvxs-hull-compact (The hull of a compact set is compact)
If $K \subseteq \mathbb{R}^n$ is compact, then $\operatorname{conv} K$ is compact.
:::

::: proof
By @thm:heine-borel it is enough to show that $\operatorname{conv} K$ is bounded and closed. If $\lVert x \rVert \le R$ for all $x \in K$, then $\lVert \sum_i \lambda_i x_i \rVert \le \sum_i \lambda_i R = R$, so the hull is bounded. Let $z_k \in \operatorname{conv} K$ converge to $z$. By @thm:cvxs-caratheodory, $z_k = \sum_{i=1}^{n+1} \lambda_{k,i} x_{k,i}$ with $(\lambda_{k,1}, \dots, \lambda_{k,n+1}) \in \Delta_{n+1}$ and $x_{k,i} \in K$, where we add points with the weight 0 when fewer than $n + 1$ points are needed. The sequence of the points $(\lambda_{k,1}, \dots, \lambda_{k,n+1}, x_{k,1}, \dots, x_{k,n+1})$ is bounded, so by @thm:bolzano-weierstrass-rn a subsequence converges. The limit has its weights in the closed set $\Delta_{n+1}$ and its points in the closed set $K$. Along the subsequence $z_k$ tends to the convex combination of the limit points with the limit weights, so $z$ is that combination and lies in $\operatorname{conv} K$.
:::

In particular the hull of finitely many points is compact, so it is closed and bounded.

## Radon's theorem and Helly's theorem

The affine dependence in the proof of Carathéodory's theorem gives two more theorems on points and convex sets.

::: proposition prop:cvxs-radon (Radon's theorem)
Any $m \ge n + 2$ points of $\mathbb{R}^n$ can be split into two sets whose convex hulls meet.
:::

::: proof
Let the points be $x_1, \dots, x_m$. Since $m \ge n + 2$, as in the proof of @thm:cvxs-caratheodory there are $\mu_i$, not all 0, with $\sum_i \mu_i x_i = 0$ and $\sum_i \mu_i = 0$. Let $I = \{ i : \mu_i > 0 \}$ and $J = \{ i : \mu_i \le 0 \}$. Both sums $s = \sum_{i \in I} \mu_i$ and $\sum_{j \in J} (-\mu_j)$ are equal, and $s > 0$ since the $\mu_i$ are not all 0. So
$$ \sum_{i \in I} \frac{\mu_i}{s} x_i = \sum_{j \in J} \frac{-\mu_j}{s} x_j , $$
and both sides are convex combinations. The point lies in the hull of $\{ x_i : i \in I \}$ and in the hull of $\{ x_j : j \in J \}$.
:::

Example: the four points $(0, 0)$, $(2, 0)$, $(0, 2)$ and $(2, 2)$ of the plane split into the two diagonals, which meet at $(1, 1)$. The four points $(0, 0)$, $(3, 0)$, $(0, 3)$ and $(1, 1)$ split into $\{ (1, 1) \}$ and the triangle of the other three, which contains it.

::: proposition prop:cvxs-helly (Helly's theorem)
Let $C_1, \dots, C_m$ be convex sets in $\mathbb{R}^n$ with $m \ge n + 1$. If every $n + 1$ of them have a common point, then all of them have a common point.
:::

::: proof
We use induction on $m$. For $m = n + 1$ there is nothing to prove. Let $m \ge n + 2$, and assume the theorem for $m - 1$ sets. For each $i$ the $m - 1$ sets other than $C_i$ have a common point $x_i$ by induction. So $x_i \in C_k$ for every $k \ne i$. Split the $m \ge n + 2$ points $x_1, \dots, x_m$ by @prop:cvxs-radon into $\{ x_i : i \in I \}$ and $\{ x_j : j \in J \}$, and let $p$ be a common point of the two hulls. Fix $k$. If $k \in I$, then $k \notin J$, so $x_j \in C_k$ for every $j \in J$, and $p \in \operatorname{conv} \{ x_j : j \in J \} \subseteq C_k$. If $k \in J$, the same argument with $I$ gives $p \in C_k$. So $p$ lies in every $C_k$.
:::

The theorem needs finitely many sets, or compact sets. The half-lines $[k, \infty)$ of $\mathbb{R}$, for $k = 1, 2, \dots$, are convex, and each two of them meet, but no number lies in all of them.

## The affine hull and the relative interior

A segment in $\mathbb{R}^2$ has no interior points: each disc around a point of the segment leaves it. Yet the segment has inner points and end points, and the same holds for a triangle in $\mathbb{R}^3$. To speak of them we measure the interior inside the smallest plane that contains the set. A sum $\sum_i \lambda_i x_i$ with $\sum_i \lambda_i = 1$, and no condition on the signs of the $\lambda_i$, is an affine combination.

::: definition def:cvxs-affine-hull (Affine hull)
The **affine hull** $\operatorname{aff} S$ of a set $S \subseteq \mathbb{R}^n$ is the set of all affine combinations of finitely many points of $S$.
:::

The affine hull of two different points is the line through them, and the affine hull of three points that are not on one line is the plane through them. If $x_0 \in S$, then $\operatorname{aff} S = x_0 + V$, where $V$ is the subspace spanned by the vectors $x - x_0$ with $x \in S$: indeed $\sum_i \lambda_i x_i = x_0 + \sum_i \lambda_i (x_i - x_0)$ when $\sum_i \lambda_i = 1$. So the affine hull is a translate of a subspace, and it is closed. The dimension of a convex set $C$ is the dimension of this subspace $V$.

::: definition def:cvxs-relative-interior (Relative interior)
The **relative interior** of a convex set $C \subseteq \mathbb{R}^n$ is
$$ \operatorname{ri} C = \{ x \in C : B(x, r) \cap \operatorname{aff} C \subseteq C \text{ for some } r > 0 \} . $$
:::

For the segment from $(0, 0)$ to $(1, 0)$ in $\mathbb{R}^2$ the interior is empty, the affine hull is the $x$-axis, and the relative interior is the segment without its two end points. When $\operatorname{aff} C = \mathbb{R}^n$, the relative interior is the interior.

Every nonempty convex set $C$ has a point in its relative interior. Let $d$ be its dimension, and choose $d + 1$ points $x_0, \dots, x_d$ of $C$ such that the vectors $x_i - x_0$ span $V$. The points $x_0 + \sum_{i \ge 1} \lambda_i (x_i - x_0)$ with $\lambda_i > 0$ and $\sum_{i \ge 1} \lambda_i < 1$ form an open subset of $\operatorname{aff} C$ that lies in $C$. The barycentre $(x_0 + \dots + x_d)/(d + 1)$, with all $\lambda_i = 1/(d + 1)$, lies in this subset, so it is a point of $\operatorname{ri} C$. The segment principle @lem:cvxs-segment holds with the relative interior in place of the interior, with the same proof inside $\operatorname{aff} C$.

::: check chk:cvxs-hulls
1. Find the convex hull of the four points $(0, 0)$, $(2, 0)$, $(0, 2)$ and $(1, 1)$, and write $(\frac12, \frac12)$ as a convex combination of three of them.
2. Find a Radon partition of the five points $0$, $e_1$, $e_2$, $e_3$ and $e_1 + e_2 + e_3$ of $\mathbb{R}^3$.
3. What are the affine hull and the relative interior of the triangle with the corners $e_1$, $e_2$ and $e_3$ in $\mathbb{R}^3$?
:::
