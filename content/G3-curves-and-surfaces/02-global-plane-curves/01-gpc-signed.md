---
title: Signed curvature and the angle function
---

In the plane a curve can bend to the left or to the right, and the curvature of Chapter 1 does not see the difference. This section gives the curvature a sign. It then writes the unit tangent as $(\cos\theta, \sin\theta)$ with a continuous angle $\theta$, and shows that the signed curvature is the rate at which this angle changes. With the angle, a plane curve can be written down from its curvature by two integrals.

Throughout the chapter, $J(x, y) = (-y, x)$ is the rotation of the plane by $\pi/2$, as in N2. For an angle $\alpha$ we write $\mathbf{e}(\alpha) = (\cos\alpha, \sin\alpha)$, so that $J\mathbf{e}(\alpha) = \mathbf{e}(\alpha + \pi/2)$. As in Chapter 1, $\boldsymbol{\beta}$ is a curve by arc length with $\mathbf{T} = \boldsymbol{\beta}'$, and $\boldsymbol{\gamma}$ is a regular curve with any parameter.

## Signed curvature

Let $\boldsymbol{\beta}$ be a unit speed plane curve of class $C^2$. Since $\mathbf{T} \cdot \mathbf{T} = 1$, the derivative $\mathbf{T}'$ is orthogonal to $\mathbf{T}$, so it is a multiple of $J\mathbf{T}$.

::: definition def:gpc-signed-curvature (Signed curvature)
The **signed curvature** of a unit speed plane curve $\boldsymbol{\beta}$ of class $C^2$ is the function $\kappa_s$ with
$$ \mathbf{T}'(s) = \kappa_s(s)\, J\mathbf{T}(s) , \qquad \text{that is,} \qquad \kappa_s = \mathbf{T}' \cdot J\mathbf{T} = \det(\mathbf{T}, \mathbf{T}') . $$ {#eq:gpc-signed}
:::

::: lean def:gpc-signed-curvature
:::

The curvature is $\kappa = \lVert \mathbf{T}' \rVert = \lvert \kappa_s \rvert$. The sign says to which side the curve turns: $\kappa_s > 0$ where it turns to the left, counterclockwise, and $\kappa_s < 0$ where it turns to the right. N2 wrote $k$ for this function (@eq:cur-signed-curvature). Where $\kappa_s \ne 0$, the principal normal is $\mathbf{N} = \pm J\mathbf{T}$ with the sign of $\kappa_s$. The normal $J\mathbf{T}$ is continuous everywhere, also where the curve has an inflection point and $\mathbf{N}$ jumps.

::: proposition prop:gpc-signed-formula (Signed curvature in any parameter)
Let $\boldsymbol{\gamma}(t) = (x(t), y(t))$ be a regular plane curve of class $C^2$. In the arc length of $\boldsymbol{\gamma}$, its signed curvature is
$$ \kappa_s = \frac{\det(\boldsymbol{\gamma}', \boldsymbol{\gamma}'')}{\lVert \boldsymbol{\gamma}' \rVert^3} = \frac{x'y'' - y'x''}{(x'^2 + y'^2)^{3/2}} . $$ {#eq:gpc-signed-formula}
:::

::: proof
Let $v = \lVert \boldsymbol{\gamma}' \rVert$, so that $\mathbf{T} = \boldsymbol{\gamma}'/v$ and $d/ds = (1/v)\,d/dt$. Then
$$ \frac{d\mathbf{T}}{ds} = \frac{1}{v}\Big( \frac{\boldsymbol{\gamma}''}{v} - \frac{v'}{v^2}\boldsymbol{\gamma}' \Big) . $$
The determinant is linear in each column and $\det(\boldsymbol{\gamma}', \boldsymbol{\gamma}') = 0$. So $\det(\mathbf{T}, d\mathbf{T}/ds) = \det(\boldsymbol{\gamma}'/v, \boldsymbol{\gamma}''/v^2) = \det(\boldsymbol{\gamma}', \boldsymbol{\gamma}'')/v^3$.
:::

::: example ex:gpc-signed-examples (Circles, ellipses and graphs)
The circle $(r\cos t, r\sin t)$ has $\boldsymbol{\gamma}' = (-r\sin t, r\cos t)$ and $\boldsymbol{\gamma}'' = (-r\cos t, -r\sin t)$, so the determinant is $r^2$ and $\kappa_s = r^2/r^3 = 1/r$. Run clockwise, as $(r\cos t, -r\sin t)$, it has $\kappa_s = -1/r$.

The ellipse $(a\cos t, b\sin t)$ with $a, b > 0$ has $\det(\boldsymbol{\gamma}', \boldsymbol{\gamma}'') = ab\sin^2 t + ab\cos^2 t = ab$, so
$$ \kappa_s(t) = \frac{ab}{(a^2\sin^2 t + b^2\cos^2 t)^{3/2}} . $$ {#eq:gpc-ellipse-curvature}
For $a > b$ it is largest, $a/b^2$, at the ends $t = 0, \pi$ of the long axis, and smallest, $b/a^2$, at the ends of the short axis.

The graph $(t, f(t))$ of a function of class $C^2$ has $\kappa_s = f''/(1 + f'^2)^{3/2}$. Its sign is the sign of $f''$, so the graph turns left where $f$ is convex.
:::

The signed curvature depends on the direction in which the curve runs. If $\tilde{\boldsymbol{\beta}}(s) = \boldsymbol{\beta}(-s)$, then $\tilde{\mathbf{T}}(s) = -\mathbf{T}(-s)$ and $\tilde{\mathbf{T}}'(s) = \mathbf{T}'(-s)$, so $\tilde\kappa_s(s) = \det(-\mathbf{T}, \mathbf{T}')(-s) = -\kappa_s(-s)$. A proper rigid motion keeps $\kappa_s$, and a reflection changes its sign, as for the torsion in @prop:scv-invariance (@exr:gpc-reflection-sign).

## Angle functions

The unit tangent of a plane curve is a point of the unit circle $S^1$, so at each $s$ there is an angle $\alpha$ with $\mathbf{T}(s) = \mathbf{e}(\alpha)$. The angle is fixed only up to a multiple of $2\pi$. We want to choose it so that it changes continuously with $s$.

::: definition def:gpc-angle-function (Angle function)
Let $K \subseteq \mathbb{R}^m$ and let $\boldsymbol{\varphi} : K \to S^1$ be continuous. An **angle function** of $\boldsymbol{\varphi}$ is a continuous function $\theta : K \to \mathbb{R}$ with $\boldsymbol{\varphi}(\mathbf{p}) = \mathbf{e}(\theta(\mathbf{p}))$ for all $\mathbf{p} \in K$. An angle function of a regular plane curve is an angle function of its unit tangent.
:::

::: lean def:gpc-angle-function
:::

The proof that angle functions exist uses one small fact about two unit vectors $\mathbf{u}$ and $\mathbf{w}$ with $\mathbf{u} \cdot \mathbf{w} > 0$. Put
$$ \operatorname{ang}(\mathbf{u}, \mathbf{w}) = \arcsin \det(\mathbf{u}, \mathbf{w}) \in (-\pi/2, \pi/2) . $$ {#eq:gpc-ang}
The vectors $\mathbf{u}$ and $J\mathbf{u}$ form an orthonormal basis, and $\mathbf{w} = (\mathbf{u} \cdot \mathbf{w})\mathbf{u} + \det(\mathbf{u}, \mathbf{w})\,J\mathbf{u}$. With $\delta = \operatorname{ang}(\mathbf{u}, \mathbf{w})$ the second coefficient is $\sin\delta$, and the first is the positive root $\cos\delta$ of $1 - \sin^2\delta$. Since $\mathbf{e}(\alpha + \delta) = \cos\delta\,\mathbf{e}(\alpha) + \sin\delta\,J\mathbf{e}(\alpha)$, we get
$$ \mathbf{u} = \mathbf{e}(\alpha) \implies \mathbf{w} = \mathbf{e}\big(\alpha + \operatorname{ang}(\mathbf{u}, \mathbf{w})\big) . $$ {#eq:gpc-ang-step}
The function $\operatorname{ang}$ is continuous on the set of pairs with $\mathbf{u} \cdot \mathbf{w} > 0$, and $\operatorname{ang}(\mathbf{u}, \mathbf{u}) = 0$.

::: theorem thm:gpc-lifting (Existence and uniqueness of angle functions) {lean="none: this library has only the uniqueness of the angle function, not its existence"}
Let $K \subseteq \mathbb{R}^m$ be compact and convex, let $\boldsymbol{\varphi} : K \to S^1$ be continuous, let $\mathbf{p}_0 \in K$ and let $\theta_0$ be an angle with $\boldsymbol{\varphi}(\mathbf{p}_0) = \mathbf{e}(\theta_0)$. Then $\boldsymbol{\varphi}$ has exactly one angle function $\theta$ with $\theta(\mathbf{p}_0) = \theta_0$.
:::

::: proof
Uniqueness. Let $\theta$ and $\tilde\theta$ be two such angle functions. For each $\mathbf{p}$, $\mathbf{e}(\theta(\mathbf{p})) = \mathbf{e}(\tilde\theta(\mathbf{p}))$, so $g = (\theta - \tilde\theta)/2\pi$ takes integer values. For $\mathbf{p} \in K$ the segment from $\mathbf{p}_0$ to $\mathbf{p}$ lies in $K$, and $g$ is continuous on it. By the intermediate value theorem (@thm:intermediate-value), $g$ is constant on the segment, so $g(\mathbf{p}) = g(\mathbf{p}_0) = 0$.

Existence. By @thm:uniform-continuity-rn, $\boldsymbol{\varphi}$ is uniformly continuous on $K$, so there is $\delta > 0$ with $\lVert \boldsymbol{\varphi}(\mathbf{p}) - \boldsymbol{\varphi}(\mathbf{q}) \rVert < \sqrt{2}$ whenever $\lVert \mathbf{p} - \mathbf{q} \rVert < \delta$. For unit vectors, $\lVert \mathbf{u} - \mathbf{w} \rVert^2 = 2 - 2\,\mathbf{u} \cdot \mathbf{w}$, so then $\boldsymbol{\varphi}(\mathbf{p}) \cdot \boldsymbol{\varphi}(\mathbf{q}) > 0$. The set $K$ is bounded, of diameter $D$ say. Choose an integer $n$ with $D/n < \delta$. For $\mathbf{p} \in K$ let $\mathbf{p}_k = \mathbf{p}_0 + \frac{k}{n}(\mathbf{p} - \mathbf{p}_0)$ for $k = 0, \dots, n$. These points lie in $K$ because $K$ is convex, and $\lVert \mathbf{p}_k - \mathbf{p}_{k-1} \rVert \le D/n < \delta$. Define
$$ \theta(\mathbf{p}) = \theta_0 + \sum_{k=1}^{n} \operatorname{ang}\big(\boldsymbol{\varphi}(\mathbf{p}_{k-1}), \boldsymbol{\varphi}(\mathbf{p}_k)\big) . $$
By @eq:gpc-ang-step and induction on $k$, $\boldsymbol{\varphi}(\mathbf{p}_k) = \mathbf{e}(\theta_0 + \text{the first } k \text{ terms})$, so $\boldsymbol{\varphi}(\mathbf{p}) = \mathbf{e}(\theta(\mathbf{p}))$. Each $\mathbf{p}_k$ depends continuously on $\mathbf{p}$, and each pair of neighbouring values has a positive dot product, so each term is continuous in $\mathbf{p}$. For $\mathbf{p} = \mathbf{p}_0$ all terms are $\operatorname{ang}(\mathbf{u}, \mathbf{u}) = 0$, so $\theta(\mathbf{p}_0) = \theta_0$.
:::

For a regular curve on $[a, b]$ we use the theorem with $K = [a, b]$. Two angle functions of the same curve differ by a constant $2\pi k$, since by uniqueness each is fixed by its value at $a$. On an open interval, angle functions also exist: build them on an increasing sequence of compact intervals, and they agree by uniqueness. @sec:gpc-rotation-index uses the theorem on a rectangle, and @sec:gpc-turning-tangents on a triangle.

::: proposition prop:gpc-angle-derivative (The angle changes at the rate of the curvature)
Let $\boldsymbol{\beta}$ be a unit speed plane curve of class $C^2$ and $\theta$ an angle function of it. Then $\theta$ is of class $C^1$ and $\theta' = \kappa_s$.
:::

::: proof
Fix $s_1$. For $s$ near $s_1$, $\mathbf{T}(s_1) \cdot \mathbf{T}(s) > 0$, and $\theta(s_1) + \operatorname{ang}(\mathbf{T}(s_1), \mathbf{T}(s))$ is an angle function there by @eq:gpc-ang-step. It agrees with $\theta$ at $s_1$, so by uniqueness it equals $\theta$ near $s_1$. The arcsine has derivative $1/\sqrt{1 - y^2}$, and $\det(\mathbf{T}(s_1), \mathbf{T}(s)) = 0$ at $s = s_1$. So $\theta'(s_1) = \det(\mathbf{T}(s_1), \mathbf{T}'(s_1)) = \kappa_s(s_1)$, and $\kappa_s$ is continuous.
:::

::: lean prop:gpc-angle-derivative
:::

## Curves from their curvature

In space, Chapter 1 needed a theorem on linear systems to rebuild a curve from $\kappa$ and $\tau$. In the plane, the angle turns the problem into two integrations, and no condition $\kappa > 0$ is needed.

::: theorem thm:gpc-plane-fundamental (The fundamental theorem for plane curves) {lean="none: this library has only the existence of the curve for the whole line, not the uniqueness up to a rigid motion"}
Let $\kappa$ be continuous on an interval $I$, let $s_0 \in I$, let $\mathbf{p}_0 \in \mathbb{R}^2$ and $\theta_0 \in \mathbb{R}$. Put
$$ \theta(s) = \theta_0 + \int_{s_0}^{s} \kappa(u)\,du , \qquad \boldsymbol{\beta}(s) = \mathbf{p}_0 + \int_{s_0}^{s} \mathbf{e}(\theta(u))\,du . $$ {#eq:gpc-rebuild}
Then $\boldsymbol{\beta}$ is a unit speed curve of class $C^2$ with signed curvature $\kappa$, $\boldsymbol{\beta}(s_0) = \mathbf{p}_0$ and $\mathbf{T}(s_0) = \mathbf{e}(\theta_0)$. Every unit speed curve on $I$ with signed curvature $\kappa$ is the image of $\boldsymbol{\beta}$ under one proper rigid motion.
:::

::: proof
By the fundamental theorem of calculus, $\boldsymbol{\beta}' = \mathbf{e}(\theta)$, which has length $1$, and $\mathbf{T}' = \theta'\,J\mathbf{e}(\theta) = \kappa\,J\mathbf{T}$. So $\boldsymbol{\beta}$ has the signed curvature $\kappa$, and the values at $s_0$ are right.

Let $\tilde{\boldsymbol{\beta}}$ be another unit speed curve with the signed curvature $\kappa$, and let $\tilde\theta$ be an angle function of it. By @prop:gpc-angle-derivative, $\tilde\theta' = \kappa = \theta'$, so $\tilde\theta = \theta + c$ for a constant $c$. Let $R$ be the rotation by $c$, so that $R\,\mathbf{e}(\alpha) = \mathbf{e}(\alpha + c)$. Then $\tilde{\mathbf{T}} = \mathbf{e}(\theta + c) = R\mathbf{T}$, so $\tilde{\boldsymbol{\beta}} - R\boldsymbol{\beta}$ has the derivative $\mathbf{0}$ and is a constant $\mathbf{b}$. The map $\mathbf{x} \mapsto R\mathbf{x} + \mathbf{b}$ is a proper rigid motion (@def:scv-rigid-motion).
:::

::: example ex:gpc-clothoid (The Euler spiral)
Take $\kappa(s) = s$ with $s_0 = 0$, $\mathbf{p}_0 = \mathbf{0}$ and $\theta_0 = 0$. Then $\theta(s) = s^2/2$ and
$$ \boldsymbol{\beta}(s) = \Big( \int_0^s \cos\frac{u^2}{2}\,du , \; \int_0^s \sin\frac{u^2}{2}\,du \Big) . $$
This curve, the [Euler spiral]{.idx} or clothoid, has curvature in proportion to arc length, so road and railway designers use it to join a straight line to a curve. The substitution $w = u^2/2$ turns the first integral into $\int \cos w\,(2w)^{-1/2}\,dw$. Over the intervals between the zeros of $\cos w$ the pieces of this integral alternate in sign and shrink, so it converges as $s \to \infty$, and so does the second. The limits are the Fresnel integrals, both equal to $\sqrt{\pi}/2$, a value we take without proof. The curve winds into the points $\pm(\sqrt{\pi}/2, \sqrt{\pi}/2)$, since $\kappa$ is odd and $\boldsymbol{\beta}(-s) = -\boldsymbol{\beta}(s)$. @fig:gpc-angle shows the curve and its angle function.
:::

::: figure fig:gpc-angle {fig=g3-gpc-angle width=1.0}
Left: the Euler spiral of @ex:gpc-clothoid for $-3.5 \le s \le 3.5$, with its unit tangent at $s = -2, -1, 0, 1, 2$. Right: its angle function $\theta(s) = s^2/2$. At $s = \pm\sqrt{2\pi} \approx \pm 2.51$ the angle is $\pi$, and the tangent points along $(-1, 0)$.
:::

For a general $\kappa$ the integrals in @eq:gpc-rebuild have no closed form. A computer evaluates them with a quadrature rule, which is simpler than the Runge-Kutta method of @alg:scv-rebuild.

::: check chk:gpc-signed
1. Find the signed curvature of the parabola $(t, t^2)$ and of $(t, -t^2)$ at $t = 0$.
2. Use @eq:gpc-rebuild with $\kappa(s) = 1/(1 + s^2)$, $s_0 = 0$, $\mathbf{p}_0 = \mathbf{0}$ and $\theta_0 = 0$. Show that $\boldsymbol{\beta}(s) = (\operatorname{arsinh} s, \sqrt{1 + s^2} - 1)$, a piece of the graph of $\cosh x - 1$.
3. An angle function of a curve on $[0, 1]$ has $\theta(0) = 0.3$. Which values can another angle function of the same curve take at $0$?
:::
