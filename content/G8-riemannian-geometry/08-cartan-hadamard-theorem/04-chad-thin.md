---
title: Thin triangles
---

The cosine inequality compares one side with the plane. The next theorem compares all chords of a triangle. For three points $x, y, z$ of the Hadamard manifold $H$, a *comparison triangle* is a triangle $\bar{x}, \bar{y}, \bar{z}$ in the plane with the same three sides. It is unique up to an isometry of the plane. A point $a$ on the side $xy$ has the *comparison point* $\bar{a}$ on the segment $\bar{x}\bar{y}$ with $|\bar{x} - \bar{a}| = d(x, a)$.

::: theorem thm:chad-cat0 (Triangles are thin)
1. Let $p \in H$, and let $c \colon [0, 1] \to H$ be a geodesic of length $L$. Then for $t \in [0, 1]$
$$ d(p, c(t))^2 \le (1 - t) \, d(p, c(0))^2 + t \, d(p, c(1))^2 - t(1 - t) L^2 . $$ {#eq:chad-cat0}
2. Let $a, b$ be points on the sides of the triangle $x, y, z$, with the comparison points $\bar{a}, \bar{b}$. Then $d(a, b) \le |\bar{a} - \bar{b}|$.
:::

::: proof
For 1, let $h(t) = d(p, c(t))^2 - L^2 t^2$. By @prop:chad-convex, 1, $h'' \ge 2L^2 - 2L^2 = 0$. So $h(t) \le (1 - t)h(0) + t h(1)$, and this is the claim. In the plane $h'' = 0$, and there is equality.

For 2, if $a$ and $b$ lie on one side, both distances are equal. Otherwise let $a$ be on $xy$ and $b$ on $xz$, at the fraction $t$ of the way from $x$ to $z$. First take $p = z$ and the side $xy$ in 1. In the plane there is equality with the same numbers on the right side, so $d(z, a) \le |\bar{z} - \bar{a}|$. Now take $p = a$ and the side $xz$:
$$ d(a, b)^2 \le (1 - t) \, d(a, x)^2 + t \, d(a, z)^2 - t(1 - t) \, d(x, z)^2 . $$
Here $d(a, x) = |\bar{a} - \bar{x}|$ and $d(a, z) \le |\bar{a} - \bar{z}|$. So the right side is at most $|\bar{a} - \bar{b}|^2$.
:::

The two chords of @fig:chad-triangle show the size of the effect.

::: figure fig:chad-triangle {fig=g8-chad-triangle width=1.0}
(a) A triangle in $\mathbb{H}^2$ with the sides $d(x, y) = 3$, $d(x, z) = 2.8$ and $d(y, z) = 3.2$. The point $a$ is the middle of $xy$, and $b$ is at $\frac{3}{5}$ of the way from $x$ to $z$. The chord has $d(a, b) = 1.175$. (b) The comparison triangle, where the chord has the length $1.759$. The angle sums are $74.6°$ and $180°$.
:::

Statement 2 speaks only of distances, not of tensors or derivatives. So it makes sense in spaces that are not manifolds, and the last section of this chapter comes back to this. On the sphere the inequality fails. In a triangle with three right angles all sides are $\frac{\pi}{2}$. The distance from a corner to the middle of the opposite side is $\frac{\pi}{2}$, and the comparison value is $\frac{\sqrt{3}}{2} \cdot \frac{\pi}{2}$.

## The nearest point of a convex set

::: proposition prop:chad-projection (Projection)
Let $C \subseteq H$ be a nonempty closed convex set. Each $x \in H$ has exactly one nearest point $\pi_C(x)$ in $C$. For all $y \in C$
$$ d(x, y)^2 \ge d(x, \pi_C(x))^2 + d(\pi_C(x), y)^2 , $$ {#eq:chad-projection}
and the map $\pi_C \colon H \to C$ is continuous.
:::

::: proof
Closed balls of $H$ are compact (@thm:hori-hopf-rinow), so $x$ has a nearest point $q$ in $C$. Let $y \in C$, and let $c$ be the geodesic from $q$ to $y$. It lies in $C$, so by @eq:chad-cat0
$$ d(x, q)^2 \le d(x, c(t))^2 \le (1 - t) \, d(x, q)^2 + t \, d(x, y)^2 - t(1 - t) \, d(q, y)^2 . $$
Subtract $(1 - t) d(x, q)^2$, divide by $t$, and let $t \to 0$. This is @eq:chad-projection for $q$. If $y$ is a nearest point too, then it gives $d(q, y) = 0$.

For the continuity let $x_i \to x$ and $q_i = \pi_C(x_i)$. Then $d(x_i, q_i) \le d(x_i, q)$, so the sequence $q_i$ is bounded. The limit $q'$ of a convergent subsequence lies in $C$ and has $d(x, q') \le d(x, q)$, so $q' = q$. Hence $q_i \to q$.
:::

On the sphere uniqueness fails: each point of the equator is a nearest point to the north pole. @exr:chad-projection shows more in $H$: the map $\pi_C$ does not increase distances.

::: check chk:chad-thin
1. Where does the proof of 2 of @thm:chad-cat0 use statement 1 twice?
2. Which triangles of $\mathbb{R}^n$ have equality in 2 of @thm:chad-cat0?
3. Let $C$ be the image of a geodesic of $\mathbb{H}^2$. What is the angle at $\pi_C(x)$ between $C$ and the geodesic to $x \notin C$?
:::
