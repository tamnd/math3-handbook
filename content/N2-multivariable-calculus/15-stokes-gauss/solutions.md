---
title: Solutions
---

## Check yourself

::: answer chk:sg-curl-div
1. $\operatorname{curl} \mathbf{F} = (x - x, \ y - y, \ z - z) = \mathbf{0}$ and $\operatorname{div} \mathbf{F} = 0$. In fact $\mathbf{F} = \nabla(xyz)$. For $\mathbf{G}$ we get $\operatorname{curl} \mathbf{G} = (0 - 0, \ 0 - 0, \ -2y - 0) = (0, 0, -2y)$ and $\operatorname{div} \mathbf{G} = 2x - 2x + 1 = 1$.
2. With $F_1 = F_2 = 0$ and $F_3 = f$, @eq:sg-curl gives $(f_y - 0, \ 0 - f_x, \ 0 - 0) = (f_y, -f_x, 0)$. Its dot product with $\nabla f = (f_x, f_y, 0)$ is $f_y f_x - f_x f_y = 0$.
:::

::: answer chk:sg-stokes-patch
1. $\operatorname{curl} \mathbf{F} = (0, 0, 2)$ and $\mathbf{r}_\varphi \times \mathbf{r}_\theta = \sin\varphi \, \mathbf{r}$, so the flux is $\int_0^{2\pi} \int_0^{\pi/2} 2 \cos\varphi \sin\varphi \, d\varphi \, d\theta = 2\pi$. The side $\varphi = 0$ maps to the north pole, where $\mathbf{r}_\theta = \mathbf{0}$, so it gives 0. The sides $\theta = 0$ and $\theta = 2\pi$ map to the same half meridian, run in opposite directions, so they cancel. The side $\varphi = \pi/2$ is the equator, run with $\theta$ increasing, and $\oint -y \, dx + x \, dy = 2\pi$ there.
2. $\mathbf{r}_u = (0, 1, 0)$ and $\mathbf{r}_v = (1, 0, 0)$, so $\mathbf{r}_u \times \mathbf{r}_v = (0, 0, -1)$. The boundary of the square runs through $(0, 0, 0)$, $(0, 1, 0)$, $(1, 1, 0)$ and $(1, 0, 0)$ in this order, which is clockwise seen from above. Seen from below, from the tip of the normal, it is counterclockwise, as the right hand rule asks.
:::

::: answer chk:sg-stokes-surface
1. The can is a closed surface, so @eq:sg-closed-curl gives 0 for each field of class $C^1$. The field need not be computed.
2. At $(1, 0, 0)$ the normal is $\mathbf{e}_1$. On the bottom circle the surface lies above, so $\mathbf{e}_1 \times \mathbf{v}$ must point up, and $\mathbf{v} = \mathbf{e}_2$: the bottom circle runs counterclockwise seen from above. On the top circle $\mathbf{e}_1 \times \mathbf{v}$ must point down, so $\mathbf{v} = -\mathbf{e}_2$ and the top circle runs clockwise seen from above.
:::

::: answer chk:sg-gauss
1. $\operatorname{div} \mathbf{F} = y + z + x$, and each of the three terms has the integral $1/2$ over the cube, so the flux is $3/2$.
2. On the face in the plane $x = 0$ the points have $x = 0$ and the normal is $-\mathbf{e}_1$, so $\mathbf{x} \cdot \mathbf{n} = -x = 0$. The same holds on the faces in the planes $y = 0$ and $z = 0$: the position vector lies in the face. On the face $x + y + z = 1$ we have $\mathbf{n} = (1, 1, 1)/\sqrt{3}$ and $\mathbf{x} \cdot \mathbf{n} = 1/\sqrt{3}$. This face is an equilateral triangle with the side $\sqrt{2}$ and the area $\sqrt{3}/2$. So the volume is $\frac{1}{3} \cdot \frac{1}{\sqrt{3}} \cdot \frac{\sqrt{3}}{2} = \frac{1}{6}$.
:::

::: answer chk:sg-general
1. With Gauss's theorem: $\operatorname{div} \mathbf{F} = 3$, so the flux is $3 \cdot \frac{4\pi}{3}(27 - 1) = 104\pi$. Directly: on the outer sphere $\mathbf{F} \cdot \mathbf{n} = 3$ and the area is $36\pi$, which gives $108\pi$. On the inner sphere the outward normal of $E$ points to the origin, so $\mathbf{F} \cdot \mathbf{n} = -1$ and the area is $4\pi$, which gives $-4\pi$. The total is $104\pi$.
2. Yes. The origin is not in the box, so $\mathbf{E}$ is of class $C^1$ on an open set that contains the box, and $\operatorname{div} \mathbf{E} = 0$ there. @thm:gauss-box gives the flux 0.
:::

::: answer chk:sg-applications
1. The total flux out of the cube is $4\pi q$ by @prop:sg-gauss-law. The six faces are congruent and the charge is at the centre, so each face gets the same flux, $4\pi q/6 = 2\pi q/3$.
2. $\operatorname{div} \mathbf{u} = 1 + 1 - 2 = 0$. With a constant $\rho$ the continuity equation @eq:sg-continuity becomes $\rho \operatorname{div} \mathbf{u} = 0$, which holds. So yes.
:::

::: answer chk:sg-identities
1. $\operatorname{curl} \mathbf{F} = (0 - 2yz, \ 0 - z, \ 0 - x^2) = (-2yz, \ -z, \ -x^2)$. Its divergence is $0 + 0 + 0 = 0$.
2. $\operatorname{div} \mathbf{G} = 0 + 0 + 0 = 0$. The formula gives $A_1 = \int_0^z t \, dt - \int_0^y x \, ds = z^2/2 - xy$ and $A_2 = -\int_0^z y \, dt = -yz$. Then $\operatorname{curl}(A_1, A_2, 0) = (0 + y, \ z - 0, \ 0 + x) = (y, z, x)$.
:::

## Exercises

::: solution exr:sg-compute
1. $\operatorname{curl} \mathbf{F} = (0 - y, \ 0 - z, \ 0 - x) = (-y, -z, -x)$ and $\operatorname{div} \mathbf{F} = y + z + x$.
2. $\operatorname{curl} \mathbf{F} = (0, \ 0, \ e^x \cos y - e^x \cos y) = \mathbf{0}$ and $\operatorname{div} \mathbf{F} = e^x \sin y - e^x \sin y + 1 = 1$.
3. $\boldsymbol{\omega} \times \mathbf{x} = (\omega_2 z - \omega_3 y, \ \omega_3 x - \omega_1 z, \ \omega_1 y - \omega_2 x)$. The first component of the curl is $\partial_y(\omega_1 y - \omega_2 x) - \partial_z(\omega_3 x - \omega_1 z) = 2\omega_1$, and the other two follow in the same way, so $\operatorname{curl} \mathbf{F} = 2\boldsymbol{\omega}$. The divergence is 0, since the $i$-th component does not contain $x_i$. This is @ex:sg-rotation for each axis.
4. $\partial \rho / \partial x = x/\rho$, so $\partial_x (f(\rho) x) = f'(\rho) x^2/\rho + f(\rho)$. The sum over the three coordinates is $\operatorname{div} \mathbf{F} = \rho f'(\rho) + 3 f(\rho)$. The first component of the curl is $\partial_y(f z) - \partial_z(f y) = f' (yz - zy)/\rho = 0$, and so $\operatorname{curl} \mathbf{F} = \mathbf{0}$. The divergence is 0 when $\rho f' + 3f = 0$. Multiply by $\rho^2$: this is $(\rho^3 f)' = 0$, so $f = c/\rho^3$, the inverse square field and its multiples.
:::

::: solution exr:sg-gauss-flux
1. $\operatorname{div} \mathbf{F} = 3(x^2 + y^2 + z^2)$. In spherical coordinates the integral over the ball is $\int_0^1 3\rho^2 \cdot 4\pi \rho^2 \, d\rho = 12\pi/5$.
2. $\operatorname{div} \mathbf{F} = 3$ and the volume is 6, so the flux is 18.
3. $\operatorname{div} \mathbf{F} = 0 + 0 + 0 = 0$, so the flux is 0.
4. $\operatorname{div} \mathbf{F} = 3$ and the volume is $2\pi$, so the flux is $6\pi$.
:::

::: solution exr:sg-stokes-plane
1. $(\mathbf{e}_2 - \mathbf{e}_1) \times (\mathbf{e}_3 - \mathbf{e}_2) = (-1, 1, 0) \times (0, -1, 1) = (1, 1, 1)$. The edge turns counterclockwise around this vector, so $\mathbf{n} = (1, 1, 1)/\sqrt{3}$.
2. $\operatorname{curl} \mathbf{F} = (1, 1, 1)$, so $\operatorname{curl} \mathbf{F} \cdot \mathbf{n} = \sqrt{3}$. The triangle has the area $\sqrt{3}/2$, and the circulation is $\sqrt{3} \cdot \sqrt{3}/2 = 3/2$.
3. With $\mathbf{r}(t) = (1 - t, \ t, \ 0)$ we get $\mathbf{F} = (0, \ 1 - t, \ t)$ and $\mathbf{r}' = (-1, 1, 0)$, so the integral is $\int_0^1 (1 - t) \, dt = 1/2$. The map $(x, y, z) \mapsto (z, x, y)$ takes $\mathbf{e}_1$ to $\mathbf{e}_2$, $\mathbf{e}_2$ to $\mathbf{e}_3$ and $\mathbf{e}_3$ to $\mathbf{e}_1$, and $\mathbf{F}$ is unchanged by it. So the three sides give the same integral, and the total is $3/2$.
:::

::: solution exr:sg-orientation
1. At $(1, 0, 0)$ the outward normal is $\mathbf{e}_1$ and the surface lies below, so $\mathbf{e}_1 \times \mathbf{v} = -\mathbf{e}_3$ and $\mathbf{v} = -\mathbf{e}_2$. The circle runs clockwise.
2. At $(1, 0, 0)$ the vector $-\mathbf{e}_3 \times \mathbf{v}$ must point to the centre, $-\mathbf{e}_1$. This gives $\mathbf{v} = -\mathbf{e}_2$, and the circle runs clockwise.
3. The outer circle runs counterclockwise and the inner circle clockwise, as for a region with a hole in Chapter 13.
4. The normal points up, and the edge is the circle $x^2 + y^2 = 1$ at the height 1. It runs counterclockwise.
:::

::: solution exr:sg-inverse-square
1. The origin is not in the ball, so $\mathbf{E}$ is of class $C^1$ near the ball and has the divergence 0 there. The flux is 0 by @thm:gauss-general.
2. The cube contains the origin. By @prop:sg-gauss-law with one charge $q = 1$, the flux is $4\pi$. The six faces get equal parts by symmetry, so each face gets $2\pi/3$.
3. On the face $z = 1$ the normal is $\mathbf{e}_3$ and $\mathbf{E} \cdot \mathbf{n} = (x^2 + y^2 + 1)^{-3/2}$. So $\int_{-1}^{1} \int_{-1}^{1} (x^2 + y^2 + 1)^{-3/2} \, dx \, dy = 2\pi/3$, by part 2.
4. The ellipsoid contains the origin, so the flux is $4\pi$, as in part 2.
:::

::: solution exr:sg-hemisphere
1. $(0, 0, 1) \cdot \sin\varphi \, \mathbf{r} = \sin\varphi \cos\varphi$, and $\int_0^{2\pi} \int_0^{\pi/2} \sin\varphi \cos\varphi \, d\varphi \, d\theta = 2\pi \cdot \frac{1}{2} = \pi$.
2. On the circle $\mathbf{r}(t) = (\cos t, \sin t, 0)$, so $\mathbf{F} = (0, \cos t, \cos t \sin t)$ and $\mathbf{r}' = (-\sin t, \cos t, 0)$. The integral is $\int_0^{2\pi} \cos^2 t \, dt = \pi$.
3. On the lower half $\varphi$ runs from $\pi/2$ to $\pi$, and $\int_{\pi/2}^{\pi} \sin\varphi \cos\varphi \, d\varphi = -1/2$. The flux is $-\pi$. The two halves make up the unit sphere, a closed surface, so the sum is 0 by @eq:sg-closed-curl. Another view: the induced orientations of the equator from the two halves are opposite, so the two line integrals cancel.
:::

::: solution exr:sg-product-rules
1. By the product rule, $\partial_i(f F_i) = (\partial_i f) F_i + f \partial_i F_i$. Add over $i$ to get the first rule. The first component of $\operatorname{curl}(f\mathbf{F})$ is
$$ \partial_y(f F_3) - \partial_z(f F_2) = (f_y F_3 - f_z F_2) + f(\partial_y F_3 - \partial_z F_2) , $$
which is the first component of $\nabla f \times \mathbf{F} + f \operatorname{curl} \mathbf{F}$. The other components follow in the same way.
2. With $f = \rho^{-3}$ we have $\nabla f = -3\rho^{-4} \, \mathbf{x}/\rho = -3\rho^{-5} \mathbf{x}$, and $\operatorname{div} \mathbf{x} = 3$. So $\operatorname{div}(\rho^{-3} \mathbf{x}) = -3\rho^{-5} \rho^2 + 3\rho^{-3} = 0$.
3. Apply the first rule to $\mathbf{F} = \nabla g$, and use $\operatorname{div} \nabla g = \Delta g$.
:::

::: solution exr:sg-volume-flux
1. $\mathbf{r}_\varphi = (a \cos\varphi \cos\theta, \ b \cos\varphi \sin\theta, \ -c \sin\varphi)$ and $\mathbf{r}_\theta = (-a \sin\varphi \sin\theta, \ b \sin\varphi \cos\theta, \ 0)$. Their cross product is $(bc \sin^2\varphi \cos\theta, \ ac \sin^2\varphi \sin\theta, \ ab \sin\varphi \cos\varphi)$, which points out of $E$. The dot product with $\mathbf{r}$ is $abc \sin^3\varphi + abc \sin\varphi \cos^2\varphi = abc \sin\varphi$. So $\operatorname{vol}(E) = \frac{1}{3} \int_0^{2\pi} \int_0^\pi abc \sin\varphi \, d\varphi \, d\theta = \frac{4}{3} \pi abc$.
2. The curved side is the image of $\mathbf{r}(s, \theta) = (s \cos\theta, \ s \sin\theta, \ s)$, and $\mathbf{x} = s \, \mathbf{r}_s$ is tangent to it. So $\mathbf{x} \cdot \mathbf{n} = 0$ there. On the top disc $\mathbf{n} = \mathbf{e}_3$ and $\mathbf{x} \cdot \mathbf{n} = h$, and the disc has the area $\pi h^2$. The volume is $\frac{1}{3} h \cdot \pi h^2 = \pi h^3/3$.
:::

::: solution exr:sg-box-compute
1. The flux side gives 48 for each $m$. On the faces where $x$ is constant the integrand is $F_1 = x^3$, a constant, and the same holds for the other faces, so the midpoint rule on the faces has no error. The divergence $3x^2 + 3y^2 + 2z$ is not constant, and the midpoint rule integrates $x^2$ over a cell of width $h$ with the error $h^3/12$. Added over the box this gives the value $48 - 7.5/m^2$: 47.7, 47.925, 47.98125 and 47.9953125. The error falls by a factor 4 when $m$ doubles.
2. Both sides tend to $3(1 - \cos 1.5) - (e - e^{-1})(2 \sin 2 - \sin 3.5 - \sin 0.5) \approx -1.18428$. The integral of the divergence gives about $-1.15778$, $-1.17763$, $-1.18262$ and $-1.18386$, and the flux side has errors of the same size. Both errors fall like $1/m^2$.
3. The flux side tends to $4\pi \approx 12.566$, but the integral of the divergence is close to 0, since the divergence is 0 at each midpoint. The field is not of class $C^1$ at the origin, so @thm:gauss-box does not apply. All the flux comes from the point charge at the origin, which no midpoint sees.
:::

## Hints

::: hint exr:sg-stokes-graph
1. Put $\mathbf{r}(t) = (x(t), y(t), f(x(t), y(t)))$ into the line integral; then $z' = f_x x' + f_y y'$.
2. Let $p(x, y) = P + R_3 f_x$ and $q(x, y) = Q + R_3 f_y$. Then $q_x = Q_x + Q_z f_x + (R_{3,x} + R_{3,z} f_x) f_y + R_3 f_{yx}$, and $p_y$ is the same with $x$ and $y$ exchanged. Schwarz's theorem (@thm:schwarz) removes $R_3 f_{xy}$.
3. You should get $q_x - p_y = -(R_{3,y} - Q_z) f_x - (P_z - R_{3,x}) f_y + (Q_x - P_y)$, which is $\operatorname{curl} \mathbf{F} \cdot (-f_x, -f_y, 1)$.
:::

::: hint exr:sg-gauss-graphs
1. The normal of the side wall is $(\gamma_2', -\gamma_1', 0)$ or its negative, and so its third component is 0.
2. The proof of @thm:gauss-elementary for the third component uses only the description in the direction $z$. Write it out with the side wall of part 1.
3. $D$ is the unit disc. Both sides equal $\pi$: the volume is $\iint_D (2 - 2r^2) \, dA = \pi$, the top gives $\iint_D (2 - r^2) \, dA = 3\pi/2$ and the bottom gives $-\iint_D r^2 \, dA = -\pi/2$.
:::

::: hint exr:sg-green-identities
1. Apply @thm:gauss-general to $f \nabla g$, and use part 3 of @exr:sg-product-rules.
2. Exchange $f$ and $g$ in part 1 and subtract.
3. Use part 1 with $g = f$. Then $\iiint_E \lVert \nabla f \rVert^2 \, dV = 0$, so $\nabla f = \mathbf{0}$ on $E$, and $f$ is constant on the connected set $E$. For two harmonic functions apply this to their difference.
:::

::: hint exr:sg-wire
1. This is the angle field of Chapter 13 (@eq:green-angle-field) with a third component 0.
2. Take $\mathbf{r}(s, t) = \big( (1 + s(1 + \cos 3t)) \cos t, \ (1 + s(1 + \cos 3t)) \sin t, \ s \sin 3t \big)$. Its distance from the $z$-axis is at least 1.
3. The curl is $\mathbf{0}$ near the image, so the flux is 0. The sides $t = 0$ and $t = 2\pi$ of the rectangle map to the same curve, run in opposite directions. The side $s = 1$ gives the circulation around $C$, and the side $s = 0$ gives minus the circulation around the circle.
:::

::: hint exr:sg-gauss-lean
Take `f x = ![F₁ x, F₂ x, F₃ x]` with `f' x = fderiv ℝ f x` and the bad set `s = ∅`. Then `∑ i, f' x (e i) i` is the divergence. The continuity hypothesis follows from `ContDiff.continuous`, the derivative hypothesis from `ContDiff.differentiable` and `DifferentiableAt.hasFDerivAt`, and the integrability from `ContinuousOn.integrableOn_Icc`.
:::

::: hint exr:sg-gauss-charge
1. For a fixed $\mathbf{y} \in B$ the inner flux of $(\mathbf{x} - \mathbf{y})/\lVert \mathbf{x} - \mathbf{y} \rVert^3$ out of $\partial W$ is $4\pi$ by @prop:sg-gauss-law. The integrand is continuous on the compact set $\partial W \times B$, so the order of the integrals can be exchanged.
2. Substitute $\mathbf{y} = T\mathbf{z}$ in the integral for $\mathbf{E}(T\mathbf{x})$, with $\lvert \det T \rvert = 1$ and $\rho(T\mathbf{z}) = \rho(\mathbf{z})$. Then use the rotations that fix $\mathbf{x}$: the vector $\mathbf{E}(\mathbf{x})$ is fixed by all of them, so it lies on the line through $\mathbf{x}$.
3. The flux out of the sphere of radius $r$ is $4\pi r^2 g(r)$. Part 1 gives $4\pi q$, so $g(r) = q/r^2$.
:::
