---
title: The angle field and the winding number
---

This section studies one field on the plane without the origin. It is closed, but it is not conservative, so it shows that @thm:poincare-lemma needs a condition on the set. Its line integral along a closed curve counts how many times the curve goes around the origin. This count, the winding number, is an integer, and it is a first tool of topology.

## The angle field

::: definition def:angle-field (Angle field)
The **angle field** is the vector field on $\mathbb{R}^2 \setminus \{\mathbf{0}\}$
$$ \mathbf{A}(x, y) = \Big( \frac{-y}{x^2 + y^2}, \ \frac{x}{x^2 + y^2} \Big) . $$ {#eq:li-angle-field}
:::

::: lean def:angle-field
:::

Its arrows go around the origin counterclockwise, and their length is $1/\lVert (x, y) \rVert$, so they are long near the origin and short far away (@fig:li-angle-field). The field is of class $C^1$, and it is closed:
$$ \frac{\partial}{\partial x} \frac{x}{x^2 + y^2} = \frac{y^2 - x^2}{(x^2 + y^2)^2} = \frac{\partial}{\partial y} \frac{-y}{x^2 + y^2} . $$
On the circle of radius $\rho$ about the origin, $\boldsymbol{\gamma}(t) = (\rho\cos t, \rho\sin t)$ for $0 \le t \le 2\pi$, we get $\mathbf{A}(\boldsymbol{\gamma}(t)) = \frac{1}{\rho}(-\sin t, \cos t)$ and $\boldsymbol{\gamma}'(t) = \rho(-\sin t, \cos t)$. The dot product is 1, so
$$ \oint_{\boldsymbol{\gamma}} \mathbf{A} \cdot d\mathbf{r} = 2\pi , $$ {#eq:li-angle-circle}
for each radius $\rho$.

::: figure fig:li-angle-field {fig=n2-angle-field width=0.6}
The angle field $\mathbf{A}$ on the plane without the origin. The arrows are drawn shorter than their true length near the origin. The circle $C$ goes once around the origin counterclockwise, and $\oint_C \mathbf{A} \cdot d\mathbf{r} = 2\pi$. The small dashed loop $L$ does not go around the origin, and $\oint_L \mathbf{A} \cdot d\mathbf{r} = 0$.
:::

::: proposition prop:angle-form-not-exact (The angle field is closed but not conservative)
The angle field $\mathbf{A}$ is a closed field on $\mathbb{R}^2 \setminus \{\mathbf{0}\}$, but it is not conservative there.
:::

::: proof
We showed above that $\mathbf{A}$ is closed. If $\mathbf{A}$ were conservative, its line integral along each closed curve would be 0 by @thm:gradient-theorem. By @eq:li-angle-circle its line integral along the unit circle is $2\pi$.
:::

So @thm:poincare-lemma fails on $\mathbb{R}^2 \setminus \{\mathbf{0}\}$, and the hole at the origin is the reason. On a set without the hole the field has a potential, and the potential is the angle of polar coordinates. This explains the name of the field.

::: proposition prop:li-angle-potential (The angle is a potential)
Let $U = \mathbb{R}^2 \setminus \{(x, 0) : x \le 0\}$ be the plane without the negative $x$-axis and the origin. Each point of $U$ is $(r\cos\theta, r\sin\theta)$ with $r > 0$ and a unique $\theta \in (-\pi, \pi)$. The function $\theta \colon U \to (-\pi, \pi)$ is of class $C^1$, and $\nabla \theta = \mathbf{A}$ on $U$.
:::

::: proof
The set $U$ is open and star-shaped with respect to $(1, 0)$: a segment from $(1, 0)$ to a point of $U$ can meet the $x$-axis only at its start, or it lies on the positive $x$-axis. By @thm:poincare-lemma, $\mathbf{A}$ has a potential $f$ on $U$, and we may choose $f(1, 0) = 0$. By @thm:conservative-iff-path-independent we can compute $f(r\cos\theta, r\sin\theta)$ along any curve in $U$ from $(1, 0)$. Go along the $x$-axis from $(1, 0)$ to $(r, 0)$, where $\mathbf{A} = (0, 1/x)$ is orthogonal to the path, so the integral is 0. Then go along the arc $(r\cos s, r\sin s)$ from $s = 0$ to $s = \theta$, which stays in $U$ since $|\theta| < \pi$. On the arc the integrand is 1, as in @eq:li-angle-circle, so this integral is $\theta$. Thus $f = \theta$, and $\theta$ is of class $C^1$ with $\nabla \theta = \mathbf{A}$.
:::

The same argument works on the plane without any closed half line from the origin, with the angle measured in a suitable interval of length $2\pi$. So near each point of $\mathbb{R}^2 \setminus \{\mathbf{0}\}$ the angle field is the gradient of an angle function. There is no angle function on all of $\mathbb{R}^2 \setminus \{\mathbf{0}\}$: the angle grows by $2\pi$ along a circle about the origin, and it cannot come back to its first value. The line integral of $\mathbf{A}$ along a curve is the total change of the angle of the moving point, counted with sign. This is the content of the next theorem.

## The winding number

For a point $\mathbf{p} \in \mathbb{R}^2$ let $\mathbf{A}_{\mathbf{p}}(\mathbf{x}) = \mathbf{A}(\mathbf{x} - \mathbf{p})$ be the angle field moved to the centre $\mathbf{p}$.

::: definition def:winding-number (Winding number)
Let $\boldsymbol{\gamma}$ be a closed piecewise smooth curve in $\mathbb{R}^2$ and let $\mathbf{p}$ be a point that is not on its trace. The **winding number** of $\boldsymbol{\gamma}$ around $\mathbf{p}$ is
$$ w(\boldsymbol{\gamma}, \mathbf{p}) = \frac{1}{2\pi} \oint_{\boldsymbol{\gamma}} \mathbf{A}_{\mathbf{p}} \cdot d\mathbf{r} = \frac{1}{2\pi} \oint_{\boldsymbol{\gamma}} \frac{-(y - p_2) \, dx + (x - p_1) \, dy}{(x - p_1)^2 + (y - p_2)^2} . $$ {#eq:li-winding}
:::

By @eq:li-angle-circle the circle about $\mathbf{p}$, run once counterclockwise, has the winding number 1 around $\mathbf{p}$. Run $n$ times, it has the winding number $n$. Run clockwise, it has $-1$, by @thm:line-integral-reparametrization. @fig:li-winding-number shows a curve with three different winding numbers.

::: figure fig:li-winding-number {fig=n2-winding-number width=0.7}
The limaçon $\boldsymbol{\gamma}(t) = (r\cos t, r\sin t)$ with $r = \frac12 + \cos t$, $0 \le t \le 2\pi$. It goes twice around the point $\mathbf{p}_1$ in its small inner loop, once around the point $\mathbf{p}_2$ between the loops, and not around the point $\mathbf{p}_3$ outside. The numbers next to the points are the winding numbers $w(\boldsymbol{\gamma}, \mathbf{p}_i)$.
:::

::: theorem thm:winding-integer (The winding number is an integer)
Let $\boldsymbol{\gamma} \colon [a, b] \to \mathbb{R}^2$ be a closed piecewise smooth curve and let $\mathbf{p}$ be a point that is not on its trace. Then $w(\boldsymbol{\gamma}, \mathbf{p})$ is an integer.
:::

::: proof
After a translation we may take $\mathbf{p} = \mathbf{0}$. Let $r(t) = \lVert \boldsymbol{\gamma}(t) \rVert$, which is positive. Choose an angle $\theta_0$ of the start point, so that $\boldsymbol{\gamma}(a) = r(a)(\cos\theta_0, \sin\theta_0)$, and let
$$ \theta(t) = \theta_0 + \int_a^t \mathbf{A}(\boldsymbol{\gamma}(s)) \cdot \boldsymbol{\gamma}'(s) \, ds . $$
Then $\theta$ is continuous, and on each smooth piece $\theta' = \mathbf{A}(\boldsymbol{\gamma}) \cdot \boldsymbol{\gamma}'$. We show that $\theta(t)$ is an angle of $\boldsymbol{\gamma}(t)$ for each $t$.

Let $J(x, y) = (-y, x)$ be the rotation by a right angle, and let $R(\varphi)$ be the rotation by the angle $\varphi$. Then $\frac{d}{d\varphi} R(\varphi) = R(\varphi) J$, and $R(\varphi)$ commutes with $J$. Write $\boldsymbol{\gamma} = (x, y)$. The two vectors $\boldsymbol{\gamma}$ and $J\boldsymbol{\gamma}$ are orthogonal with the length $r$, so on each smooth piece
$$ \boldsymbol{\gamma}' = \frac{\boldsymbol{\gamma}' \cdot \boldsymbol{\gamma}}{r^2} \, \boldsymbol{\gamma} + \frac{\boldsymbol{\gamma}' \cdot J\boldsymbol{\gamma}}{r^2} \, J\boldsymbol{\gamma} = \frac{r'}{r} \, \boldsymbol{\gamma} + \theta' \, J\boldsymbol{\gamma} . $$
Here $\boldsymbol{\gamma}' \cdot \boldsymbol{\gamma} = r r'$, since $r^2 = \boldsymbol{\gamma} \cdot \boldsymbol{\gamma}$, and $\boldsymbol{\gamma}' \cdot J\boldsymbol{\gamma} / r^2 = (-y x' + x y') / r^2 = \mathbf{A}(\boldsymbol{\gamma}) \cdot \boldsymbol{\gamma}' = \theta'$.

Now let $\mathbf{q}(t) = R(-\theta(t)) \, \boldsymbol{\gamma}(t) / r(t)$, the point $\boldsymbol{\gamma}(t)$ turned back by the angle $\theta(t)$ and scaled to length 1. On each smooth piece, by the product rule and the chain rule,
$$ \mathbf{q}' = R(-\theta) \Big( -\theta' \, \frac{J\boldsymbol{\gamma}}{r} + \frac{\boldsymbol{\gamma}'}{r} - \frac{r'}{r^2} \, \boldsymbol{\gamma} \Big) = R(-\theta) \Big( -\theta' \, \frac{J\boldsymbol{\gamma}}{r} + \frac{r'}{r^2} \, \boldsymbol{\gamma} + \theta' \, \frac{J\boldsymbol{\gamma}}{r} - \frac{r'}{r^2} \, \boldsymbol{\gamma} \Big) = \mathbf{0} . $$
So $\mathbf{q}$ is constant on each piece, and since it is continuous, it is constant on $[a, b]$. Its value at $a$ is $R(-\theta_0)(\cos\theta_0, \sin\theta_0) = (1, 0)$. So $\boldsymbol{\gamma}(t) = r(t)(\cos\theta(t), \sin\theta(t))$ for all $t$.

The curve is closed, so $\boldsymbol{\gamma}(b) = \boldsymbol{\gamma}(a)$ and $(\cos\theta(b), \sin\theta(b)) = (\cos\theta_0, \sin\theta_0)$. Two angles with the same cosine and the same sine differ by an integer multiple of $2\pi$, so $\theta(b) - \theta_0 = 2\pi k$ with $k \in \mathbb{Z}$. But $\theta(b) - \theta_0 = \oint_{\boldsymbol{\gamma}} \mathbf{A} \cdot d\mathbf{r}$, so $w(\boldsymbol{\gamma}, \mathbf{0}) = k$.
:::

The function $\theta$ in the proof is a continuous angle along the curve. The winding number is its total change divided by $2\pi$. For the limaçon of @fig:li-winding-number, seen from $\mathbf{p}_1$, the moving point turns twice around $\mathbf{p}_1$ before it comes back.

::: proposition prop:li-winding-rules (Rules for the winding number)
Let $\boldsymbol{\gamma}$ be a closed piecewise smooth curve in $\mathbb{R}^2$ and let $\mathbf{p}$ be a point that is not on its trace.

1. $w(-\boldsymbol{\gamma}, \mathbf{p}) = -w(\boldsymbol{\gamma}, \mathbf{p})$.
2. If the trace of $\boldsymbol{\gamma}$ lies in an open half plane that does not contain $\mathbf{p}$, then $w(\boldsymbol{\gamma}, \mathbf{p}) = 0$.
3. If the trace of $\boldsymbol{\gamma}$ lies in a disc $B(\mathbf{c}, \rho)$ and $\lVert \mathbf{p} - \mathbf{c} \rVert \ge \rho$, then $w(\boldsymbol{\gamma}, \mathbf{p}) = 0$.
:::

::: proof
Part 1 is @thm:line-integral-reparametrization. For part 2, the field $\mathbf{A}_{\mathbf{p}}$ is closed on the half plane $H$, since $\mathbf{p} \notin H$, and $H$ is convex. By @thm:poincare-lemma it is conservative on $H$, and by @thm:gradient-theorem its line integral along the closed curve $\boldsymbol{\gamma}$ is 0. For part 3, let $\mathbf{u} = (\mathbf{p} - \mathbf{c}) / \lVert \mathbf{p} - \mathbf{c} \rVert$. The half plane $\{\mathbf{x} : (\mathbf{x} - \mathbf{c}) \cdot \mathbf{u} < \rho\}$ contains the disc, by the Cauchy-Schwarz inequality, and does not contain $\mathbf{p}$, since $(\mathbf{p} - \mathbf{c}) \cdot \mathbf{u} = \lVert \mathbf{p} - \mathbf{c} \rVert \ge \rho$. Now use part 2.
:::

In @exr:li-winding-constant you show that $w(\boldsymbol{\gamma}, \mathbf{p})$ does not change when $\mathbf{p}$ moves without crossing the trace. With part 3 this proves that the winding number is 0 for all points far from the curve. In @exr:li-fta the winding number gives a proof of the fundamental theorem of algebra. Chapter 13 computes winding numbers with Green's theorem.

A computer finds winding numbers from a list of points on the curve, with the rule @eq:li-polyline of @sec:li-integrals applied to $\mathbf{A}_{\mathbf{p}}$. The estimate is not exactly an integer, but the error is small, and rounding gives the winding number. For the limaçon with 2000 points the estimates are $2.000007$, $1.000002$ and $0.000000$ for $\mathbf{p}_1$, $\mathbf{p}_2$ and $\mathbf{p}_3$ (@exr:li-compute).

::: remark rem:li-wire (A field in space with a hole)
The field $\mathbf{B}(x, y, z) = \frac{1}{x^2 + y^2}(-y, x, 0)$ on $\mathbb{R}^3$ without the $z$-axis is closed, by the computation for $\mathbf{A}$ and because its components do not depend on $z$. Its line integral around a circle about the $z$-axis is $2\pi$, so it is not conservative. Up to a constant factor, it is the magnetic field around a long straight wire that carries an electric current. Ampère's law says that the line integral of the magnetic field around a closed curve is proportional to the current through the curve.
:::

::: pitfall pit:li-winding-on-curve
The winding number $w(\boldsymbol{\gamma}, \mathbf{p})$ is defined only for points $\mathbf{p}$ that are not on the trace. For a point on the trace the integrand of @eq:li-winding has a zero in the denominator, and the integral need not exist. A computer with a list of points will still return a number, which means nothing.
:::

::: check chk:li-winding
1. What is the winding number of $(\cos 3t, -\sin 3t)$, $0 \le t \le 2\pi$, around the origin?
2. Let $\boldsymbol{\gamma}$ be the boundary of the square $[1, 2] \times [1, 2]$. What is $w(\boldsymbol{\gamma}, \mathbf{0})$, and which part of @prop:li-winding-rules gives it?
3. Is $\mathbf{A}$ conservative on the right half plane $\{x > 0\}$? If yes, give a potential.
:::
