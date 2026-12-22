---
title: Geodesics that never meet again
---

Let $M$ be a complete manifold in which all sectional curvatures are at most $0$. We write $K \le 0$ for this. For $n = 1$ there are no sectional curvatures, and the condition is empty.

## What the curvature gives

Let $w, v \in T_pM$, and let $J$ be the Jacobi field along $\gamma(t) = \exp_p(tv)$ with $J(0) = 0$ and $J'(0) = w$. By @prop:jac-nonpositive the function $|J|$ is convex and $|J(t)| \ge t|w|$. There are no conjugate points, and by @eq:jac-expanding
$$ |d(\exp_p)_v(w)| \ge |w| \qquad \text{for all } v, w \in T_pM . $$ {#eq:chad-expand}
In the plane there is equality. So neighbouring geodesics from $p$ separate at least as fast as in the plane, and two geodesics that are close together at the start do not meet.

## Why geodesics can still meet

On the flat torus $\mathbb{R}^2/\mathbb{Z}^2$ we have $K = 0$. The geodesics $t \mapsto (t, 0)$ and $t \mapsto (0, t)$ from $p = (0, 0)$ separate at a right angle, and they meet again in $p$ at the time $1$. The curvature did not bend them. They meet because the points $(1, 0)$ and $(0, 1)$ of the plane are the same point of the torus.

The hyperboloid $x^2 + y^2 - z^2 = 1$ is simpler. It has $K < 0$. The two halves of the waist circle $z = 0$ are geodesics from $(1, 0, 0)$, and they meet in $(-1, 0, 0)$. Together they go once around the surface, and no homotopy in the surface moves one half to the other with fixed ends.

In both cases the geodesics meet in $M$, but their lifts to the universal cover do not. The tangent space $T_pM$ keeps the vectors $v \ne w$ apart even if $\exp_p v = \exp_p w$. The next section shows that $T_pM$ with the right metric *is* the universal cover.

::: check chk:chad-opening
1. Let $M$ be complete with $K \le 0$. Can the point $\exp_p(v)$ be conjugate to $p$ along $t \mapsto \exp_p(tv)$?
2. Find two geodesics from $(0, 0)$ on the torus $\mathbb{R}^2/\mathbb{Z}^2$ that meet first in $(\frac{1}{2}, \frac{1}{2})$.
3. The torus of revolution in $\mathbb{R}^3$ has points with $K > 0$ and points with $K < 0$. Which part of this section fails for it?
:::
