---
title: Surface area
---

Let $\mathbf{r}$ be a regular surface patch on $D$, and cut $D$ into small rectangles of the sides $\Delta u$ and $\Delta v$. Near a corner $(u_0, v_0)$ the map is close to its linear approximation,
$$ \mathbf{r}(u_0 + s, \ v_0 + t) \approx \mathbf{r}(u_0, v_0) + s \, \mathbf{r}_u(u_0, v_0) + t \, \mathbf{r}_v(u_0, v_0) . $$
This affine map sends the rectangle $[u_0, u_0 + \Delta u] \times [v_0, v_0 + \Delta v]$ to the parallelogram on the vectors $\Delta u \, \mathbf{r}_u$ and $\Delta v \, \mathbf{r}_v$. By @prop:cross-orthogonal its area is
$$ \lVert \Delta u \, \mathbf{r}_u \times \Delta v \, \mathbf{r}_v \rVert = \lVert \mathbf{N}(u_0, v_0) \rVert \, \Delta u \, \Delta v . $$
So the image of the small rectangle has an area close to $\lVert \mathbf{N} \rVert \, \Delta u \, \Delta v$, as @fig:surf-area-element shows. The sum of these numbers is a Riemann sum of the integral of $\lVert \mathbf{N} \rVert$ over $D$, and we take this integral as the definition of the area.

::: definition def:surface-area (Surface area)
Let $\mathbf{r}$ be a regular surface patch with the parameter domain $D$, and let $S = \mathbf{r}(D)$. The **surface area** of $S$ is
$$ \operatorname{area}(S) = \iint_D \lVert \mathbf{r}_u \times \mathbf{r}_v \rVert \, dA . $$ {#eq:surf-area}
We write $dS = \lVert \mathbf{r}_u \times \mathbf{r}_v \rVert \, du \, dv$ for the [area element]{.idx}. The area of a surface made of finitely many patches whose images meet only along their edges is the sum of the areas of the patches.
:::

::: lean def:surface-area
:::

The integrand is continuous on the closed and bounded region $D$, so the integral exists by Chapter 10. In @sec:surf-reparametrization we prove that the area does not depend on the regular patch that we use for $S$. For a flat patch $\mathbf{r}(u, v) = (u, v, 0)$ we get $\mathbf{N} = (0, 0, 1)$ and the area of $D$, as it must be.

## Spheres and graphs

::: proposition prop:sphere-area (Area of the sphere)
The sphere of radius $a$ has the area $4\pi a^2$.
:::

::: proof
By @ex:surf-sphere-normal, the patch of @ex:surf-sphere has $\lVert \mathbf{N} \rVert = a^2 \sin\varphi$, which is not negative for $0 \le \varphi \le \pi$. By Fubini's theorem,
$$ \operatorname{area} = \int_0^{2\pi} \int_0^\pi a^2 \sin\varphi \, d\varphi \, d\theta = 2\pi a^2 \big[ -\cos\varphi \big]_0^\pi = 4\pi a^2 . $$
:::

::: lean prop:sphere-area
:::

The same computation over $0 \le \varphi \le \varphi_0$ gives the area of a polar cap, $2\pi a^2 (1 - \cos\varphi_0)$. The cap reaches down to the height $a \cos\varphi_0$, so its area is $2\pi a$ times its height $a - a\cos\varphi_0$. Archimedes knew this: a zone of a sphere between two parallel planes has the area $2\pi a$ times the distance of the planes. @exr:surf-hat-box asks you to prove it.

::: proposition prop:graph-surface-area (Area of a graph)
Let $f$ be of class $C^1$ on an open set that contains the region $D$. The graph of $f$ over $D$ has the area
$$ \iint_D \sqrt{1 + f_x^2 + f_y^2} \, dA . $$
:::

::: proof
By @eq:surf-graph-normal the graph has $\mathbf{N} = (-f_x, -f_y, 1)$, whose length is $\sqrt{f_x^2 + f_y^2 + 1}$.
:::

::: lean prop:graph-surface-area
:::

The factor $\sqrt{1 + f_x^2 + f_y^2}$ is at least 1, and it is 1 where the tangent plane is horizontal. It is $1 / \cos\alpha$, where $\alpha$ is the angle between the normal $\mathbf{N}$ and the $z$-axis, since $\mathbf{N} \cdot \mathbf{e}_3 = 1$. A small piece of a tilted plane is larger than its shadow on the $xy$-plane by this factor.

::: example ex:surf-paraboloid-area (A paraboloid)
The paraboloid $z = x^2 + y^2$ over the unit disc has $f_x = 2x$ and $f_y = 2y$, so its area is $\iint \sqrt{1 + 4x^2 + 4y^2} \, dA$. In polar coordinates (@thm:polar-integral),
$$ \int_0^{2\pi} \int_0^1 \sqrt{1 + 4r^2} \, r \, dr \, d\theta = 2\pi \Big[ \tfrac{1}{12} (1 + 4r^2)^{3/2} \Big]_0^1 = \frac{\pi}{6} \big( 5\sqrt{5} - 1 \big) \approx 5.3304 . $$
The disc under it has the area $\pi \approx 3.1416$.
:::

::: example ex:surf-torus-area (The torus)
By @ex:surf-torus-normal, the torus has $\lVert \mathbf{N} \rVert = a(R + a \cos v)$. Its area is
$$ \int_0^{2\pi} \int_0^{2\pi} a (R + a \cos v) \, du \, dv = 2\pi \cdot a \cdot 2\pi R = 4\pi^2 a R , $$
since $\int_0^{2\pi} \cos v \, dv = 0$. This is the length $2\pi a$ of the small circle times the length $2\pi R$ of the circle of its centre. @exr:surf-pappus explains why.
:::

For a surface of revolution, @eq:surf-revolution-normal gives the area
$$ 2\pi \int_c^d g(t) \sqrt{g'(t)^2 + h'(t)^2} \, dt . $$ {#eq:surf-revolution-area}
The factor $\sqrt{g'^2 + h'^2} \, dt$ is the element of arc length of the profile curve, and $2\pi g(t)$ is the length of the circle that a point at the distance $g(t)$ from the axis describes.

## Area by quadrature

Most area integrals have no closed form. The function `Area` of the examples approximates @eq:surf-area on a rectangle $[a, b] \times [c, d]$ by the midpoint rule with $m \times n$ cells. It computes $\mathbf{r}_u$ and $\mathbf{r}_v$ by central differences with a small step $h$, so it needs only the map $\mathbf{r}$:

```go file=examples/N2/surfacearea/surfacearea.go region=area
du, dv := (b-a)/float64(m), (d-c)/float64(n)
sum := 0.0
for i := 0; i < m; i++ {
    u := a + (float64(i)+0.5)*du
    for j := 0; j < n; j++ {
        v := c + (float64(j)+0.5)*dv
        ru := sub(r(u+h, v), r(u-h, v)) // 2h times r_u
        rv := sub(r(u, v+h), r(u, v-h)) // 2h times r_v
        sum += norm(cross(ru, rv)) / (4 * h * h)
    }
}
return sum * du * dv
```

Its test applies it to the unit sphere, to the torus with $R = 2$ and $a = 1$, whose area is $8\pi^2$, and to the ellipsoid $x^2/4 + y^2/4 + z^2 = 1$, whose area has a closed form with a logarithm. It prints the number $m = n$ of cells on each side and the errors:

```text
     m       sphere        torus    ellipsoid
    10     5.18e-02    -5.00e-09     2.09e-01
    20     1.29e-02    -4.31e-09     5.18e-02
    40     3.23e-03    -4.62e-09     1.29e-02
    80     8.07e-04    -4.67e-09     3.23e-03
```

For the sphere and the ellipsoid the error falls by a factor of about 4 when $m$ doubles, as for the midpoint rule in one variable. For the torus the error is tiny for each $m$. Its integrand $a(R + a\cos v)$ is periodic in both parameters, and the midpoint rule integrates $\cos v$ over a whole period without error. What remains is the error of the central differences.

## The Schwarz lantern

In Chapter 3 we defined the length of a curve as the least upper bound of the lengths of inscribed polygons (@def:arc-length). The same idea for surfaces fails. Inscribed polyhedra with smaller and smaller faces can have areas that do not approach the area of the surface, and even areas that grow without bound.

Take the cylinder of radius 1 and height 1 around the $z$-axis. Fix two whole numbers $m \ge 2$ and $n \ge 1$. On the $n + 1$ circles of the cylinder at the heights $k/n$ for $k = 0, \dots, n$ mark $m$ equally spaced points, and turn the points on every second circle by the angle $\pi/m$. Each marked point and the two nearest marked points on the next circle form a triangle, and so does each marked point with the two nearest points on the circle before. These $2mn$ triangles form a polyhedron inscribed in the cylinder, the **Schwarz lantern** $L(m, n)$. @fig:surf-schwarz-lantern shows three of them.

::: figure fig:surf-schwarz-lantern {fig=n2-schwarz-lantern width=0.95}
Three Schwarz lanterns inscribed in the cylinder of radius 1 and height 1, each with $m = 8$ points on each circle. (a) $L(8, 1)$ has the area $6.14$. (b) $L(8, 4)$ has the area $6.40$. (c) $L(8, 16)$ has the area $9.65$. The cylinder has the area $2\pi \approx 6.28$. As the circles come closer, the triangles fold like an accordion and their area grows.
:::

::: proposition prop:schwarz-lantern (Area of the Schwarz lantern)
The Schwarz lantern $L(m, n)$ has the area
$$ A(m, n) = 2m \sin\frac{\pi}{m} \sqrt{1 + n^2 \Big( 1 - \cos\frac{\pi}{m} \Big)^2} . $$
:::

::: proof
All the triangles are congruent, so we compute one. Take the base from $(1, 0, 0)$ to $(\cos(2\pi/m), \sin(2\pi/m), 0)$ on the bottom circle. It has the length $2\sin(\pi/m)$, and its midpoint $\mathbf{q}$ lies at the distance $\cos(\pi/m)$ from the axis in the direction of the angle $\pi/m$. The third corner $\mathbf{c}$ lies on the next circle at the angle $\pi/m$, at the distance 1 from the axis and the height $1/n$. The vector $\mathbf{c} - \mathbf{q}$ has the horizontal part $1 - \cos(\pi/m)$ along the direction of the angle $\pi/m$ and the vertical part $1/n$, so it is orthogonal to the base. The height of the triangle is therefore
$$ \lVert \mathbf{c} - \mathbf{q} \rVert = \sqrt{\frac{1}{n^2} + \Big( 1 - \cos\frac{\pi}{m} \Big)^2} . $$
The area of the $2mn$ triangles is $2mn \cdot \tfrac{1}{2} \cdot 2\sin(\pi/m)$ times this height, which is the formula.
:::

::: lean prop:schwarz-lantern
:::

The factor $2m \sin(\pi/m)$ tends to $2\pi$ as $m \to \infty$. The factor under the root depends on how fast $n$ grows with $m$. By the Taylor series of the cosine, $1 - \cos(\pi/m)$ is close to $\pi^2 / (2m^2)$. So if both $m$ and $n$ tend to $\infty$ and all triangles become small:

1. with $n = m$, the term $n (1 - \cos(\pi/m))$ is close to $\pi^2/(2m)$, which tends to 0, and $A(m, m) \to 2\pi$;
2. with $n = m^2$, the term tends to $\pi^2/2$, and $A(m, m^2) \to 2\pi \sqrt{1 + \pi^4/4} \approx 31.6$;
3. with $n = m^3$, the term is close to $\pi^2 m / 2$, and $A(m, m^3) \to \infty$.

The function `Lantern` of the examples evaluates the formula, and its test prints these three cases:

```text
     m        n = m      n = m^2      n = m^3
    10       6.8809      30.8737     302.5505
   100       6.2898      31.6288    3099.8691
  1000       6.2833      31.6364   31006.2008
```

So the least upper bound of the areas of inscribed polyhedra is $\infty$, even for a piece of a cylinder. What goes wrong is the direction of the faces. A face of $L(m, m^3)$ is almost horizontal: its normal makes a large angle with the normal of the cylinder at its corners. The polygons that approach a curve have sides whose directions approach the tangent directions, by the mean value theorem, but the faces of an inscribed polyhedron need not approach the tangent planes. @def:surface-area uses the tangent planes, through $\mathbf{r}_u \times \mathbf{r}_v$, and so it avoids the problem.

::: check chk:surf-area
1. Compute the area of the part of the plane $x + y + z = 1$ with $x, y, z \ge 0$ by @prop:graph-surface-area.
2. Compute $A(4, 1)$ and compare it with $2\pi$. Is $L(4, 1)$ larger or smaller than the cylinder?
:::
