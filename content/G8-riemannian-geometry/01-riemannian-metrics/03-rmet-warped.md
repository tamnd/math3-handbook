---
title: Products and warped products
---

Let $(B, g_B)$ and $(F, g_F)$ be Riemannian manifolds. The tangent space of $B \times F$ at $(b, x)$ is $T_bB \oplus T_xF$. The product metric is
$$ g_B \oplus g_F , \qquad |(v, w)|^2 = |v|^2 + |w|^2 . $$
The torus $T$ of @sec:rmet-opening is the product $S^1 \times S^1$, and $\mathbb{R}^{m + n}$ is the product of $\mathbb{R}^m$ and $\mathbb{R}^n$. The cylinder is $S^1 \times \mathbb{R}$. In a product nothing in one factor depends on the other. We now let the size of $F$ depend on the point of $B$.

::: definition def:rmet-warped-product (Warped product)
Let $f \colon B \to (0, \infty)$ be smooth. The **warped product** $B \times_f F$ is the manifold $B \times F$ with the metric
$$ g = g_B + f^2 g_F , \qquad |(v, w)|_{(b, x)}^2 = |v|^2 + f(b)^2 |w|^2 . $$ {#eq:rmet-warped}
The function $f$ is the warping function.
:::

The subset $\{ b \} \times F$ is a copy of $F$ with all lengths multiplied by $f(b)$, and it is orthogonal to $B \times \{ x \}$, which is a copy of $B$. For $f = 1$ we have the product.

Each surface of revolution is a warped product. If $r$ is the length along the profile curve and $f(r)$ is the distance from the axis, its metric is $dr^2 + f(r)^2 d\theta^2$, with $B$ an interval and $F = S^1$. Its Gauss curvature is $K = -\frac{f''}{f}$. @fig:rmet-warped shows three cases.

::: figure fig:rmet-warped {fig=g8-rmet-warped width=1.0}
Three metrics $dr^2 + f(r)^2 d\theta^2$. Top: the warping functions $\sin r$, $\sqrt{1 + r^2}$ and $e^{-r}$. Bottom: surfaces of revolution with these metrics. The sphere has $K = 1$, the catenoid has $K = -\frac{1}{(1 + r^2)^2}$, and the pseudosphere has $K = -1$.
:::

A second way to make new metrics from $g$ is to multiply it by a positive function. The metrics $e^{2u} g$ with $u \in C^\infty(M)$ form the conformal class of $g$. They measure the same angles as $g$, since a common factor cancels in $\frac{\langle v, w \rangle}{|v| |w|}$. In the stereographic chart the round metric is conformal to the flat one, by the factor $\frac{4}{(1 + u^2 + v^2)^2}$ (@prop:tlie-round-metric).

::: example ex:rmet-half-space-warped (The half-space as a warped product)
Let $g = dt^2 + e^{2t}(dx_1^2 + \dots + dx_{n-1}^2)$ on $\mathbb{R} \times \mathbb{R}^{n-1}$, the warped product with $f(t) = e^t$. Put $y = e^{-t}$. Then $dy = -y \, dt$, so $dt^2 = \frac{dy^2}{y^2}$ and $e^{2t} = \frac{1}{y^2}$. Hence
$$ g = \frac{dx_1^2 + \dots + dx_{n-1}^2 + dy^2}{y^2} \quad \text{on the half-space } y > 0 . $$
One metric is a warped product in the coordinates $(t, x)$ and conformal to the flat metric in the coordinates $(x, y)$. For $n = 2$ it is the hyperbolic plane of @def:ccs-hyperbolic-plane.
:::

## Rotational metrics

Polar coordinates write $x \in \mathbb{R}^n \setminus \{ 0 \}$ as $x = r\omega$ with $r = |x|$ and $\omega \in S^{n-1}$. Let $ds^2$ be the round metric of $S^{n-1}$. The differential of $x = r\omega$ along a vector is $dr \, \omega + r \, d\omega$ with $\omega \perp d\omega$, so the flat metric is $dr^2 + r^2 ds^2$. We replace the factor $r^2$.

::: definition def:rmet-rotational (Rotational metric)
Let $n \ge 2$, $0 < b \le \infty$, and let $f \colon (0, b) \to (0, \infty)$ be smooth. The **rotational metric** with the profile $f$ is the metric
$$ g = dr^2 + f(r)^2 \, ds^2 $$ {#eq:rmet-rotational}
on the punctured ball $\{ x \in \mathbb{R}^n : 0 < |x| < b \}$, in polar coordinates.
:::

The coordinates break down at $r = 0$, but the metric need not. The flat metric is smooth at $0$. So the question is for which $f$ the metric @eq:rmet-rotational extends to a smooth metric on the whole ball. The answer needs one fact on even functions.

::: lemma lem:rmet-even (Even functions of the distance)
Let $\varphi \colon (-b, b) \to \mathbb{R}$ be smooth and even. Then $x \mapsto \varphi(|x|)$ is smooth on the ball $|x| < b$ of $\mathbb{R}^n$, and $\varphi(r) = \varphi(0) + r^2 \chi(r)$ with a smooth even function $\chi$.
:::

::: proof
Since $\varphi'$ is odd, $\varphi'(0) = 0$, and
$$ \varphi_1(r) = \int_0^1 \varphi''(rs) \, ds $$
is smooth and even with $\varphi'(r) = r\varphi_1(r)$. Let $\Phi(x) = \varphi(|x|)$. We show by induction on $k$ that $\Phi$ is of class $C^k$ for each even $\varphi$. It is continuous. For $x \ne 0$,
$$ \frac{\partial \Phi}{\partial x_i} = \varphi'(|x|) \frac{x_i}{|x|} = x_i \, \varphi_1(|x|) . $$ {#eq:rmet-even-derivative}
At $x = 0$ the partial derivatives are $0$, since $\varphi'(0) = 0$, so @eq:rmet-even-derivative holds there too. If the statement holds for $k$, then $\varphi_1(|x|)$ is of class $C^k$, so all partial derivatives of $\Phi$ are, and $\Phi$ is of class $C^{k+1}$. Finally, Taylor's formula gives $\chi(r) = \int_0^1 (1 - s) \varphi''(rs) \, ds$, which is smooth and even.
:::

::: proposition prop:rmet-rotational (Smoothness at the centre)
The rotational metric @eq:rmet-rotational extends to a smooth metric on the ball $\{ |x| < b \}$ exactly if $f$ extends to a smooth odd function on $(-b, b)$ with $f'(0) = 1$.
:::

::: proof
First we write $g$ without polar coordinates. Let $x = r\omega \ne 0$ and $v \in \mathbb{R}^n$. The radial part of $v$ is $\frac{x \cdot v}{r}$, and the part of $v$ along the sphere has the square $|v|^2 - \frac{(x \cdot v)^2}{r^2}$. In the flat metric this part is $r^2 ds^2$. So
$$ g_x(v, v) = \frac{(x \cdot v)^2}{r^2} + \frac{f(r)^2}{r^2} \Big( |v|^2 - \frac{(x \cdot v)^2}{r^2} \Big) = \varphi(r) \, |v|^2 + \frac{1 - \varphi(r)}{r^2} (x \cdot v)^2 , \qquad \varphi(r) = \frac{f(r)^2}{r^2} . $$ {#eq:rmet-cartesian}

Let $f$ be odd with $f'(0) = 1$. Then $\frac{f(r)}{r} = \int_0^1 f'(rs) \, ds$ is smooth, even and equal to $1$ at $0$. So $\varphi$ extends to a smooth even function with $\varphi(0) = 1$. By @lem:rmet-even, $\varphi(r) = 1 + r^2\chi(r)$, and the functions $\varphi(|x|)$ and $\chi(|x|)$ are smooth on the ball. By @eq:rmet-cartesian, $g_x(v, v) = \varphi(|x|)|v|^2 - \chi(|x|)(x \cdot v)^2$, so the components of $g$ are smooth. At $x = 0$ this is $|v|^2$, which is positive definite.

Conversely, let $g$ extend to a smooth metric, and let $e_1, e_2$ be the first two vectors of the standard basis. Put $\psi(t) = g_{te_1}(e_2, e_2)$ for $|t| < b$. This is smooth and positive. For $t \ne 0$, @eq:rmet-cartesian gives $\psi(t) = \varphi(|t|)$, so $\psi$ is even. On the other axis, $g_{te_2}(e_2, e_2) = 1$ for $t \ne 0$, since $e_2$ is radial there. Both functions are continuous at $t = 0$, with the same value $g_0(e_2, e_2)$. So $\psi(0) = 1$. The function $\tilde{f}(t) = t \sqrt{\psi(t)}$ is smooth and odd, $\tilde{f}'(0) = \sqrt{\psi(0)} = 1$, and $\tilde{f}(t) = t \cdot \frac{f(t)}{t} = f(t)$ for $t > 0$.
:::

The proof of the converse compares two directions at the centre. The metric at $0$ must give one number for $e_2$, on whichever axis we come in.

::: example ex:rmet-cone (Cones)
Let $f(r) = ar$ with $a > 0$ and $n = 2$. The metric $dr^2 + a^2 r^2 d\theta^2$ is flat, since with $\alpha = a\theta$ it is $dr^2 + r^2 d\alpha^2$. But the circle at the distance $r$ from the centre has the length $2\pi a r$. This is a cone with the total angle $2\pi a$. For $a < 1$ it is the cone in $\mathbb{R}^3$ whose lines make the angle $\arcsin a$ with the axis. By @prop:rmet-rotational it is smooth at $0$ only for $a = 1$, when it is the plane. @fig:rmet-cone also shows a profile that has the slope $1$ at $r = 0$ and is close to $\frac{r}{2}$ plus a constant away from $0$: it rounds off the tip.
:::

::: figure fig:rmet-cone {fig=g8-rmet-cone width=1.0}
Surfaces with the metric $dr^2 + f(r)^2 d\theta^2$ for $0 \le r \le 2$. Left: $f(r) = \frac{r}{2}$, a cone with the angle $30$ degrees between the axis and its lines. Middle: $f(r) = r$, the flat disc. Right: a cap with $f'(0) = 1$, which is smooth, and which ends with the slope $f' = \frac12$ of the cone.
:::

## The three model metrics

For $k \in \mathbb{R}$ let $\mathrm{sn}_k$ be the solution of $f'' + kf = 0$ with $f(0) = 0$ and $f'(0) = 1$. So
$$ \mathrm{sn}_k(r) = \frac{\sin \sqrt{k} \, r}{\sqrt{k}} \ (k > 0) , \qquad \mathrm{sn}_0(r) = r , \qquad \mathrm{sn}_k(r) = \frac{\sinh \sqrt{-k} \, r}{\sqrt{-k}} \ (k < 0) . $$ {#eq:rmet-sn}
Each is odd with the derivative $1$ at $0$. So $dr^2 + \mathrm{sn}_k(r)^2 ds^2$ is a smooth metric on a ball about $0$ in $\mathbb{R}^n$, with $b = \frac{\pi}{\sqrt{k}}$ for $k > 0$ and $b = \infty$ otherwise. For $n = 2$ its curvature is $-\frac{\mathrm{sn}_k''}{\mathrm{sn}_k} = k$.

For $k = 0$ it is the metric of $\mathbb{R}^n$. For $k = 1$ it is the metric of $S^n$ without one point: the map $(r, \omega) \mapsto (\sin r \, \omega, \cos r)$ into $\mathbb{R}^n \times \mathbb{R}$ has the derivative $(\cos r \, \omega, -\sin r)$ in $r$, of length $1$, and stretches vectors tangent to $S^{n-1}$ by $\sin r$. For $k = -1$ the same computation with $\sinh$ and $\cosh$ gives hyperbolic space in @sec:rmet-hyperbolic.

In a rotational metric $|v| \ge |dr(v)|$ for each vector $v$, with equality for radial $v$. So a curve from the centre to a point with $|x| = r$ has at least the length $r$, and the radial segment has this length. Hence
$$ d(0, x) = |x| . $$ {#eq:rmet-radial-distance}
Each point of $S^n$ can be the centre, by a rotation. So the distance on $S^n$ is $\arccos(x \cdot y)$, as G4 found for $n = 2$.

The sphere needs two centres, $r = 0$ and $r = \pi$. In general, a metric $dr^2 + f(r)^2 ds^2$ on $0 < r < L$ closes to a smooth metric on a sphere exactly if $f(r)$ and $f(L - r)$ both satisfy the condition of @prop:rmet-rotational. For $f = \sin$ this holds with $L = \pi$, since $\sin(\pi - r) = \sin r$.

::: check chk:rmet-warped
1. Is the metric $dr^2 + \tanh^2 r \, ds^2$ smooth at $r = 0$?
2. Is the metric $dr^2 + (r + r^2)^2 \, ds^2$ smooth at $r = 0$?
3. In the unit sphere, what is the length of the circle of the points at the distance $\frac{\pi}{6}$ from a point?
:::
