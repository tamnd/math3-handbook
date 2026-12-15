---
title: Solutions
---

## Check yourself

::: answer chk:surf-parametrized
1. $\mathbf{r}(x, y) = (x, \ y, \ 1 - x - y)$ on the triangle $x \ge 0$, $y \ge 0$, $x + y \le 1$.
2. The profile is $g(t) = t$ and $h(t) = t^2$ for $0 \le t \le 2$, so $\mathbf{r}(t, \theta) = (t \cos\theta, \ t \sin\theta, \ t^2)$ on $[0, 2] \times [0, 2\pi]$.
:::

::: answer chk:surf-normal
1. $\mathbf{r}_u = (1, 0, 2u)$ and $\mathbf{r}_v = (0, 1, -2v)$, so $\mathbf{N} = (-2u, 2v, 1)$, which is $(-2, 2, 1)$ at $(1, 1)$. The point is $(1, 1, 0)$, and the tangent plane is $-2(x - 1) + 2(y - 1) + z = 0$, that is, $z = 2x - 2y$.
2. $\mathbf{r}_\theta = (-a \sin\theta, a \cos\theta, 0)$ and $\mathbf{r}_z = (0, 0, 1)$ give $\mathbf{N} = (a \cos\theta, a \sin\theta, 0)$. It is the position vector of the point without its $z$-coordinate, so it points out of the cylinder.
:::

::: answer chk:surf-area
1. The plane is the graph of $1 - x - y$, with $\sqrt{1 + 1 + 1} = \sqrt{3}$. The triangle under it has the area $1/2$, so the area is $\sqrt{3}/2$.
2. $A(4, 1) = 8 \sin(\pi/4) \sqrt{1 + (1 - \cos(\pi/4))^2} \approx 5.6569 \cdot 1.0420 \approx 5.8945$. This is smaller than $2\pi \approx 6.2832$. A coarse lantern is smaller than the cylinder, as an inscribed polygon is shorter than a circle.
:::

::: answer chk:surf-integral
1. By symmetry $\iint_S x^2 \, dS = \iint_S y^2 \, dS = 4\pi a^4/3$, so the integral is $8\pi a^4/3$.
2. On the side, $dS = d\theta \, dz$ and $\int_0^{2\pi} \int_0^2 z \, dz \, d\theta = 4\pi$. The top disc has $z = 2$ and the area $\pi$, so it gives $2\pi$. The bottom disc has $z = 0$. The total is $6\pi$.
:::

::: answer chk:surf-flux
1. On the sphere $\mathbf{F} \cdot \mathbf{n} = z \cdot z/a$, so the flux is $\frac{1}{a} \iint_S z^2 \, dS = \frac{1}{a} \cdot \frac{4\pi a^4}{3} = \frac{4\pi a^3}{3}$.
2. $\mathbf{F} \cdot \mathbf{x} = yx - xy = 0$, so $\mathbf{F}$ is tangent to the sphere at each point and the flux is 0. The field turns around the $z$-axis, and no fluid crosses the sphere.
:::

::: answer chk:surf-reparametrization
1. $\tilde{\mathbf{r}}(r, \theta) = (r\cos\theta, \ r\sin\theta, \ r^2)$, so $\tilde{\mathbf{r}}_r = (\cos\theta, \sin\theta, 2r)$ and $\tilde{\mathbf{r}}_\theta = (-r\sin\theta, r\cos\theta, 0)$. Their cross product is $(-2r^2 \cos\theta, \ -2r^2 \sin\theta, \ r)$. The graph patch has $\mathbf{N} = (-2x, -2y, 1)$, which at $(r\cos\theta, r\sin\theta)$ is $(-2r\cos\theta, -2r\sin\theta, 1)$. The product with $\det D\boldsymbol{\phi} = r$ is the same vector.
2. The third coordinate $r$ is positive for $r > 0$, so $\tilde{\mathbf{r}}$ induces the upward orientation.
:::

## Exercises

::: solution exr:surf-normal-compute
1. $\mathbf{r}_u = (1, 0, 2)$ and $\mathbf{r}_v = (0, 1, 3)$, so $\mathbf{N} = (-2, -3, 1)$ and $\lVert \mathbf{N} \rVert = \sqrt{14}$. The plane is the graph of $2x + 3y$, and the result agrees with @eq:surf-graph-normal.
2. $\mathbf{r}_u = (\cos v, \sin v, 2u)$ and $\mathbf{r}_v = (-u \sin v, u \cos v, 0)$, so $\mathbf{N} = (-2u^2 \cos v, \ -2u^2 \sin v, \ u)$ and $\lVert \mathbf{N} \rVert = |u| \sqrt{1 + 4u^2}$.
3. $\mathbf{r}_u = (\cos v, \sin v, 0)$ and $\mathbf{r}_v = (-u \sin v, u \cos v, 1)$, so $\mathbf{N} = (\sin v, \ -\cos v, \ u)$ and $\lVert \mathbf{N} \rVert = \sqrt{1 + u^2}$.
:::

::: solution exr:surf-cone-area
1. By @ex:surf-revolution-normal, $\lVert \mathbf{N} \rVert = \sqrt{2} \, s$, so the area is $\int_0^{2\pi} \int_0^h \sqrt{2} \, s \, ds \, d\theta = \sqrt{2} \pi h^2$.
2. The sector has the radius $\ell$ and the arc length $2\pi\rho$, the length of the base circle. A sector of a disc has the area $\tfrac{1}{2}$ times its radius times its arc length, so the area is $\pi\rho\ell$. For the cone of part 1, $\rho = h$ and $\ell = \sqrt{2} h$, which gives $\sqrt{2}\pi h^2$ again.
3. The profile $g(t) = a \sin t$, $h(t) = a \cos t$ has $\sqrt{g'^2 + h'^2} = a$, so the area is $2\pi \int_0^\pi a \sin t \cdot a \, dt = 4\pi a^2$.
:::

::: solution exr:surf-graph-area
1. $\sqrt{1 + 4 + 4} = 3$, and the square has the area 1, so the area is 3.
2. $\sqrt{1 + y^2 + x^2}$, and in polar coordinates $\int_0^{2\pi} \int_0^1 \sqrt{1 + r^2} \, r \, dr \, d\theta = 2\pi \cdot \tfrac{1}{3} \big( 2^{3/2} - 1 \big) = \tfrac{2\pi}{3} \big( 2\sqrt{2} - 1 \big) \approx 3.829$.
3. $f_x = \sqrt{x}$ and $f_y = \sqrt{y}$, so the area is $\int_0^1 \int_0^1 \sqrt{1 + x + y} \, dx \, dy$. The inner integral is $\tfrac{2}{3} \big( (2 + y)^{3/2} - (1 + y)^{3/2} \big)$, and the outer integral gives
$$ \tfrac{2}{3} \cdot \tfrac{2}{5} \Big( \big( 3^{5/2} - 2^{5/2} \big) - \big( 2^{5/2} - 1 \big) \Big) = \tfrac{4}{15} \big( 9\sqrt{3} - 8\sqrt{2} + 1 \big) \approx 1.4066 . $$
:::

::: solution exr:surf-regular
1. $\mathbf{r}_u = (1, 1, v)$ and $\mathbf{r}_v = (1, -1, u)$ give $\mathbf{N} = (u + v, \ v - u, \ -2)$, which is never $\mathbf{0}$. The first two coordinates $u + v$ and $u - v$ determine $u$ and $v$, so the map is one to one. It is a regular surface patch.
2. $\mathbf{N} = (\cos u, \sin u, 0) \ne \mathbf{0}$, but the map is not one to one inside the domain: $\mathbf{r}(\pi/2, 1/2) = \mathbf{r}(5\pi/2, 1/2)$. It covers the cylinder twice.
3. $\mathbf{r}_u = (2u, 0, 0)$ and $\mathbf{r}_v = (0, 1, 0)$ give $\mathbf{N} = (0, 0, 2u)$, which is $\mathbf{0}$ on the segment $u = 0$ inside the domain. The map is not one to one either, since $\mathbf{r}(u, v) = \mathbf{r}(-u, v)$.
:::

::: solution exr:surf-torus-area
By @ex:surf-torus-normal the outer half has the area
$$ \int_0^{2\pi} \int_{-\pi/2}^{\pi/2} a (R + a \cos v) \, dv \, du = 2\pi a (\pi R + 2a) , $$
and the inner half has the area $2\pi a (\pi R - 2a)$, since $\int_{\pi/2}^{3\pi/2} \cos v \, dv = -2$. The outer half is larger by $8\pi a^2$. Its points are farther from the axis, so the circles around the axis through them are longer. The sum is $4\pi^2 a R$.
:::

::: solution exr:surf-radial-flux
1. On the sphere, $\mathbf{F} \cdot \mathbf{n} = (\mathbf{x}/a^p) \cdot (\mathbf{x}/a) = a^{1 - p}$, so the flux is $a^{1 - p} \cdot 4\pi a^2 = 4\pi a^{3 - p}$. It does not depend on $a$ exactly when $p = 3$, the inverse square field of @ex:surf-inverse-square.
2. On the side $\mathbf{n} = (x, y, 0)/a$ and $\mathbf{F} \cdot \mathbf{n} = a$, so the side gives $a \cdot 2\pi a h = 2\pi a^2 h$. On the top $\mathbf{n} = \mathbf{e}_3$ and $\mathbf{F} \cdot \mathbf{n} = h$, which gives $\pi a^2 h$. On the bottom $\mathbf{n} = -\mathbf{e}_3$ and $\mathbf{F} \cdot \mathbf{n} = -z = 0$. The total is $3\pi a^2 h$, three times the volume, as for the cube of @ex:surf-cube-flux.
:::

::: solution exr:surf-integral-practice
1. $x^2 + y^2 = a^2 \sin^2\varphi$, so the integral is $\int_0^{2\pi} \int_0^\pi a^2 \sin^2\varphi \cdot a^2 \sin\varphi \, d\varphi \, d\theta = 2\pi a^4 \cdot \tfrac{4}{3} = \tfrac{8\pi a^4}{3}$, as in @chk:surf-integral.
2. With the patch of @ex:surf-cylinder-cone, $z = s$ and $dS = \sqrt{2} \, s \, ds \, d\theta$, so the integral is $2\pi \sqrt{2} \int_0^1 s^2 \, ds = \tfrac{2\sqrt{2}\pi}{3}$.
3. $\sqrt{x^2 + y^2} = u$ and $dS = \sqrt{1 + u^2} \, du \, dv$, so the integral is $2\pi \int_0^1 u \sqrt{1 + u^2} \, du = \tfrac{2\pi}{3} \big( 2\sqrt{2} - 1 \big)$.
:::

::: solution exr:surf-flux-graph
1. Here $f_x = -2x$ and $f_y = -2y$, so $-P f_x - Q f_y + R = 2x^2 + 2y^2 + (1 - x^2 - y^2) = 1 + x^2 + y^2$. Over the unit disc, $\int_0^{2\pi} \int_0^1 (1 + r^2) \, r \, dr \, d\theta = 2\pi \big( \tfrac{1}{2} + \tfrac{1}{4} \big) = \tfrac{3\pi}{2}$.
2. On the disc $\mathbf{n} = -\mathbf{e}_3$ and $\mathbf{F} \cdot \mathbf{n} = -z = 0$, so the flux is 0.
3. The total outward flux is $3\pi/2$, three times the volume $\pi/2$ of the solid.
:::

::: solution exr:surf-helicoid-area
By @exr:surf-normal-compute, $\lVert \mathbf{N} \rVert = \sqrt{1 + u^2}$, so the area is
$$ 2\pi \int_0^1 \sqrt{1 + u^2} \, du = \pi \big( \sqrt{2} + \ln(1 + \sqrt{2}) \big) \approx 7.2118 . $$
:::

::: solution exr:surf-area-compute
1. The test of `Area` prints the errors $2.09 \cdot 10^{-1}$, $5.18 \cdot 10^{-2}$, $1.29 \cdot 10^{-2}$ and $3.23 \cdot 10^{-3}$ for $m = 10, 20, 40, 80$. Each doubling of $m$ divides the error by about 4, so the error is close to $21/m^2$.
2. The function $\sqrt{1 + \cos^2 x \sin^2 y + \sin^2 x \cos^2 y}$ on $[0, \pi]^2$ gives the area $12.045$, to three decimal places, with a few hundred cells on each side. The square has the area $\pi^2 \approx 9.870$.
:::

::: hint exr:surf-schwarz-lantern
1. Use $\sqrt{1 + k^2} \ge k$. For $n = m^3$, write $1 - \cos(\pi/m) = 2 \sin^2(\pi/(2m))$. Then $m^2 (1 - \cos(\pi/m)) \to \pi^2/2$, so $n (1 - \cos(\pi/m))$ is close to $\pi^2 m/2$, which tends to $\infty$, while $2m \sin(\pi/m) \to 2\pi$.
2. $n_m / m^2 \to c$, so $n_m (1 - \cos(\pi/m)) \to c \pi^2/2$. The function $c \mapsto 2\pi\sqrt{1 + c^2\pi^4/4}$ is continuous and increasing on $[0, \infty)$, with the value $2\pi$ at $c = 0$, and it tends to $\infty$. For the value $2\pi$ itself, take $n = m$.
3. In the proof of @prop:schwarz-lantern the base has the horizontal direction $\mathbf{t}$ and the height vector is $(1 - \cos(\pi/m)) \mathbf{e} + \tfrac{1}{n} \mathbf{e}_3$, where $\mathbf{e}$ is the horizontal unit vector from the axis to the midpoint of the base. The normal of the face is a multiple of $\tfrac{1}{n} \mathbf{e} - (1 - \cos(\pi/m)) \mathbf{e}_3$, and the normal of the cylinder there is $\mathbf{e}$. So $\cos\alpha_m = 1 / \sqrt{1 + n^2 (1 - \cos(\pi/m))^2}$, which tends to 0 for $n = m^3$.
:::

::: hint exr:surf-pappus
1. By @eq:surf-revolution-area the area is $2\pi \int_c^d g \sqrt{g'^2 + h'^2} \, dt = 2\pi \ell \bar{g}$.
2. The circle of radius $a$ around $(R, 0)$ has the length $2\pi a$, and by symmetry its centre is at the distance $\bar{g} = R$ from the axis. The area is $2\pi R \cdot 2\pi a$.
3. The profile is a segment of length $\ell$ whose midpoint has the distance $(\rho_1 + \rho_2)/2$ from the axis. The area is $\pi (\rho_1 + \rho_2) \ell$.
:::

::: hint exr:surf-level-set-normal
1. By the chain rule, the derivative of $G(x, y, f(x, y))$ in $x$ is $G_x + G_z f_x = 0$.
2. By part 1, $(-f_x, -f_y, 1) = (G_x, G_y, G_z)/G_z$. Its length is $\lVert \nabla G \rVert / |G_z|$, and @prop:graph-surface-area gives the area element.
3. $\nabla G = 2(x, y, z)$ has the length $2a$, and $G_z = 2z$. So $dS = (a/z) \, dx \, dy = a / \sqrt{a^2 - x^2 - y^2} \, dx \, dy$ on the upper half, as in @ex:surf-hemisphere-graph.
:::

::: hint exr:surf-full-twist
1. $\cos 2\pi = 1$ and $\sin 2\pi = 0$.
2. At $v = 0$, $\mathbf{r}_u = (-2\sin u, 2\cos u, 0)$ and $\mathbf{r}_v = (\cos^2 u, \ \cos u \sin u, \ \sin u)$. Then $\mathbf{N}(u, 0) = 2 \big( \sin u \cos u, \ \sin^2 u, \ -\cos u \big)$, which is $(0, 0, -2)$ for $u = 0$ and for $u = 2\pi$.
3. The formula for $\mathbf{r}$ has the period $2\pi$ in $u$, and so have its partial derivatives. So $\mathbf{N}(2\pi, v) = \mathbf{N}(0, v)$, and the two parameter points of the seam give the same unit normal. In the proof of @prop:mobius-not-orientable the step $\mathbf{N}(2\pi, 0) = -\mathbf{N}(0, 0)$ fails.
:::

::: hint exr:surf-cross-lean
For part 1, `cross_anticomm u v` says `-(u ⨯₃ v) = v ⨯₃ u`; use its symmetric form. `dot_self_cross` gives the second statement as it stands. For part 2, `cross_dot_cross u v u v` gives $(\mathbf{u} \cdot \mathbf{u})(\mathbf{v} \cdot \mathbf{v}) - (\mathbf{u} \cdot \mathbf{v})(\mathbf{v} \cdot \mathbf{u})$; rewrite $\mathbf{v} \cdot \mathbf{u}$ with `dotProduct_comm` and finish with `ring`. Part 3 is `crossProduct_ne_zero_iff_linearIndependent` over the field `ℝ`, where the two vectors form the family `![u, v]`.
:::

::: hint exr:surf-hat-box
Parametrize the sphere without its poles by the angle $\theta$ and the height $z$: $\mathbf{r}(\theta, z) = \big( \sqrt{a^2 - z^2} \cos\theta, \ \sqrt{a^2 - z^2} \sin\theta, \ z \big)$ for $-a < z < a$. This is a surface of revolution with $g(z) = \sqrt{a^2 - z^2}$ and $h(z) = z$. By @eq:surf-revolution-normal, $\lVert \mathbf{N} \rVert = g \sqrt{g'^2 + 1} = a$. The cylinder has the patch $(a\cos\theta, a\sin\theta, z)$ with $\lVert \mathbf{N} \rVert = a$ too, and $T$ maps the point with the parameters $(\theta, z)$ on the sphere to the point with the same parameters on $Z$. So a region of the sphere with the parameter set $E$ and its image both have the area $\iint_E a \, dA$. For the zone, $E = [0, 2\pi] \times [c, d]$. When $c = -a$ or $d = a$, the patch is not of class $C^1$ at the poles, and you take a limit as in @ex:surf-hemisphere-graph.
:::
