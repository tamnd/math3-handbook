---
title: Integral curves
---

A flow line of a field in $\mathbb{R}^n$ is a curve whose velocity is the field at each of its points (@def:flow-line). The same definition works on a manifold, with the velocity of @def:tgt-velocity.

::: definition def:vff-integral-curve (Integral curve)
Let $X$ be a smooth vector field on $M$. An **integral curve** of $X$ is a smooth curve $\gamma \colon J \to M$ on an open interval $J \subseteq \mathbb{R}$ with
$$ \gamma'(t) = X_{\gamma(t)} \qquad \text{for all } t \in J . $$ {#eq:vff-integral-curve}
If $0 \in J$, the point $\gamma(0)$ is its starting point.
:::

::: lean def:vff-integral-curve
:::

In a chart $(U, (x^i))$ write $\hat{\gamma}^i = x^i \circ \gamma$ for the coordinates of the curve and $\hat{X}^i = X^i \circ \varphi^{-1}$ for the components of the field as functions on $\varphi(U)$. By @def:tgt-velocity, $\gamma'(t) = \sum_i (\hat{\gamma}^i)'(t) \, \partial/\partial x^i$. So while the curve stays in $U$, @eq:vff-integral-curve is the system of differential equations
$$ (\hat{\gamma}^i)'(t) = \hat{X}^i\big( \hat{\gamma}^1(t), \dots, \hat{\gamma}^n(t) \big) , \qquad i = 1, \dots, n . $$ {#eq:vff-ode}
An integral curve with the starting point $p$ is a solution of the initial value problem of @eq:vff-ode with $\hat{\gamma}(0) = \varphi(p)$, in the sense of N1 (@def:solution-ivp).

::: example ex:vff-latitude (Circles of latitude)
The integral curves of the rotation field $Z = (-y, x, 0)$ of @ex:vff-sphere-rotation are the circles of latitude. For a point $p = (r\cos\alpha, r\sin\alpha, z_0)$ of $S^2$ with $r \ge 0$, the curve
$$ \gamma(t) = \big( r\cos(\alpha + t), \ r\sin(\alpha + t), \ z_0 \big) $$
lies on $S^2$ and has the velocity $(-r\sin(\alpha + t), r\cos(\alpha + t), 0) = Z_{\gamma(t)}$. Its velocity as a curve in $S^2$ is its velocity in $\mathbb{R}^3$, by @prop:sie-tangent-subspace. At the poles $r = 0$, and the integral curve is constant, as at every zero of a field. Panel (a) of @fig:vff-sphere-rotation draws the field along five circles of latitude.
:::

::: figure fig:vff-sphere-rotation {fig=g4-vff-sphere-rotation width=1.0}
(a) The rotation field $(-y, x, 0)$ on $S^2$ along five circles of latitude, its integral curves. The poles are zeros of the field. (b) The flow of this field at the time $\pi/3$ moves a small square of the sphere along the circles of latitude. It is the rotation by $\pi/3$ about the $z$-axis.
:::

## Existence and uniqueness

The theorems of N3 give the solutions of @eq:vff-ode. They need a Lipschitz condition on all of $\mathbb{R}^n$, so we first cut the field off.

::: lemma lem:vff-cutoff (Cutting off a field) {lean="none: this library has not stated it yet"}
Let $F \colon W \to \mathbb{R}^n$ be smooth on an open set $W \subseteq \mathbb{R}^n$, and let $\bar{B}$ be a closed ball in $W$. There is a smooth map $\tilde{F} \colon \mathbb{R}^n \to \mathbb{R}^n$ that equals $F$ on $\bar{B}$, vanishes outside a compact subset of $W$, and is [[lipschitz-map|Lipschitz]] on $\mathbb{R}^n$.
:::

::: proof
Take a larger closed ball $\bar{B}'$ in $W$ with the same centre, and a smooth $\beta$ that is $1$ on $\bar{B}$ and $0$ outside $\bar{B}'$, as in the proof of @lem:tgt-bump. Put $\tilde{F} = \beta F$ on $W$ and $\tilde{F} = 0$ outside $W$. Its derivative is continuous and vanishes outside $\bar{B}'$, so it is bounded by some $L$. By the mean value inequality of N2, $|\tilde{F}(\mathbf{x}) - \tilde{F}(\mathbf{y})| \le L |\mathbf{x} - \mathbf{y}|$.
:::

::: theorem thm:vff-integral-curves (Integral curves)
Let $X$ be a smooth vector field on $M$ and $p \in M$.

1. There is an $\varepsilon > 0$ and an integral curve $\gamma \colon (-\varepsilon, \varepsilon) \to M$ of $X$ with $\gamma(0) = p$.
2. Two integral curves of $X$ that agree at one time agree on the intersection of their domains.
3. There is exactly one integral curve $\gamma_p \colon J_p \to M$ with $\gamma_p(0) = p$ whose domain $J_p$ contains the domain of every integral curve that starts at $p$. Each such curve is a restriction of $\gamma_p$.
:::

::: proof
1. Take a chart $(U, \varphi)$ at $p$ and a closed ball $\bar{B}$ about $\varphi(p)$ in $\varphi(U)$. Cut the field $\hat{X} = (\hat{X}^1, \dots, \hat{X}^n)$ off by @lem:vff-cutoff, with a Lipschitz map $\tilde{X}$ that equals $\hat{X}$ on $\bar{B}$. By @thm:cmap-picard-lindelof on $[0, 1]$, and on $[-1, 0]$ after the substitution $t \mapsto -t$, the problem $\mathbf{y}' = \tilde{X}(\mathbf{y})$, $\mathbf{y}(0) = \varphi(p)$, has a solution on $[-1, 1]$. It is continuous, so it stays in the open ball $B$ for $|t| < \varepsilon$, for some $\varepsilon > 0$. There it solves @eq:vff-ode. The solution is $C^1$, so $\hat{X}(\mathbf{y}(t))$ is $C^1$, so $\mathbf{y}$ is $C^2$, and so on: $\mathbf{y}$ is smooth. The curve $\gamma = \varphi^{-1} \circ \mathbf{y}$ is the integral curve we want.
2. Let $\gamma_1$ and $\gamma_2$ be integral curves on $J_1$ and $J_2$ that agree at the time $t_0$. Let $S$ be the set of the $t \in J_1 \cap J_2$ with $\gamma_1(t) = \gamma_2(t)$. It contains $t_0$. It is closed in $J_1 \cap J_2$, since $M$ is Hausdorff. It is open: if $\gamma_1(t_1) = \gamma_2(t_1) = q$, take a chart at $q$ and a cut off field $\tilde{X}$ as in item 1. Near $t_1$ both curves stay in the ball where $\tilde{X} = \hat{X}$, so both solve $\mathbf{y}' = \tilde{X}(\mathbf{y})$ with the same value at $t_1$. The uniqueness in @thm:cmap-picard-lindelof gives $\gamma_1 = \gamma_2$ near $t_1$. The interval $J_1 \cap J_2$ is connected, so $S = J_1 \cap J_2$.
3. Let $J_p$ be the union of the domains of all integral curves that start at $p$. It is an open interval, as a union of open intervals that contain $0$. For $t \in J_p$, put $\gamma_p(t) = \gamma(t)$ for any such curve $\gamma$ whose domain contains $t$. By item 2 the value does not depend on the choice of $\gamma$. Near each $t$, $\gamma_p$ agrees with one integral curve, so it is an integral curve.
:::

::: lean thm:vff-integral-curves
:::

The curve $\gamma_p$ is the **maximal integral curve** of $X$ that starts at $p$. Maximal means that it cannot be extended to an integral curve on a larger interval. In N2 a flow line is only required to be of class $C^1$, but by the argument of item 1 the flow lines of a smooth field are smooth.

## Linear flows on the torus

On the torus the integral curves of a constant field are lines in the angle charts. Their behaviour depends on the slope, as in @fig:vff-kronecker.

::: proposition prop:vff-kronecker (Kronecker flows) {lean="none: this library has not stated it yet"}
Let $\alpha \in \mathbb{R}$, and let $X = \partial/\partial u + \alpha \, \partial/\partial v$ on the torus $T^2$ of @eq:smf-torus. The maximal integral curve through $\mathbf{x}(u_0, v_0)$ is
$$ \gamma(t) = \mathbf{x}(u_0 + t, \ v_0 + \alpha t) , \qquad t \in \mathbb{R} . $$ {#eq:vff-kronecker}

1. If $\alpha = a/b$ with integers $a$ and $b > 0$, then $\gamma(t + 2\pi b) = \gamma(t)$ for all $t$, and the image of $\gamma$ is a closed curve.
2. If $\alpha$ is irrational, then $\gamma$ is one to one, and its image is dense in $T^2$.
:::

::: proof
In an angle chart that contains $(u_0 + t, v_0 + \alpha t)$, the curve has the coordinates $u_0 + t$ and $v_0 + \alpha t$, whose derivatives are $1$ and $\alpha$, the components of $X$. So $\gamma$ is an integral curve, defined on all of $\mathbb{R}$, and it is maximal.

1. At the time $t + 2\pi b$ the angles have grown by $2\pi b$ and $2\pi a$, and $\mathbf{x}$ has the period $2\pi$ in each angle.
2. The torus of revolution is diffeomorphic to $S^1 \times S^1 \subseteq \mathbb{C}^2$ by $\mathbf{x}(u, v) \mapsto (e^{iu}, e^{iv})$. Under this map, $\gamma(2\pi s)$ becomes $(e^{iu_0} e^{2\pi i s}, e^{iv_0} e^{2\pi i \alpha s})$. This is the dense line of @prop:sie-dense-line, multiplied by the constant point $(e^{iu_0}, e^{iv_0})$. Multiplication by a constant point is a homeomorphism of $S^1 \times S^1$, so it keeps both properties.
:::

A flow of this kind is a **Kronecker flow**, or a **linear flow on the torus**. For $\alpha = 2/3$ the curve closes after $u$ has turned three times and $v$ twice. For $\alpha = \sqrt{2}$ it never closes, and as $t$ grows it comes near each point of the torus.

::: figure fig:vff-kronecker {fig=g4-vff-kronecker width=1.0}
Integral curves of $\partial/\partial u + \alpha \, \partial/\partial v$ on the torus with the radii $2$ and $0.75$. (a) $\alpha = 2/3$, for $0 \le t \le 6\pi$: the curve closes. (b) $\alpha = \sqrt{2}$, for $0 \le t \le 60$: the curve does not close, and its turns spread over the surface.
:::

## Curves that escape

An integral curve need not live for all time. On $M = \mathbb{R}$, take the field $X = x^2 \, \partial/\partial x$. Its integral curves solve $x' = x^2$. For $x_0 \ne 0$ the solution with $x(0) = x_0$ is
$$ x(t) = \frac{x_0}{1 - x_0 t} , $$ {#eq:vff-escape}
since its derivative is $x_0^2/(1 - x_0 t)^2 = x(t)^2$. For $x_0 > 0$ it lives on $(-\infty, 1/x_0)$, and $x(t) \to \infty$ as $t \to 1/x_0$. It cannot be continued past $1/x_0$, since it is unbounded near that time. For $x_0 < 0$ it lives on $(1/x_0, \infty)$, and for $x_0 = 0$ it is the constant curve on $\mathbb{R}$. @fig:vff-escape draws these curves.

::: figure fig:vff-escape {fig=g4-vff-escape width=0.7}
The maximal integral curves $x(t) = x_0/(1 - x_0 t)$ of $x^2 \, \partial/\partial x$ on $\mathbb{R}$, for $x_0 = -2, -1, -\frac12, 0, \frac12, 1, 2$. The curves with $x_0 > 0$ reach infinity at the dashed times $t = 1/x_0$. The curves with $x_0 < 0$ come from $-\infty$ at $t = 1/x_0 < 0$ and tend to $0$.
:::

The field $x^2 \, \partial/\partial x$ is smooth on all of $\mathbb{R}$, but it grows so fast that its curves leave every bounded set in finite time. The manifold $\mathbb{R}$ is not compact, and @sec:vff-complete shows that this is the reason.

::: check chk:vff-integral-curves
1. Find the integral curves of $\partial/\partial x + y \, \partial/\partial y$ on $\mathbb{R}^2$.
2. Is the image of the curve @eq:vff-kronecker with $\alpha = -3/4$ closed? After which time does it return to its start?
3. On $\mathbb{R}$, find the maximal integral curve of $x^2 \, \partial/\partial x$ through $x_0 = -1$, and its domain.
:::
