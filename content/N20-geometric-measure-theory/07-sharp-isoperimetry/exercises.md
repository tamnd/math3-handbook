---
title: Exercises
---

All sets are measurable, and $n \ge 2$. Let $\kappa_n = n \omega_n^{1/n}$ be the constant in @eq:isop-inequality.

::: exercise exr:isop-rectangle {level=1}
Find the number $4\pi A / L^2$ for a rectangle with the sides $a$ and $b$. What happens for $b \to 0$?
:::

::: exercise exr:isop-best-rectangle {level=1}
Which rectangle of perimeter $L$ has the largest area? Prove it with the inequality of the means.
:::

::: exercise exr:isop-parallelogram {level=1}
A parallelogram has the corners $(0, 0)$, $(b, 0)$, $(b + sh, h)$ and $(sh, h)$. Symmetrize it in the direction of the $x$-axis. Compare the perimeters.
:::

::: exercise exr:isop-segments {level=1}
Let $p, q \in \mathbb{R}^2$, and let $A$ and $B$ be the segments from $0$ to $p$ and from $0$ to $q$. What is $A + B$, and what is its area? Compare with @thm:isop-brunn-minkowski.
:::

::: exercise exr:isop-wirtinger {level=2}
A closed $C^1$ curve $(x(\theta), y(\theta))$ has the period $2\pi$, the speed $1$ and $\int_0^{2\pi} x \, d\theta = 0$. Let $\mathcal{A} = \int_0^{2\pi} x y' \, d\theta$. Show with @thm:fwrk-wirtinger that
$$ 2\pi - 2\mathcal{A} = \int_0^{2\pi} (x'^2 - x^2) \, d\theta + \int_0^{2\pi} (y' - x)^2 \, d\theta \ge 0 . $$
Deduce $4\pi A \le L^2$ for simple closed curves, and find the curves with equality.
:::

::: exercise exr:isop-constants {level=2}
@prop:esm-isoperimetric has the constant $\frac{1}{2\sqrt n}$ in place of $\frac{1}{\kappa_n}$. Compute the ratio $\frac{\kappa_n}{2 \sqrt n}$ for $n = 2$ and $n = 3$, and its limit for $n \to \infty$.
:::

::: exercise exr:isop-concave {level=2}
Let $K \subset \mathbb{R}^n$ be compact and convex, and let $v(t)$ be the $(n-1)$-dimensional volume of $K \cap \{x_n = t\}$. Show that $v^{1/(n-1)}$ is concave on the interval on which the section is not empty.
:::

::: exercise exr:isop-box {level=2}
Show that a box $E$ with the sides $a_1, \dots, a_n$ satisfies $P(E) \ge 2n |E|^{(n-1)/n}$. When is there equality? Why does this agree with @thm:isop-inequality?
:::

::: exercise exr:isop-extremal {level=2}
Let $u \in BV(\mathbb{R}^n)$ with $u \ne 0$ and equality in @eq:isop-sobolev. Show that $u = c \, 1_B$ almost everywhere for a number $c$ and a ball $B$.
:::

::: exercise exr:isop-lp {level=2}
Let $1 \le p < \infty$, and let $u$ and $v$ be functions as in @def:isop-rearrangement. Show that $\lVert u^* \rVert_p = \lVert u \rVert_p$ and $\lVert u^* - v^* \rVert_p \le \lVert u - v \rVert_p$.
:::

::: exercise exr:isop-product {level=2}
Let $u, v \ge 0$ be functions as in @def:isop-rearrangement. Show that $\int uv \le \int u^* v^*$.
:::

::: exercise exr:isop-rope {level=2}
A rope of length $L$ lies on a meadow, and both ends are at a straight shore. Rope and shore enclose a region. Show that its area is at most $\frac{L^2}{2\pi}$, and find the best region.
:::

::: exercise exr:isop-random {level=2 compute=true}
Take the L-shaped polygon of Section 7.9. Compute the quotient $4\pi A / L^2$ after $10$ symmetrizations for the seeds $1$ to $5$. Then use only the directions of the two axes. What happens?
:::

::: exercise exr:isop-wulff-max {level=2}
Let $n = 2$ and $f(\nu) = \max(|\nu_1|, |\nu_2|)$. Find $W$ and $P_f(W)$, and compare with $P_f$ of the unit disc and of a square with sides parallel to the axes.
:::

::: exercise exr:isop-half-space {level=3}
Let $H = \{x_n > 0\}$, and let $E \subset H$ with $|E| < \infty$. Show that $P(E; H) \ge 2^{-1/n} \kappa_n |E|^{(n-1)/n}$, with equality for a half-ball. Show first that $P(F) \le 2 P(E; H)$ for the union $F$ of $E$ and its mirror image.
:::

::: exercise exr:isop-double-bubble {level=3}
Three arcs of class $C^2$ in the plane go from $p$ to $q$ and enclose two regions. The arc $\Gamma_3$ is the wall between them. Suppose that the total length has the derivative $0$ for all fields $X \in C_c^1(\mathbb{R}^2; \mathbb{R}^2)$ that keep both areas in first order. Show that each arc has constant curvature, that the arcs meet at angles of $120°$, and that @eq:isop-bubble-radii holds.
:::

::: exercise exr:isop-lean {level=3 lean=true}
Let $a_1, \dots, a_n \ge 0$ with $n \ge 1$. Show that $n \big( \prod_i a_i \big)^{1/n} \le \sum_i a_i$. This is the step $\operatorname{div} T \ge n (\det DT)^{1/n}$ of Section 7.3. Prove it in Lean with Mathlib.
:::

::: exercise exr:isop-fuglede {level=4 source=fuglede1989}
Let $E = \{ \rho (\cos \theta, \sin \theta) : 0 \le \rho < 1 + u(\theta) \}$ with a $2\pi$-periodic $u \in C^1(\mathbb{R})$ such that $|u| \le \frac1{10}$ and $|u'| \le \frac1{10}$. Let $|E| = \pi$, let the center of mass of $E$ be $0$, and let $D$ be the unit disc. Show that
$$ P(E) - 2\pi \ge \frac14 \int_0^{2\pi} u'^2 \, d\theta \qquad \text{and} \qquad |E \Delta D|^2 \le 8 \, (P(E) - 2\pi) . $$
:::

## Talk about it

1. Honeycombs, soap films and cells of plants have angles near $120°$. Which part of this does the first variation explain, and which part not?
2. The chapter has a proof with a map and a proof with sums of sets. What does each of them need, and which one tells more about equality?
3. A country wants a short border and a large area. Why are real borders far from circles?

Project: dip two wire frames into soap water and take photos of the films. Measure the angles where films meet. Compare them with @exr:isop-double-bubble.
