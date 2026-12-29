---
title: Exercises
---

::: exercise exr:cbod-four-bodies {level=1}
Find the support functions of the triangle $\operatorname{conv}\{0, e_1, e_2\}$, the disc $B(c, r)$, the rectangle $[0, a] \times [0, b]$ and the segment $[p, q]$ in $\mathbb{R}^2$, with $a, b, r \ge 0$.
:::

::: exercise exr:cbod-dilates {level=1}
Show that $\lambda K + \mu K = (\lambda + \mu) K$ for a convex set $K$ and $\lambda, \mu \ge 0$. Show that $A + A \ne 2A$ for $A = \{0, 1\} \subseteq \mathbb{R}$.
:::

::: exercise exr:cbod-faces-direct {level=1}
Prove $F(K + L, u) = F(K, u) + F(L, u)$ from the definitions, with no derivatives. Then find the faces of $[0, 1]^2 + \operatorname{conv}\{0, e_1, e_2\}$ in the directions $e_1$, $e_2$ and $(1, 1)$.
:::

::: exercise exr:cbod-square-disc-distance {level=1}
Show with @eq:cbod-metric that the square $[-1, 1]^2$ and the disc $B$ have the distance $\sqrt{2} - 1$.
:::

::: exercise exr:cbod-ellipse-width {level=1}
Show that the ellipse $x_1^2/a^2 + x_2^2/b^2 \le 1$ has the width $2(a^2 u_1^2 + b^2 u_2^2)^{1/2}$ in the direction $u$. Find its least and its largest width.
:::

::: exercise exr:cbod-ellipse-polygons {level=2 compute=true}
Let $E$ be the ellipse $x_1^2/4 + x_2^2 \le 1$, and let $P_m$ be the polygon with the corners $(2\cos(2\pi k/m), \sin(2\pi k/m))$, $k = 0, \dots, m - 1$. Compute $d_H(P_m, E)$ from the support functions for $m = 8, 16, 32, 64, 128$. Guess the limit of $m^2 d_H(P_m, E)$, and explain it.
:::

::: exercise exr:cbod-hull-union {level=2}
Show that $h_{\operatorname{conv}(K \cup L)} = \max(h_K, h_L)$. Is $\min(h_K, h_L)$ a support function?
:::

::: exercise exr:cbod-abc {level=2}
For which real $a, b, c$ is $h(x) = a|x_1| + b|x_2| + c(x_1^2 + x_2^2)^{1/2}$ a support function? Describe the body.
:::

::: exercise exr:cbod-lean-sum {level=2 lean=true}
In Lean take the space `EuclideanSpace` over the real numbers with the index type `Fin n`. State and prove: if $a$ is the greatest value of $\langle x, u \rangle$ on a set $A$ and $b$ is the greatest value on $C$, then $a + b$ is the greatest value on $A + C$. Use `open Pointwise`, `IsGreatest`, `Set.add_mem_add` and `inner_add_left`.
:::

::: exercise exr:cbod-area-h {level=2}
Let $K \subseteq \mathbb{R}^2$ have a support function $h(\theta)$ of class $C^2$ with $h + h'' > 0$. Show that $x(\theta) = h(\theta) u(\theta) + h'(\theta) u^\perp(\theta)$ is the point of $F(K, u(\theta))$, and that $\operatorname{vol}(K) = \frac12 \int_0^{2\pi} (h^2 - h'^2) \, d\theta$. Check the formula for an ellipse.
:::

::: exercise exr:cbod-bounded-above {level=2}
Show that a convex function on $\mathbb{R}^n$ that is bounded above is constant.
:::

::: exercise exr:cbod-c1 {level=2}
Let $f$ be convex on an open convex set $U$, and let $f$ have a derivative at each point of an open set $V \subseteq U$. Show that $\nabla f$ is continuous on $V$.
:::

::: exercise exr:cbod-square-summand {level=3}
Let $Q = [0, 1]^2$. Show that a plane convex body $M$ is $Q + K$ for some convex body $K$ if and only if $F(M, \pm e_1)$ and $F(M, \pm e_2)$ are segments of length at least $1$.
:::

::: exercise exr:cbod-farthest {level=3}
Let $\{x\} = F(K, u)$ with $|u| = 1$, let $D = \operatorname{diam} K$ and $c_t = x - tu$. Show that each point $y_t$ of $K$ farthest from $c_t$ has $\langle y_t, u \rangle \ge h_K(u) - D^2/(2t)$, and that $y_t \to x$ as $t \to \infty$. Deduce that $K$ is the closed convex hull of the points that are farthest from some point of $\mathbb{R}^n$.
:::

::: exercise exr:cbod-reuleaux-polygons {level=3}
Let $N = 2m + 1$ with $m \ge 1$, and let $v_0, \dots, v_{N-1}$ be the corners of a regular $N$-gon with $|v_0 - v_m| = 1$. Join $v_k$ to $v_{k+1}$ by the arc of radius $1$ about the opposite corner. Show that the arcs bound a body of constant width $1$ with the area
$$ A_N = \frac{N}{2} R^2 \sin\frac{2\pi}{N} + \frac{N}{2} \Big( \frac{\pi}{N} - \sin\frac{\pi}{N} \Big) , \qquad R = \frac{1}{2\sin(m\pi/N)} . $$
Compute $A_3, A_5, A_7, A_9$ and the limit as $N \to \infty$.
:::

::: exercise exr:cbod-shapley-folkman {level=3}
Let $A_1, \dots, A_m \subseteq \mathbb{R}^n$ be compact. Show that each point of $\operatorname{conv} A_1 + \dots + \operatorname{conv} A_m$ is a sum $x_1 + \dots + x_m$ with $x_i \in \operatorname{conv} A_i$ and $x_i \in A_i$ for all but at most $n$ indices. Show with $A_i = \{0, e_i\}$ that $n$ cannot be replaced by $n - 1$.
:::

::: exercise exr:cbod-perimeter-width {level=3}
Show that a plane convex body $K$ with more than one point has $\operatorname{per}(K) \ge \pi \min_u w_K(u)$, with equality only for bodies of constant width. Deduce that an ellipse with the same perimeter and the same least width as a disc is a translate of this disc.
:::

::: exercise exr:cbod-blaschke-lebesgue {level=4 source=harrell2002}
Show that each plane body of constant width $1$ has an area at least $(\pi - \sqrt{3})/2$, the area of the Reuleaux triangle.
:::

## Talk about it

1. A support function determines a convex body. What does $h_A$ determine for a compact set $A$ that is not convex?
2. The Reuleaux triangle and the disc of diameter $1$ have the same widths and the same perimeter. Explain to a friend what tells them apart.
3. Which proofs of this chapter use that a body is bounded? What fails for closed convex sets that are not bounded?

Project: write a program that takes samples of a sublinear function on the circle, builds the body by @eq:cbod-body-of-h and draws it. Test it on the Reuleaux triangle and on the functions of @exr:cbod-abc.
