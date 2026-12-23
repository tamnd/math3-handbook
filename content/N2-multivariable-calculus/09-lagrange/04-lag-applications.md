---
title: Applications
---

This section uses the method on four classical problems. In each one the hard part is often step 1, the proof that the extreme value exists, and not the equations.

## The largest box in an ellipsoid

Find the largest box with faces parallel to the coordinate planes inside the ellipsoid
$$ \frac{x^2}{a^2} + \frac{y^2}{b^2} + \frac{z^2}{c^2} = 1 , \qquad a, b, c > 0 . $$
By symmetry the box has its centre at the origin and its corner $(x, y, z)$ with $x, y, z > 0$ on the ellipsoid, and its volume is $V = 8xyz$. On the part $E_+$ of the ellipsoid with $x, y, z \ge 0$, which is compact, $V$ has a largest value. On the edge of $E_+$, where one coordinate is 0, the volume is 0, so the largest value is at a point with $x, y, z > 0$. Such a point is a local maximum of $V$ on the whole ellipsoid, and the theorem applies there, since $\nabla g = (2x/a^2, 2y/b^2, 2z/c^2) \ne \mathbf{0}$.

The equations are
$$ 8yz = \frac{2\lambda x}{a^2} , \qquad 8xz = \frac{2\lambda y}{b^2} , \qquad 8xy = \frac{2\lambda z}{c^2} . $$
Multiply them by $x$, $y$ and $z$: each left side becomes $8xyz$, so
$$ \frac{x^2}{a^2} = \frac{y^2}{b^2} = \frac{z^2}{c^2} . $$
These three equal numbers add up to 1, so each is $\tfrac13$. The corner is $(a, b, c)/\sqrt3$, and the largest volume is
$$ V = \frac{8abc}{3\sqrt3} . $$
The ellipsoid has the volume $\tfrac43 \pi abc$ (Chapter 11 proves this), so the largest box fills the part $2/(\sqrt3 \, \pi) \approx 0.368$ of it, whatever $a$, $b$ and $c$ are. @fig:lag-box shows the case $a = 2$, $b = \tfrac32$, $c = 1$, with $V = 8/\sqrt3 \approx 4.619$.

::: figure fig:lag-box {fig=n2-box-in-ellipsoid width=0.55}
The largest box inside the ellipsoid with semi-axes $2$, $\tfrac32$ and $1$. Its corner $(2, \tfrac32, 1)/\sqrt3$ lies on the ellipsoid, and its volume is $8/\sqrt3 \approx 4.619$.
:::

## The distance from a point to a curve

Find the points of the parabola $y = x^2$ closest to $\mathbf{p} = (0, 2)$, as drawn in @fig:lag-distance. We minimize the squared distance $f(x, y) = x^2 + (y - 2)^2$, which has the same minimum points as the distance and simpler derivatives, under the constraint $g(x, y) = y - x^2 = 0$.

The parabola is not bounded, so step 1 needs an argument. The origin lies on the parabola, at distance 2 from $\mathbf{p}$. The points of the parabola at distance at most 2 from $\mathbf{p}$ form a closed and bounded set $K$, which is not empty. So $f$ has a smallest value on $K$, and since $f > 4$ outside $K$, this is the smallest value on the whole parabola.

The gradient $\nabla g = (-2x, 1)$ is never zero. The equations are
$$ 2x = -2\lambda x , \qquad 2(y - 2) = \lambda , \qquad y = x^2 . $$
If $x = 0$, then $y = 0$ and $\lambda = -4$. If $x \ne 0$, then $\lambda = -1$, so $y = \tfrac32$ and $x = \pm \sqrt{3/2}$. The values are $f(0, 0) = 4$ and $f(\pm\sqrt{3/2}, \tfrac32) = \tfrac32 + \tfrac14 = \tfrac74$. So the closest points are $(\pm \sqrt{3/2}, \tfrac32)$, at the distance $\sqrt7/2 \approx 1.323$.

The origin also solves the equations, but it is no minimum. Along the parabola, $f(x, x^2) = x^4 - 3x^2 + 4$, which has a local maximum at $x = 0$. The equations of Lagrange find all the points where $f$ is stationary along the curve, and only a comparison of values sorts them.

::: figure fig:lag-distance {fig=n2-distance-to-curve width=0.5}
The parabola $y = x^2$ and the point $\mathbf{p} = (0, 2)$. The circle of radius $\sqrt7/2$ around $\mathbf{p}$ touches the parabola at the two closest points, and the segments from $\mathbf{p}$ to them are normal to the parabola. The origin also solves the equations, but near it the parabola runs inside the dashed circle of radius 2: it is a local maximum of the distance.
:::

The figure shows the geometry. At a closest point $\mathbf{q}$ the equation $\nabla f = \lambda \nabla g$ says that $\mathbf{q} - \mathbf{p}$ is normal to the curve. This is true for each smooth curve and each point $\mathbf{p}$ not on it. It is the reason why the shortest path from a point to a road meets the road at a right angle.

## The inequality of the means

The arithmetic mean of positive numbers $x_1, \dots, x_n$ is $(x_1 + \dots + x_n)/n$, and their geometric mean is $(x_1 x_2 \cdots x_n)^{1/n}$.

::: proposition prop:lag-am-gm (Inequality of the means)
For all positive numbers $x_1, \dots, x_n$,
$$ (x_1 x_2 \cdots x_n)^{1/n} \le \frac{x_1 + \dots + x_n}{n} , $$
with equality only when $x_1 = x_2 = \dots = x_n$.
:::

::: proof
Fix $s > 0$, and let $P(\mathbf{x}) = x_1 x_2 \cdots x_n$ on the set $T$ of points with all $x_i \ge 0$ and $x_1 + \dots + x_n = s$. The set $T$ is closed and bounded, so $P$ has a largest value on $T$. This value is positive, since $P(s/n, \dots, s/n) > 0$, so it is taken at a point $\mathbf{a}$ with all $a_i > 0$, where $P$ would otherwise be 0. Then $\mathbf{a}$ is a local maximum of $P$ on the set $x_1 + \dots + x_n = s$ in the open set $U = (0, \infty)^n$.

The constraint $g(\mathbf{x}) = x_1 + \dots + x_n$ has $\nabla g = (1, \dots, 1) \ne \mathbf{0}$. Since $\partial_i P(\mathbf{x}) = P(\mathbf{x})/x_i$ on $U$, the theorem of Lagrange gives $P(\mathbf{a})/a_i = \lambda$ for all $i$. So all $a_i$ are equal to $P(\mathbf{a})/\lambda$, hence to $s/n$, and $\mathbf{a}$ is the only point of $T$ where $P$ is largest. This gives $x_1 \cdots x_n \le (s/n)^n$ on $T$, with equality only at $\mathbf{a}$. Take $s = x_1 + \dots + x_n$ and $n$-th roots.
:::

::: lean prop:lag-am-gm
:::

The proof shows the pattern of many inequalities: to prove $F \le G$, fix $G$ and show by multipliers that the largest value of $F$ is at most $G$. @exr:lag-weighted-am-gm proves a weighted form in this way.

## Eigenvalues as extreme values

Let $A$ be a real symmetric $n \times n$ matrix and $Q(\mathbf{x}) = \mathbf{x} \cdot A\mathbf{x} = \sum_{j,k} a_{jk} x_j x_k$ its quadratic form (@def:quadratic-form). Linear algebra proved that $A$ has real eigenvalues and an orthonormal basis of eigenvectors (@thm:spectral-real), and that the Rayleigh quotient $Q(\mathbf{x})/\mathbf{x} \cdot \mathbf{x}$ lies between the smallest and the largest eigenvalue (@thm:rayleigh). Multipliers give the second fact, and a part of the first, from calculus.

::: proposition prop:rayleigh-quotient-extremum (Extreme values of the Rayleigh quotient)
Let $A$ be a real symmetric $n \times n$ matrix, and let $Q(\mathbf{x}) = \mathbf{x} \cdot A\mathbf{x}$. On the unit sphere $\lVert \mathbf{x} \rVert = 1$, the form $Q$ has a largest value $\lambda_{\max}$ and a smallest value $\lambda_{\min}$. Each point where one of them is taken is an eigenvector of $A$, with the eigenvalue $\lambda_{\max}$ or $\lambda_{\min}$. Every real eigenvalue of $A$ lies between $\lambda_{\min}$ and $\lambda_{\max}$.
:::

::: proof
The unit sphere is closed and bounded, and $Q$ is continuous, so the two extreme values exist. Take the constraint $g(\mathbf{x}) = \mathbf{x} \cdot \mathbf{x} = 1$, with $\nabla g = 2\mathbf{x}$, which is not zero on the sphere. The partial derivatives of $Q$ are
$$ \partial_i Q(\mathbf{x}) = \sum_k a_{ik} x_k + \sum_j a_{ji} x_j = 2 (A\mathbf{x})_i , $$
since $a_{ji} = a_{ij}$, so $\nabla Q = 2A\mathbf{x}$. At a point $\mathbf{u}$ where $Q$ is extreme on the sphere, the theorem of Lagrange gives $2A\mathbf{u} = 2\lambda \mathbf{u}$. So $\mathbf{u}$ is an eigenvector, and its eigenvalue is $\lambda = \lambda \, \mathbf{u} \cdot \mathbf{u} = \mathbf{u} \cdot A\mathbf{u} = Q(\mathbf{u})$, the extreme value. If $\mu$ is a real eigenvalue with a unit eigenvector $\mathbf{w}$, then $\mu = Q(\mathbf{w})$ lies between $\lambda_{\min}$ and $\lambda_{\max}$.
:::

::: lean prop:rayleigh-quotient-extremum
:::

So a real symmetric matrix has a real eigenvalue and a real eigenvector, and we needed no complex numbers to see it. The eigenvector of the largest eigenvalue is the direction in which the form is largest. @fig:lag-rayleigh shows this for
$$ A = \begin{pmatrix} 5 & 2 \\ 2 & 2 \end{pmatrix} , \qquad Q(\cos t, \sin t) = \tfrac72 + \tfrac32 \cos 2t + 2 \sin 2t . $$
The amplitude of the last expression is $\sqrt{9/4 + 4} = \tfrac52$, so $Q$ runs between $\tfrac72 - \tfrac52 = 1$ and $\tfrac72 + \tfrac52 = 6$ on the circle, and 1 and 6 are the eigenvalues of $A$. @exr:lag-second-eigenvalue finds the other eigenvalues by adding constraints.

::: figure fig:lag-rayleigh {fig=n2-rayleigh-sphere width=0.85}
(a) The unit circle and the level curves $Q = 6$ and $Q = 1$ of $Q(\mathbf{x}) = \mathbf{x} \cdot A\mathbf{x}$. They touch the circle at the eigenvectors $\pm \mathbf{v}_1 = \pm(2, 1)/\sqrt5$ and $\pm \mathbf{v}_2 = \pm(1, -2)/\sqrt5$. (b) The values of $Q$ along the circle, between the eigenvalues 1 and 6.
:::

::: check chk:lag-applications
1. Find the largest value of $xyz$ for $x, y, z \ge 0$ with $x + y + z = 6$.
2. Find the largest and the smallest value of $2x^2 + 2xy + 2y^2$ on the unit circle, and the points where they are taken.
:::
