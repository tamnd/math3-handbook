---
title: Solutions
---

## Check yourself

::: answer chk:cnq-conics
1. $a = 5$, $b = 3$, so $e = \sqrt{1 - 9/25} = 4/5$. The foci are $(\pm 4, 0)$ and the directrices are $x = \pm 25/4$.
2. The plane is less steep than the lines of the cone, since $60° > 45°$. So the section is an ellipse, with $e = \cos 60° / \cos 45° = 1/\sqrt2$.
3. $a = 3$ and $c = 5$, so $b^2 = 16$ and the hyperbola is $x^2/9 - y^2/16 = 1$.
:::

::: answer chk:cnq-matrices
1. $\hat A$ has the rows $(0, 1, -2)$, $(1, 0, 3)$ and $(-2, 3, -1)$.
2. Yes: $\det \hat A = -\det A = 0$. The conic is $(x + 2y - 1)(x + 2y + 1)$, two parallel lines.
3. It does not change, since the matrix $\hat M$ of a translation has $\det \hat M = 1$.
:::

::: answer chk:cnq-euclidean
1. $\operatorname{tr} A = 0$, $\det A = -1/4$ and $\det \hat A = 1/4$.
2. $\lambda = \pm 1/2$ and $k = -1$, so $x^2/2 - y^2/2 - 1$, with $a = b = \sqrt2$.
3. $\operatorname{tr} A = 1$ and $\det \hat A = -1/4$, so $p^2 = 1/4$ and $p = 1/2$.
:::

::: answer chk:cnq-affine
1. $\det A = -3$ and $\det \hat A = 3 \ne 0$: a hyperbola.
2. $\det A = 0$ and $\det \hat A = -1/4 \ne 0$: a parabola.
3. The imaginary ellipse and the two imaginary parallel lines have no real point. The point has exactly one.
:::

::: answer chk:cnq-quadrics
1. It is $x^2 + y^2 - (z + 1)^2 + 1$, a hyperboloid of two sheets.
2. The lines $x = 1$, $z = y$ and $y = 1$, $z = x$.
3. Rows 2, 3 and 8, where $\hat A$ has an even number of negative eigenvalues and none is zero.
:::

::: answer chk:cnq-five-points
1. $A P + b = (2, 4)$, so the tangent line is $2(x - 2) + 4(y - 1) = 0$, or $x + 2y = 4$.
2. Yes, $y(y - 1)$. No four of the points lie on a line, so it is unique. It is degenerate, since three points lie on $y = 0$.
3. $x(x - 1)$, $y(y - 1)$ and $(x - y)(x + y - 1)$.
:::

::: answer chk:cnq-compute
1. All diagonal entries are $0$, so add row and column $2$ to row and column $1$. This gives the rows $(2, 1)$ and $(1, 0)$. The pivot $2$ is positive, and clearing its row and column leaves $-1/2$. The signature is $(1, 1)$.
2. $A$ has the signature $(0, 2)$, so the program swaps the signs and finds $(2, 0)$ and $(2, 1)$: an ellipse.
3. $\alpha = 1$, $\beta = 0$, $\gamma = -1$, and $\beta^2 - \alpha \gamma = 1 > 0$. The line meets the parabola in the two points $(\pm 1, 1)$.
:::

## Exercises

::: solution exr:cnq-type-ellipse
$A$ has the rows $(3, 1)$ and $(1, 3)$, with the eigenvalues $4$ on $(1, 1)/\sqrt2$ and $2$ on $(1, -1)/\sqrt2$. In these coordinates the conic is $4 s_1^2 + 2 s_2^2 = 1$, an ellipse with the centre $0$. Its axes are the lines $y = x$ and $y = -x$, with the semi-axes $1/2$ along $y = x$ and $1/\sqrt2$ along $y = -x$.
:::

::: solution exr:cnq-ecc-axes
$e = \sqrt{1 - b^2/a^2} = \sqrt{1 - 25/169} = 12/13$, and the foci $(\pm e a, 0) = (\pm 12, 0)$ are $24$ apart. $e = 1/2$ exactly when $b^2 / a^2 = 3/4$, that is, when $b = (\sqrt3/2) a$.
:::

::: solution exr:cnq-parabola-matrix
The conic is $q = x^2 + 2x - y$, so $A = \operatorname{diag}(1, 0)$, $b = (1, -1/2)$ and $c = 0$. $\hat A$ has the rows $(1, 0, 1)$, $(0, 0, -1/2)$ and $(1, -1/2, 0)$. $\det A = 0$ and $\det \hat A = -1/4$. $A$ has the signature $(1, 0)$, and $\hat A$ has $(2, 1)$, since $\det \hat A < 0$ and $a_{11} > 0$. This is the parabola of the table.
:::

::: solution exr:cnq-degenerate-family
$\hat A$ has the rows $(1, 0, 1)$, $(0, -1, 0)$, $(1, 0, t)$, and $\det \hat A = 1 - t$. So the conic is degenerate for $t = 1$, when it is $(x + 1)^2 - y^2 = (x + 1 - y)(x + 1 + y)$: the lines $y = x + 1$ and $y = -x - 1$, which cross at $(-1, 0)$.
:::

::: solution exr:cnq-normal-form
$A$ has the rows $(1, 2)$ and $(2, 1)$, with the eigenvalues $3$ on $(1, 1)/\sqrt2$ and $-1$ on $(1, -1)/\sqrt2$. The centre solves $A t = (3, 3)$, so $t = (1, 1)$, and $q(t) = 2$. So $q = 3 s_1^2 - s_2^2 + 2$. Multiply by $-1/2$ and swap the axes: the normal form is $x^2/2 - y^2/(2/3) - 1$, a hyperbola with the centre $(1, 1)$ and its focal axis along $(1, -1)$. Check: $\operatorname{tr} A = 2 = 3 - 1$, $\det A = -3$ and $\det \hat A = -6$, so $k = -6 / -3 = 2$.
:::

::: solution exr:cnq-five-concrete
Write $q = a x^2 + h xy + a' y^2 + d x + e y + c$. The point $(0, 0)$ gives $c = 0$, then $(1, 0)$ gives $d = -a$ and $(0, 1)$ gives $e = -a'$. The points $(2, 1)$ and $(1, 2)$ give $2a + 2h = 0$ and $2a' + 2h = 0$. So $a = a' = -h$, and with $a = 1$ the conic is $x^2 - xy + y^2 - x - y$. It has $\det A = 3/4 > 0$ and $\det \hat A = -3/4$, of the sign opposite to $a_{11}$, so it is an ellipse.
:::

::: solution exr:cnq-hyperboloid-lines
Here $w = (1, 1)$, $z = 1$ and $J w = (-1, 1)$, so $u_\pm = ((1, 1) \pm (-1, 1))/2$, that is $u_+ = (0, 1)$ and $u_- = (1, 0)$. The lines are $(1, 1 + t, 1 + t)$ and $(1 + t, 1, 1 + t)$. On the first, $1 + (1 + t)^2 - (1 + t)^2 = 1$, and the second is the same with $x$ and $y$ swapped.
:::

::: solution exr:cnq-hyperbola-reflect
Let $|PF_1| - |PF_2| = 2a$, let $\ell$ be the bisector of the angle $F_1 P F_2$, and let $F_2'$ be the mirror image of $F_2$ in $\ell$. It lies on the segment $P F_1$, with $|F_1 F_2'| = 2a$. For $X \in \ell$ with $X \ne P$, the triangle inequality gives $|XF_1| - |XF_2| = |XF_1| - |XF_2'| < 2a$. In standard coordinates, with $F_2 = (c, 0)$, the points of the half plane $x > 0$ with $|XF_1| - |XF_2| > 2a$ are those with $g = x^2/a^2 - y^2/b^2 - 1 > 0$, by @thm:cnq-two-foci. So $g \le 0$ on $\ell$ near $P$, and $t = 0$ is a double root of $g(P + t v)$ for $v$ along $\ell$. So $\ell$ is the tangent at $P$.
:::

::: solution exr:cnq-three-models
By @thm:cnq-affine-classification an affine map moves the conic to the ellipse $x^2 + y^2 - 1$, the hyperbola $x^2 - y^2 - 1$ or the parabola $x^2 - y$, since the other six forms are degenerate or have no real point. The ellipse is the circle. The linear map $u = x - y$, $v = x + y$ turns $x^2 - y^2 - 1$ into $uv - 1$. The parabola is $y = x^2$.
:::

::: hint exr:cnq-two-spheres
The second sphere touches the other side of $\Pi$ at $F_2$ and touches $K$ along a circle $C_2$. For $P$ on the ellipse, $|PF_1| = |PQ_1|$ and $|PF_2| = |PQ_2|$, where $Q_1$, $Q_2$ are the points where the line $VP$ meets $C_1$ and $C_2$, since two tangent segments from a point to a sphere are equal. $P$ lies between $Q_1$ and $Q_2$.
:::

::: hint exr:cnq-invariant-shape
For the ellipse $x^2/a^2 + y^2/b^2 - 1$, $\det A = 1/(a^2 b^2)$ and $\det \hat A = -1/(a^2 b^2)$. Use @prop:cnq-invariants for the invariance. For @ex:cnq-euclidean, $1296 / 36^{3/2} = 6 = 3 \cdot 2$.
:::

::: hint exr:cnq-ruling-meet
Use the lines through the waist circle: the line of the first ruling through $(\cos\varphi, \sin\varphi, 0)$ has the direction $(-\sin\varphi, \cos\varphi, 1)$, and the line of the second has the direction $(\sin\varphi, -\cos\varphi, 1)$. Solve for a common point. The line of the first ruling through the angle $\varphi$ and the line of the second through the angle $\varphi + \pi$ are parallel.
:::

::: hint exr:cnq-no-lines
Put $p + t v$ into the equation and look at the coefficient of $t^2$. On the hyperboloid $|z| \ge 1$, so a line with $v_3 \ne 0$ leaves it, and a line with $v_3 = 0$ needs $v_1^2 + v_2^2 = 0$. On the paraboloid the coefficient $v_1^2 + v_2^2$ must be $0$, so the line is vertical.
:::

::: hint exr:cnq-compute-five
Skip the draws with a repeated point. In one run about $63\%$ of the draws gave hyperbolas, $27\%$ ellipses and $8\%$ degenerate conics, mostly because three points fell on a line, and no parabola appeared: a parabola needs $\det A = 0$, one more equation. The tangent line at $P_1$ has the direction $J(A P_1 + b)$.
:::

::: hint exr:cnq-cylinder
Each sphere of radius $r$ inside the cylinder touches it along a horizontal circle. The two tangent segments from $P$ to the spheres run along the line of the cylinder through $P$, and their sum is the distance $2r / \sin\beta$ between the two circles of contact. The minor axis is horizontal, with the length $2r$.
:::

::: hint exr:cnq-apollonius
For the ellipse, put $x = X + a$ in $X^2/a^2 + y^2/b^2 = 1$. Then $y^2 = (2b^2/a) x - (b^2/a^2) x^2$. The Greek words parabolē, elleipsis and hyperbolē mean application, falling short and excess.
:::

::: hint exr:cnq-sylvester
Suppose $\sum_i d_i y_i^2$ has $r$ positive coefficients and $\sum_i e_i z_i^2$ has $r' < r$. The $r'$ equations $z_i = 0$ for the positive $e_i$, together with the $y_j = 0$ for the $n - r$ coefficients $d_j \le 0$, have a nonzero solution, since there are $r' + n - r < n$ of them. Evaluate both forms on it.
:::
