---
title: Ovals inside ovals
---

Take the two symmetric matrices
$$ A = \frac13 \begin{pmatrix} 3 & 0 & 1 & 0 \\ 0 & -3 & 0 & 0 \\ 1 & 0 & 1 & 0 \\ 0 & 0 & 0 & -1 \end{pmatrix} , \qquad B = \frac13 \begin{pmatrix} 0 & 3 & 0 & 0 \\ 3 & 0 & 0 & 1 \\ 0 & 0 & 0 & 1 \\ 0 & 1 & 1 & 0 \end{pmatrix} $$
and the polynomial $p(x, y) = \det(I + x A + y B)$ of degree 4. Without the two entries that couple the blocks, $p$ would be $(1 - x^2 - y^2)(1 - (x^2 + y^2)/9)$, and its zero set would be two circles. With them,
$$ 81 \, p = 81 - 99 x^2 - 99 y^2 + 12 x^3 - 12 x y^2 + 6 x^4 + 16 x^2 y^2 - 6 x y^3 + 9 y^4 . $$
The zero set $Z$ of $p$ is the curve of @fig:hpbl-ovals: two closed curves, one inside the other.

::: figure fig:hpbl-ovals {fig=c17-hpbl-ovals width=0.9}
The curve $\det(I + x A + y B) = 0$. The inner oval bounds the convex set where $I + x A + y B \succ 0$. The outer oval bounds a set that is not convex. The line $y = 0$ meets the curve in the four marked points.
:::

Why is the picture like this? Take a line through the origin, the points $s (\cos\theta, \sin\theta)$ with $s \in \mathbb{R}$. Put $M = \cos\theta \, A + \sin\theta \, B$. This matrix is symmetric, so it has real eigenvalues $\mu_1 \ge \mu_2 \ge \mu_3 \ge \mu_4$ by the spectral theorem (@thm:spectral-real), and
$$ p(s \cos\theta, s \sin\theta) = \det(I + s M) = \prod_{j=1}^4 (1 + s \mu_j) . $$
The line meets $Z$ at the points with $s = -1/\mu_j$, one for each $\mu_j \ne 0$. All of them are real. So *every root of $s \mapsto p(s \cos\theta, s \sin\theta)$ is real.*

If some $\mu_j$ were $0$, the degree in $s$ would drop below 4, and the line would meet $Z$ in fewer points of the plane. In the projective plane the missing points lie on the line at infinity. For our $A$ and $B$ this does not happen. The binary form
$$ 81 \det(x A + y B) = 6 x^4 + 16 x^2 y^2 - 6 x y^3 + 9 y^4 $$
is at least $6 x^4 + 13 x^2 y^2 + 6 y^4$, since $6 \lvert x y^3 \rvert \le 3 x^2 y^2 + 3 y^4$. So $\det M > 0$ for every $\theta$, and every line through the origin meets $Z$ in four points, counted with multiplicity.

The eigenvalues of $M$ depend continuously on $\theta$, and none of them is ever $0$. At $\theta = 0$ two of them are positive and two are negative, so this holds for every $\theta$. On the ray $s > 0$ the curve is met at $s = 1/\lvert \mu_3 \rvert$ and $s = 1/\lvert \mu_4 \rvert$, and the ray with $s < 0$ is met twice in the same way. The nearer points form the inner oval, and the farther points form the outer oval.

On the line $y = 0$ the numbers are exact. Here
$$ p(x, 0) = (1 - x) \Big( 1 - \frac{x}{3} \Big) \Big( 1 + \frac{4 x}{3} + \frac{2 x^2}{9} \Big) , $$
with the zeros $x = 1$ and $x = 3$, and $x = -3 \pm \frac32 \sqrt2$, which are about $-0.879$ and $-5.121$. The inner oval crosses the axis at $-0.879$ and $1$, the outer oval at $-5.121$ and $3$.

The inner oval is the boundary of the component of the origin in the set $p \ne 0$. That component is the set of $(x, y)$ with $I + x A + y B \succ 0$: along each ray from $0$ the matrix stays positive definite until the first zero of $p$. A set of this kind is convex, since it is the preimage of the convex cone of positive definite matrices under an affine map. Its closure, the set where $I + x A + y B \succeq 0$, is a spectrahedron (@def:cprg-spectrahedron). The region inside the outer oval is not convex, as the figure shows.

So the convexity came from matrices. But the argument used only one fact: every line through the origin meets the curve in real points only. Is that fact enough? This chapter shows that it is. Polynomials with this property are called hyperbolic. Gårding proved that the inner region is always convex, and much more. The chapter then asks whether every such region comes from matrices after all.

::: check chk:hpbl-opening
(a) Check that $p(1, 0) = 0$ and $p(0, 0) = 1$. (b) Take $A = \operatorname{diag}(1, -1)$ and $B = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$. Find $\det(I + x A + y B)$ and its zero set. (c) For a symmetric $M$ with eigenvalues $2, 0, -1$, in how many points does the line $s \mapsto \det(I + s M)$ vanish?
:::
