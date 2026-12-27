---
title: Solutions
---

## Check yourself

::: answer chk:ffm-definition
1. $\mathbf{x}_u = (1, 0, h_u)$ and $\mathbf{x}_v = (0, 1, h_v)$, so $E = 1 + h_u^2$, $F = h_u h_v$ and $G = 1 + h_v^2$.
2. $\mathbf{x}_r = (\cos\theta, \sin\theta, 1)$ and $\mathbf{x}_\theta = (-r\sin\theta, r\cos\theta, 0)$, so $E = 2$, $F = 0$ and $G = r^2$. This is @prop:ffm-revolution with the profile $(r, r)$ and the parameters in the other order.
:::

::: answer chk:ffm-lengths-angles
1. The parallel $v = v_0$ has the speed $\sqrt{E} = A + R\cos v_0$ in $u$, so its length is $2\pi(A + R\cos v_0)$. The meridian has the speed $\sqrt{G} = R$, so its length is $2\pi R$.
2. The curve $\theta = \varphi$ has the velocity $\mathbf{x}_\theta + \mathbf{x}_\varphi$. On the equator $E = G = 1$ and $F = 0$, so by @eq:ffm-angle it meets the equator, with the velocity $\mathbf{x}_\theta$, at the angle with $\cos\vartheta = 1/\sqrt2$, that is $45^\circ$.
:::

::: answer chk:ffm-area
1. $\mathbf{x}_u = (1, 0, v)$ and $\mathbf{x}_v = (0, 1, u)$ give $EG - F^2 = (1 + v^2)(1 + u^2) - u^2v^2 = 1 + u^2 + v^2$. The area is $\int_0^1\!\int_0^1 \sqrt{1 + u^2 + v^2}\,du\,dv$. The integrand is more than $1$ except at one point, so the area is more than $1$.
2. By @ex:ffm-cap the band has the area $2\pi(\sin 30^\circ + \sin 30^\circ) = 2\pi$, which is half of $4\pi$.
:::

::: answer chk:ffm-isometries
1. Yes. The map is the restriction of a linear map with an orthogonal matrix, so its differential keeps inner products, and it is its own inverse.
2. The segment from $(0, 0, 0)$ to $(2\pi, 0, 0)$ goes onto the circle $v = 0$ of the cylinder, which is closed. Its length is $2\pi$.
:::

::: answer chk:ffm-conformal
1. Its differential is $2I$, so $\langle d\boldsymbol{\varphi}(\mathbf{w}_1), d\boldsymbol{\varphi}(\mathbf{w}_2) \rangle = 4\langle \mathbf{w}_1, \mathbf{w}_2 \rangle$, and the map is conformal with $\lambda = 2$. It multiplies areas by $4$, so it is not equiareal.
2. $\lambda = 1/\cos 45^\circ = \sqrt2$. Areas are multiplied by $\lambda^2 = 2$.
:::

::: answer chk:ffm-maps
1. The matrix $\operatorname{diag}(2, 1)$ has the singular values $2$ and $1$. The indicatrix is the ellipse $x^2/4 + y^2 = 1$, twice as wide as it is high.
2. By the table, $\sigma = 1/\cos 60^\circ = 2$ along the parallels and $1$ along the meridians. Areas are multiplied by $\sigma_1\sigma_2 = 2$.
:::

## Exercises

::: solution exr:ffm-ellipsoid
We have $\mathbf{x}_u = (-a\cos v\sin u, \ b\cos v\cos u, \ 0)$ and $\mathbf{x}_v = (-a\sin v\cos u, \ -b\sin v\sin u, \ c\cos v)$. So
$$ \begin{gathered} E = \cos^2 v\,(a^2\sin^2 u + b^2\cos^2 u) , \qquad F = (a^2 - b^2)\sin u\cos u\sin v\cos v , \\ G = \sin^2 v\,(a^2\cos^2 u + b^2\sin^2 u) + c^2\cos^2 v . \end{gathered} $$
The factor $\sin u\cos u\sin v\cos v$ is not $0$ on an open part of the chart, so $F = 0$ everywhere exactly when $a = b$, that is, when the ellipsoid is a surface of revolution about the $z$-axis.
:::

::: solution exr:ffm-loxodrome-length
With the latitude as the parameter, $\theta' = \tan\beta/\cos\varphi$, and by @eq:ffm-sphere the speed is $\sqrt{\cos^2\varphi\,\theta'^2 + 1} = \sqrt{\tan^2\beta + 1} = 1/\cos\beta$. So the length is $(\varphi_1 - \varphi_0)/\cos\beta$. From pole to pole the latitude runs over an interval of length $\pi$, and the length is $\pi/\cos 75^\circ \approx 12.14$, about $3.9$ times the length of a meridian from pole to pole. Since $\psi(\varphi) \to \pm\infty$ at the poles, $\theta$ is not bounded, and the loxodrome turns infinitely often around each pole.
:::

::: solution exr:ffm-band
By @eq:ffm-sphere the area is $\int_0^{2\pi}\!\int_{\varphi_0}^{\varphi_1} \cos\varphi\,d\varphi\,d\theta = 2\pi(\sin\varphi_1 - \sin\varphi_0)$. Between the tropics this is $4\pi\sin 23.44^\circ$, so the fraction is $\sin 23.44^\circ \approx 0.398$, about two fifths.
:::

::: solution exr:ffm-cone
1. $\mathbf{x}_r = (\sin\alpha\cos\theta, \sin\alpha\sin\theta, \cos\alpha)$ is a unit vector, and $\mathbf{x}_\theta = r\sin\alpha\,(-\sin\theta, \cos\theta, 0)$ is orthogonal to it. So $E = 1$, $F = 0$ and $G = r^2\sin^2\alpha$.
2. Let $s = \sin\alpha$. Then $\bar{\mathbf{x}}_r = (\cos s\theta, \sin s\theta, 0)$ and $\bar{\mathbf{x}}_\theta = rs\,(-\sin s\theta, \cos s\theta, 0)$, so $\bar E = 1$, $\bar F = 0$ and $\bar G = r^2 s^2$. On $U = (0, \infty) \times (\theta_0, \theta_0 + 2\pi)$ both maps are charts, since $s < 1$ keeps $\bar{\mathbf{x}}$ one to one. By @thm:ffm-isometry-criterion, $\bar{\mathbf{x}} \circ \mathbf{x}^{-1}$ is an isometry of $\mathbf{x}(U)$ onto $\bar{\mathbf{x}}(U)$. Each point of $C$ lies in such a set.
3. The image is the open sector of the plane with the angle $2\pi\sin\alpha$ at the origin. A paper cone cut along a ruling lies flat as a circular sector with this angle, and the distance from the vertex is kept.
:::

::: solution exr:ffm-meridians
1. The meridian $\varphi \mapsto \mathbf{x}(\theta_i, \varphi)$ has the velocity $(-\sin\varphi\cos\theta_i, -\sin\varphi\sin\theta_i, \cos\varphi)$, which is $(-\cos\theta_i, -\sin\theta_i, 0)$ at $\varphi = \pi/2$. These are unit vectors with the inner product $\cos\theta_1\cos\theta_2 + \sin\theta_1\sin\theta_2 = \cos(\theta_2 - \theta_1)$, so the angle is $\theta_2 - \theta_1$.
2. The pole is not in the image of the chart. At $\varphi = \pi/2$ the formula gives $E = 0$ and $\mathbf{x}_\theta = \mathbf{0}$, so the chart is not regular there and @eq:ffm-angle cannot be used.
3. The vectors $\mathbf{x}_\theta/\cos\varphi$ and $\mathbf{x}_\varphi$ are an orthonormal basis of the tangent plane. The velocity makes the angle $\beta$ with the second, so it makes the angle $\pi/2 - \beta$ with the first, which is the direction of the parallel.
:::

::: solution exr:ffm-revolution-area
1. By @prop:ffm-revolution, $EG - F^2 = f^2$. So the area is $\int_c^d\!\int_0^{2\pi} f(s)\,du\,ds = 2\pi\int_c^d f\,ds$. With $L = d - c$ and $\bar f = \frac{1}{L}\int_c^d f\,ds$ this is $2\pi\bar f L$.
2. The torus has the profile $f = A + R\cos(s/R)$, $0 \le s \le 2\pi R$, with $L = 2\pi R$ and $\bar f = A$. Its area is $4\pi^2 AR$. The sphere has $f = \cos s$ on $[-\pi/2, \pi/2]$, and $2\pi\int\cos s\,ds = 4\pi$.
:::

::: solution exr:ffm-mercator-formulas
1. $e^{Y} = \tan(\pi/4 + \varphi/2)$ gives $\varphi = 2\arctan e^{Y} - \pi/2$. The heights are $\psi(30^\circ) = 0.5493$, $\psi(60^\circ) = 1.3170$ and $\psi(80^\circ) = 2.4362$. The parallel at $80^\circ$ is more than four times as high as the one at $30^\circ$.
2. Areas are multiplied by $\lambda^2 = 1/\cos^2 72^\circ \approx 10.5$.
3. The image is the line from $(0, 0)$ to $(\pi/2, \psi(60^\circ)) = (1.5708, 1.3170)$. Its angle with the vertical has $\tan\beta = 1.5708/1.3170 = 1.1927$, so $\beta \approx 50.0^\circ$. By @exr:ffm-loxodrome-length the path has the length $(\pi/3)/\cos\beta \approx 1.6299$ on the unit sphere, that is about $10\,384$ km on the Earth.
:::

::: solution exr:ffm-isometry-revolution
1. $\bar f'^2 + \bar g'^2 = c^2 f'^2 + 1 - c^2 f'^2 = 1$.
2. By @prop:ffm-revolution, $\mathbf{x}$ has $E = f^2$, $F = 0$, $G = 1$, and $\bar{\mathbf{x}}$ has $\bar E = c^2 f^2$, $\bar F = 0$, $\bar G = 1$. The map $\mathbf{y}(u, s) = \bar{\mathbf{x}}(u/c, s)$ has $\mathbf{y}_u = \bar{\mathbf{x}}_u/c$ and $\mathbf{y}_s = \bar{\mathbf{x}}_s$, so its coefficients are $f^2$, $0$, $1$. On a strip of $u$ of width less than $2\pi\min(1, c)$ both $\mathbf{x}$ and $\mathbf{y}$ are charts, and @thm:ffm-isometry-criterion applies.
3. Here $f = \cos s$ and $\lvert f' \rvert = \lvert \sin s \rvert$. For $c = \frac12$ the condition holds for all $s \in (-\pi/2, \pi/2)$, so the whole sphere minus the poles is locally isometric to the surface with $\bar f = \frac12\cos s$. The profile meets the axis at the ends at an angle, since $\bar f' \to \mp\frac12$, so the surface is a spindle with a cone point at each end. Its parallels are half as long, and the sphere wraps twice around it. For $c = 2$ the condition is $\lvert \sin s \rvert < \frac12$, the band between the latitudes $\pm 30^\circ$. The new surface has $\bar f = 2\cos s$, a barrel whose profile becomes horizontal at the edges, and the band covers half of it.
:::

::: solution exr:ffm-angle-linear
The vectors $\mathbf{e}_1 + \mathbf{e}_2$ and $\mathbf{e}_1 - \mathbf{e}_2$ are orthogonal, so $0 = \langle L\mathbf{e}_1 + L\mathbf{e}_2, L\mathbf{e}_1 - L\mathbf{e}_2 \rangle = \lVert L\mathbf{e}_1 \rVert^2 - \lVert L\mathbf{e}_2 \rVert^2$. Let $\lambda = \lVert L\mathbf{e}_1 \rVert = \lVert L\mathbf{e}_2 \rVert > 0$. Since $L\mathbf{e}_1 \perp L\mathbf{e}_2$, for $\mathbf{w}_i = a_i\mathbf{e}_1 + b_i\mathbf{e}_2$ we get $\langle L\mathbf{w}_1, L\mathbf{w}_2 \rangle = \lambda^2(a_1a_2 + b_1b_2) = \lambda^2\langle \mathbf{w}_1, \mathbf{w}_2 \rangle$.

Let $\boldsymbol{\varphi}$ keep the angles of curves. Each tangent vector at $\mathbf{p}$ is the velocity of a curve, so $d\boldsymbol{\varphi}_{\mathbf{p}}$ maps orthogonal vectors to orthogonal vectors. By the first part @eq:ffm-conformal holds with some $\lambda(\mathbf{p})$. In a chart, $\lambda^2 = \lVert d\boldsymbol{\varphi}(\mathbf{x}_u) \rVert^2 / E$ is smooth, so $\boldsymbol{\varphi}$ is conformal.
:::

::: solution exr:ffm-stereo-circles
1. Put $x = 2u/(1 + r^2)$, $y = 2v/(1 + r^2)$, $z = (r^2 - 1)/(r^2 + 1)$ into the equation of the plane and multiply by $1 + r^2$. This gives $2au + 2bv + c(r^2 - 1) = d(r^2 + 1)$, which is the equation. Since $\pi_{\mathbf{n}}$ is a bijection onto the plane, the image is exactly this set.
2. The circle passes through $\mathbf{n} = (0, 0, 1)$ exactly when $c = d$. Then the equation is $au + bv = c$, a line, since $a^2 + b^2 > d^2 - c^2 = 0$. If $c \ne d$, divide by $c - d$ and complete the squares. The centre is $-(a, b)/(c - d)$ and the squared radius is
$$ \frac{a^2 + b^2}{(c - d)^2} + \frac{c + d}{c - d} = \frac{a^2 + b^2 + c^2 - d^2}{(c - d)^2} > 0 . $$
3. The origin lies on the image when $c + d = 0$, that is, when the plane contains the south pole $(0, 0, -1)$. The south pole goes to the origin.
:::

::: solution exr:ffm-sphere-plane
1. A composition of local diffeomorphisms is one. If $\boldsymbol{\varphi}$ and $\boldsymbol{\chi}$ have the scale factors $\lambda$ and $\mu$, the chain rule gives $\langle d\boldsymbol{\chi}\,d\boldsymbol{\varphi}\,\mathbf{w}_1, d\boldsymbol{\chi}\,d\boldsymbol{\varphi}\,\mathbf{w}_2 \rangle = (\mu \circ \boldsymbol{\varphi})^2\lambda^2\langle \mathbf{w}_1, \mathbf{w}_2 \rangle$.
2. $\boldsymbol{\epsilon}_X = e^{Y}(-\sin X, \cos X)$ and $\boldsymbol{\epsilon}_Y = e^{Y}(\cos X, \sin X)$, so $\bar E = \bar G = e^{2Y}$ and $\bar F = 0$. The identity chart has $E = G = 1$ and $F = 0$, and @thm:ffm-conformal-criterion gives the scale factor $e^{Y}$ on each set where $\boldsymbol{\epsilon}$ is one to one. So $\boldsymbol{\epsilon}$ is a conformal local diffeomorphism.
3. The point $\mathbf{x}(\theta, \varphi)$ goes to $(\theta, \psi)$ and then to $e^{\psi}(\cos\theta, \sin\theta)$. Here $e^{\psi} = \tan(\pi/4 + \varphi/2) = (1 + \sin\varphi)/\cos\varphi = \cos\varphi/(1 - \sin\varphi)$. By @eq:rsf-stereo, $\pi_{\mathbf{n}}(\mathbf{x}(\theta, \varphi)) = (\cos\varphi\cos\theta, \cos\varphi\sin\theta)/(1 - \sin\varphi)$, the same point. So $\pi_{\mathbf{n}}$ is conformal off $C$, with the scale factor $e^{\psi}/\cos\varphi = 1/(1 - \sin\varphi)$, as in @prop:ffm-stereographic-conformal. By @prop:rsf-stereographic it maps $S^2 \setminus \{\mathbf{n}\}$ onto the plane, and the south pole goes to the origin. So the sphere minus both poles goes onto the plane minus the origin.
:::

::: solution exr:ffm-mercator-1569
1. The chart keeps the meridians vertical and spaced by the longitude, so a parallel of length $2\pi\cos\varphi$ is drawn with the length $2\pi$, and the horizontal scale is $\sec\varphi$. By @eq:ffm-loxodrome a loxodrome has $d\theta/d\varphi = \tan\beta\sec\varphi$, so on a chart with the height $Y(\varphi)$ its slope is $dY/dX = Y'(\varphi)\cos\varphi/\tan\beta$. This is constant along each loxodrome only if $Y'\cos\varphi$ is constant, and the scale $1$ on the equator gives $Y' = \sec\varphi$. Then Wright's sum is a Riemann sum of $\int_0^{n\Delta}\sec\varphi\,d\varphi = \psi(n\Delta)$.
2. With $\Delta = 1^\circ$ the sum with the right ends is $1.32577$, and the sum with the midpoints is $1.31691$. The value $\psi(60^\circ) = 1.31696$ lies between them. The first error is about $9 \cdot 10^{-3}$ and the second about $4 \cdot 10^{-5}$.
:::

::: solution exr:ffm-lambert
1. The chart $\bar{\mathbf{x}}(\theta, \varphi) = (\theta, \sin\varphi, 0)$ of the plane has $\bar E = 1$, $\bar F = 0$ and $\bar G = \cos^2\varphi$. So $\bar E\bar G - \bar F^2 = \cos^2\varphi = EG - F^2$ by @eq:ffm-sphere, and @eq:ffm-equiareal holds. The map is the projection of @thm:ffm-archimedes followed by the local isometry of the cylinder onto the plane of @sec:ffm-isometries.
2. With the distance $\varepsilon = \pi/2 - \varphi$ from the pole, the sphere has the chart $(\sin\varepsilon\cos\theta, \sin\varepsilon\sin\theta, \cos\varepsilon)$ with $E = \sin^2\varepsilon$, $F = 0$, $G = 1$. The image chart $\rho(\varepsilon)(\cos\theta, \sin\theta, 0)$ has $\bar E = \rho^2$, $\bar F = 0$, $\bar G = \rho'^2$. So @eq:ffm-equiareal says $\rho^2\rho'^2 = \sin^2\varepsilon$, that is $\rho\rho' = \sin\varepsilon$ for increasing $\rho$. With $\rho(0) = 0$ this gives $\frac12\rho^2 = 1 - \cos\varepsilon = 2\sin^2(\varepsilon/2)$, so $\rho = 2\sin(\varepsilon/2)$.
3. As $\varepsilon$ runs over $[0, \pi)$, $\rho$ runs over $[0, 2)$. The disc of radius $2$ has the area $4\pi$, the area of the sphere.
:::

::: solution exr:ffm-gauss1825
1. $(d\theta + i\,d\psi)(d\theta - i\,d\psi) = d\theta^2 + d\psi^2$, and $d\psi = d\varphi/\cos\varphi$. So the right side is $\cos^2\varphi\,d\theta^2 + d\varphi^2$. In the coordinates $(\theta, \psi)$ this says $E = G = \cos^2\varphi$ and $F = 0$.
2. For $w^k$ the derivative in $\psi$ is $i$ times the derivative in $\theta$, so $X_\psi + iY_\psi = i(X_\theta + iY_\theta)$, which gives the two equations. The chart $(\theta, \psi) \mapsto (X, Y, 0)$ has $\bar E = X_\theta^2 + Y_\theta^2$, $\bar F = X_\theta X_\psi + Y_\theta Y_\psi = -X_\theta Y_\theta + Y_\theta X_\theta = 0$ and $\bar G = Y_\theta^2 + X_\theta^2 = \bar E$. Its Jacobian determinant is $X_\theta Y_\psi - X_\psi Y_\theta = \bar E$. Where $\bar E \ne 0$ the map is a local diffeomorphism, and @thm:ffm-conformal-criterion applies with $\mu^2 = \bar E/\cos^2\varphi$.
3. $f(w) = w$ gives $X = \theta$, $Y = \psi$, Mercator's projection. And $e^{i(\theta - i\psi)} = e^{\psi + i\theta} = e^{\psi}(\cos\theta + i\sin\theta)$, which is $\pi_{\mathbf{n}}$ by @exr:ffm-sphere-plane.
:::

::: solution exr:ffm-mesh-area
1. The program prints these errors.

| $n$ | midpoint | $\pi^3/(6n^2)$ | mesh | combined |
|---|---|---|---|---|
| $25$ | $8.272 \cdot 10^{-3}$ | $8.268 \cdot 10^{-3}$ | $-4.130 \cdot 10^{-2}$ | $1.03 \cdot 10^{-5}$ |
| $50$ | $2.067 \cdot 10^{-3}$ | $2.067 \cdot 10^{-3}$ | $-1.033 \cdot 10^{-2}$ | $6.46 \cdot 10^{-7}$ |
| $100$ | $5.168 \cdot 10^{-4}$ | $5.168 \cdot 10^{-4}$ | $-2.584 \cdot 10^{-3}$ | $4.04 \cdot 10^{-8}$ |
| $200$ | $1.292 \cdot 10^{-4}$ | $1.292 \cdot 10^{-4}$ | $-6.460 \cdot 10^{-4}$ | $2.52 \cdot 10^{-9}$ |

The mesh errors are $-4.99$ to $-5.00$ times the midpoint errors. The integrand $\cos\varphi$ does not depend on $\theta$, and the midpoint sum in $\varphi$ is $h/\sin(h/2) = 2 + h^2/12 + \dots$ with $h = \pi/n$. So the midpoint error is $4\pi h^2/24 + \dots = \pi^3/(6n^2) + \dots$.

2. The combination removes the terms of order $1/n^2$. Its error falls by a factor of $16$ at each doubling, so it is of order $1/n^4$.
3. On the torus the integrand $R(A + R\cos v)$ does not depend on $u$, and the sum of $\cos v$ over equally spaced midpoints of a full period is $0$. So the midpoint sum equals the integral, and the only errors come from the differences and from rounding.
:::

::: solution exr:ffm-lean
The determinant of a $2 \times 2$ matrix is $ad - bc$, and with the sums written out both sides are polynomials in the six coordinates, so `ring` closes the goal. For the second part, the left side minus the right side is $(\sin^2 u + \cos^2 u)(\cosh^2 v - \sinh^2 v - 1) + (\sin^2 u + \cos^2 u - 1)$, which `linear_combination` checks.

```lean
open Matrix in
example (a b : Fin 3 → ℝ) (u v : ℝ) :
    !![a ⬝ᵥ a, a ⬝ᵥ b; a ⬝ᵥ b, b ⬝ᵥ b].det
        = (a 1 * b 2 - a 2 * b 1) ^ 2 + (a 2 * b 0 - a 0 * b 2) ^ 2 + (a 0 * b 1 - a 1 * b 0) ^ 2 ∧
      (-(Real.cosh v * Real.sin u)) ^ 2 + (Real.cosh v * Real.cos u) ^ 2
        = (-(Real.sinh v * Real.sin u)) ^ 2 + (Real.sinh v * Real.cos u) ^ 2 + 1 := by
  constructor
  · simp only [Matrix.det_fin_two_of, dotProduct, Fin.sum_univ_three]
    ring
  · linear_combination (Real.sin u ^ 2 + Real.cos u ^ 2) * Real.cosh_sq v + Real.sin_sq_add_cos_sq u
```
:::
