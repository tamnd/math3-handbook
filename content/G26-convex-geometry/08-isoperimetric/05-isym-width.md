---
title: Diameter and mean width
---

The isoperimetric inequality bounds the volume by the surface area. Two other sizes of a body also bound its volume: the diameter and the mean width $w(K)$ of @def:cbod-width. In both cases the ball is the best body.

## The isodiametric inequality

::: theorem thm:isym-isodiametric (The isodiametric inequality) {lean="none: Mathlib has Metric.diam and EuclideanSpace.volume_ball, and no isodiametric inequality"}
Let $A \subseteq \mathbb{R}^n$ be a nonempty compact set with $\operatorname{diam} A \le d$, where $d > 0$. Then
$$ \operatorname{vol}(A) \le \kappa_n \Big( \frac{d}{2} \Big)^n . $$ {#eq:isym-isodiametric}
Equality holds if and only if $A$ is a ball of radius $\frac{d}{2}$.
:::

::: proof
First let $A = K$ be a convex body, and put $M = \frac12 K + \frac12 (-K)$. For $x, y \in K$ we have $|\frac12 (x - y)| \le \frac{d}{2}$, so $M \subseteq \frac{d}{2} B$. By @thm:brmk-compact and $\operatorname{vol}(-K) = \operatorname{vol}(K)$,
$$ \operatorname{vol}(M)^{1/n} \ge \tfrac12 \operatorname{vol}(K)^{1/n} + \tfrac12 \operatorname{vol}(-K)^{1/n} = \operatorname{vol}(K)^{1/n} . $$
So $\operatorname{vol}(K) \le \operatorname{vol}(M) \le \kappa_n (d/2)^n$.

Let equality hold. Then $K$ has interior points, and $M$ is a convex body in $\frac{d}{2} B$ with the same volume. If a point $z \in \frac{d}{2} B$ were not in $M$, a ball about $z$ would miss $M$ and meet the interior of $\frac{d}{2} B$ in an open set, and $M$ would have a smaller volume. So $M = \frac{d}{2} B$. Also equality holds in the Brunn-Minkowski inequality for $K$ and $-K$ with $t = \frac12$. By @thm:brmk-equality, $-K = \lambda K + x$, and $\lambda = 1$ since the volumes are equal. So $M = \frac12 K + \frac12 (K + x) = K + \frac12 x$, since $\frac12 K + \frac12 K = K$ for a convex set. Thus $K = \frac{d}{2} B - \frac12 x$ is a ball.

Now let $A$ be compact. Its convex hull $K$ is compact by @cor:cvxh-hull-compact, and $\operatorname{diam} K = \operatorname{diam} A$. A convex combination $x = \sum_i \lambda_i a_i$ of points of $A$ has $|x - y| \le \sum_i \lambda_i |a_i - y| \le d$ for each $y \in A$, and then the same step with $x$ in place of $y$ gives the claim for two points of $K$. So $\operatorname{vol}(A) \le \operatorname{vol}(K) \le \kappa_n (d/2)^n$. If equality holds, $K$ is a ball of radius $\frac{d}{2}$ with $\operatorname{vol}(K \setminus A) = 0$. A point of $K$ that is not in the closed set $A$ would have a ball about it in $K \setminus A$ with a positive volume in $K$. So $A = K$.
:::

The volume N20 proves @thm:hcov-isodiametric for all sets, with Steiner symmetrization in place of the Brunn-Minkowski inequality. It treats the case of equality for compact convex sets in an exercise. The proof above needs compact sets, and it gives the case of equality for all of them.

A set of diameter $d$ need not lie in a ball of diameter $d$ (@pit:hcov-ball). The set $M$ of the proof is the way around this. Let $T$ be the equilateral triangle with side $1$. Its area is $\frac{\sqrt3}{4} = 0.4330$, and its circumradius is $\frac{1}{\sqrt3} = 0.5774$. The set $\frac12 (T - T)$ is the regular hexagon with side $\frac12$. It has the area $\frac{3\sqrt3}{8} = 0.6495$ and the circumradius $\frac12$, and it lies in the disc of area $\frac{\pi}{4} = 0.7854$ (@fig:isym-diameter).

::: figure fig:isym-diameter {fig=g26-isym-diameter width=0.8}
The triangle $T$ with side $1$, its reflection $-T$, and the hexagon $\frac12 (T - T)$ in the disc of radius $\frac12$. The triangle does not fit in this disc, but the hexagon does, and its area is at least that of $T$.
:::

## Urysohn's inequality

::: theorem thm:isym-urysohn (Urysohn's inequality) {lean="none: Mathlib has no mixed volumes and no mean width"}
Let $K$ be a convex body in $\mathbb{R}^n$. Then
$$ \operatorname{vol}(K) \le \kappa_n \Big( \frac{w(K)}{2} \Big)^n . $$ {#eq:isym-urysohn}
If $K$ has interior points, equality holds if and only if $K$ is a ball.
:::

This is **Urysohn's inequality**. Among the convex bodies of a given volume the balls have the least mean width.

::: proof
Use @thm:mixv-first with $B$ in the first place and $K$ in the second: $V(B[n-1], K)^n \ge \kappa_n^{n-1} \operatorname{vol}(K)$. By @eq:mixv-ball-measure, $V(B[n-1], K) = \frac{\kappa_n}{2} w(K)$. So $\kappa_n^n (w(K)/2)^n \ge \kappa_n^{n-1} \operatorname{vol}(K)$. Divide by $\kappa_n^{n-1}$. If $K$ has interior points, @thm:mixv-first gives equality exactly when $K = \lambda B + x$ with $\lambda > 0$.
:::

The width $w_K(u) = h_K(u) + h_K(-u)$ is the distance between two parallel supporting hyperplanes, so $w_K(u) \le \operatorname{diam} K$, and its mean has $w(K) \le \operatorname{diam} K$. So @eq:isym-urysohn implies @eq:isym-isodiametric for convex bodies. If $K$ is a convex body with equality in @eq:isym-isodiametric, then $\kappa_n (w/2)^n \ge \operatorname{vol}(K) = \kappa_n (d/2)^n$ with $w \le d$. So equality holds in @eq:isym-urysohn, and $K$ is a ball. This is a second proof of the case of equality for convex bodies.

In the plane $w(K) = \operatorname{per}(K)/\pi$ by @eq:cbod-perimeter, and @eq:isym-urysohn becomes $A \le L^2/(4\pi)$. So in the plane Urysohn's inequality is the isoperimetric inequality again. For the triangle $T$ above, $L = 3$ gives the bound $\frac{9}{4\pi} = 0.7162$, which is better than the bound $0.7854$ from the diameter. In space the computation of @ex:mixv-tetrahedron gives the mean width $w = 3(\pi - \theta)/(2\pi) = 0.9123$, $\theta = \arccos \frac13$, for the regular tetrahedron with edge $1$. Its volume is $\frac{\sqrt2}{12} = 0.1179$. Urysohn's inequality gives the bound $0.3975$, and the isodiametric inequality gives $\frac{\pi}{6} = 0.5236$.

::: check chk:isym-width

1. Show that the hexagon $\frac12 (T - T)$ has the area $\frac{3\sqrt3}{8}$.
2. The Reuleaux triangle of width $1$ has the area $\frac12 (\pi - \sqrt3) = 0.7048$. Why do @eq:isym-isodiametric and @eq:isym-urysohn give the same bound for it?
3. Where does the proof of @thm:isym-isodiametric for a convex body use that $K$ is convex?
:::
