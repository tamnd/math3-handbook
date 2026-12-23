---
title: Exercises
---

::: exercise exr:green-verify-rectangle {level=1}
Let $R = [0, 1] \times [0, 2]$ and $\mathbf{F} = (x^2 y, \ x y^2)$. Compute $\int_{\partial R} \mathbf{F} \cdot d\mathbf{r}$ side by side, compute $\iint_R \operatorname{curl} \mathbf{F} \, dA$, and check that they agree.
:::

::: exercise exr:green-compute {level=1}
Use Green's theorem to compute the line integrals. Each curve runs counterclockwise.

1. $\int_C (x + y) \, dx + (2x - y) \, dy$, where $C$ is the boundary of the triangle with the corners $(0, 0)$, $(1, 0)$ and $(0, 1)$.
2. $\int_C (3y - e^{\sin x}) \, dx + (7x + \sqrt{y^4 + 1}) \, dy$, where $C$ is the circle $x^2 + y^2 = 4$.
3. $\int_C xy \, dx + (x^2 + y^2) \, dy$, where $C$ is the boundary of the square $[0, 2]^2$.
:::

::: exercise exr:green-curl-div {level=1}
Compute $\operatorname{curl} \mathbf{F}$ and $\operatorname{div} \mathbf{F}$.

1. $\mathbf{F} = (x - y, \ x + y)$.
2. $\mathbf{F} = (e^x \cos y, \ -e^x \sin y)$.
3. $\mathbf{F} = \nabla f$ for $f(x, y) = x^2 y - y^3/3$.
:::

::: exercise exr:green-orientation {level=1}
For each region, describe its positively oriented boundary: the curves, and the direction of each.

1. The square $[-3, 3]^2$ without the open disc of radius 1 around the origin.
2. The disc of radius 4 around the origin without the open discs of radius 1 around $(2, 0)$ and $(-2, 0)$.
3. The half disc $\{ (x, y) : x^2 + y^2 \le 1, \ y \ge 0 \}$.
:::

::: exercise exr:green-cycloid-area {level=2}
1. Use @prop:area-line-integral to find the area inside the ellipse $(3\cos t, 2\sin t)$ in two ways: with $\int x \, dy$ and with $-\int y \, dx$.
2. One arch of the cycloid is $(t - \sin t, \ 1 - \cos t)$ for $0 \le t \le 2\pi$. Find the area of the region between this arch and the $x$-axis. Take care with the direction of the boundary.
:::

::: exercise exr:green-astroid {level=2}
The astroid is the curve $(\cos^3 t, \ \sin^3 t)$ for $0 \le t \le 2\pi$. Show that the area inside it is $3\pi/8$.
:::

::: exercise exr:green-shoelace-practice {level=2}
1. Compute the area of the quadrilateral with the corners $(1, 0)$, $(5, 1)$, $(4, 4)$ and $(0, 3)$, in this order, by the shoelace formula.
2. Check the result: cut the quadrilateral into two triangles by a diagonal and compute their areas with determinants.
3. What does the formula give when you take the corners in the order $(1, 0)$, $(4, 4)$, $(5, 1)$, $(0, 3)$? Draw this polygon.
:::

::: exercise exr:green-flux-practice {level=2}
Let $\mathbf{F} = (x^3, y^3)$ and let $C$ be the unit circle, run counterclockwise.

1. Compute the flux $\int_C \mathbf{F} \cdot \mathbf{n} \, ds$ directly, with the outward normal $\mathbf{n} = (\cos t, \sin t)$.
2. Compute it again by @prop:green-flux-form.
:::

::: exercise exr:green-annulus-zero {level=2}
Let $\mathbf{F} = \big( \ln(x^2 + y^2), \ 0 \big)$ on $\mathbb{R}^2 \setminus \{ \mathbf{0} \}$, and let $A$ be the annulus $1 \le \lVert \mathbf{x} \rVert \le 2$.

1. Compute $\operatorname{curl} \mathbf{F}$ and $\iint_A \operatorname{curl} \mathbf{F} \, dA$.
2. Compute the line integrals of $\mathbf{F}$ over the two circles of radius 1 and 2, run counterclockwise, and check @eq:green-annulus.
:::

::: exercise exr:green-shoelace-compute {level=2 compute=true}
Write a program for @alg:shoelace, or use the function `Area` of the examples.

1. Compute the area of the polygon inscribed in the ellipse $(2\cos t, \sin t)$ with the corners at $t_k = 2\pi k/m$ for $m = 8, 16, 32, 64$, and its error against $2\pi$.
2. Show that this area is $m \sin(2\pi/m)$, and explain why the error falls by a factor of about 4 when $m$ doubles.
:::

::: exercise exr:green-angle-field {level=3}
Let $\mathbf{A}$ be the angle field of @eq:green-angle-field.

1. Compute $\int_C \mathbf{A} \cdot d\mathbf{r}$ directly, where $C$ is the boundary of the square $[-1, 1]^2$, run counterclockwise. Use the symmetry of the square.
2. Explain why Green's theorem for the square does not give 0, although $\operatorname{curl} \mathbf{A} = 0$ at each point where $\mathbf{A}$ is defined.
3. Let $C'$ be the boundary of the square $[1, 2] \times [-1, 1]$. Find $\int_{C'} \mathbf{A} \cdot d\mathbf{r}$ without computing.
:::

::: exercise exr:green-curl-limit {level=3}
Let $\mathbf{F}$ be of class $C^1$ on an open set $U$, let $\mathbf{p} \in U$, and let $R_h$ be the square of side $h$ with the centre $\mathbf{p}$. Prove @eq:green-curl-limit: show that
$$ \Big| \frac{1}{h^2} \int_{\partial R_h} \mathbf{F} \cdot d\mathbf{r} - \operatorname{curl} \mathbf{F}(\mathbf{p}) \Big| \le \max_{\mathbf{q} \in R_h} \big| \operatorname{curl} \mathbf{F}(\mathbf{q}) - \operatorname{curl} \mathbf{F}(\mathbf{p}) \big| $$
and that the right side tends to 0 as $h \to 0$.
:::

::: exercise exr:green-identities {level=3}
Let $D$ be a region for which Green's theorem holds, with the outward unit normal $\mathbf{n}$ on $\partial D$. Let $u$ and $v$ be of class $C^2$ on an open set that contains $D$, let $\Delta v = v_{xx} + v_{yy}$, and let $\partial v / \partial n = \nabla v \cdot \mathbf{n}$.

1. Apply @prop:green-flux-form to the field $u \nabla v$ to prove Green's first identity
$$ \iint_D \big( u \, \Delta v + \nabla u \cdot \nabla v \big) \, dA = \int_{\partial D} u \, \frac{\partial v}{\partial n} \, ds . $$
2. Deduce Green's second identity $\iint_D (u \, \Delta v - v \, \Delta u) \, dA = \int_{\partial D} \big( u \, \partial v / \partial n - v \, \partial u / \partial n \big) \, ds$.
3. Suppose that $\Delta u = 0$ on $D$ and $u = 0$ on $\partial D$. Show that $u = 0$ on $D$.
:::

::: exercise exr:green-zero-curl {level=3}
Let $\mathbf{F} = (P, Q)$ be of class $C^1$ on $\mathbb{R}^2$ with $\operatorname{curl} \mathbf{F} = 0$. Define $f(x, y)$ as the line integral of $\mathbf{F}$ along the path from $(0, 0)$ to $(x, 0)$ and then to $(x, y)$, two segments parallel to the axes.

1. Use Green's theorem for rectangles to show that $f(x, y)$ is also the line integral along the path from $(0, 0)$ to $(0, y)$ and then to $(x, y)$.
2. Show that $\nabla f = \mathbf{F}$.
3. Where does the argument fail for the angle field on $\mathbb{R}^2 \setminus \{ \mathbf{0} \}$?
:::

::: exercise exr:green-planimeter {level=3 compute=true}
Simulate a linear planimeter, as in @sec:green-area, or use the function `Planimeter` of the examples.

1. Let the tracer run once around the square $[1, 2] \times [-1, 0]$ with an arm of length $L = 3$. Check that $L$ times the roll is close to 1.
2. Move the same square to $[1, 2] \times [1, 2]$ and repeat. Does the result depend on the position of the square?
3. Run the tracer around the square twice, then once clockwise. What does the instrument show, and why?
:::

::: exercise exr:green-rectangle-lean {level=3 lean=true}
Mathlib proves the flux form of Green's theorem on a rectangle as `MeasureTheory.integral2_divergence_prod_of_hasFDerivAt` [@mathlib2026]. In this statement the plane is `ℝ × ℝ` and the field is a pair of functions `f g : ℝ × ℝ → E`. The double integral is an iterated integral `∫ x in a₁..b₁, ∫ y in a₂..b₂, _`, and the boundary term is a sum of four integrals over the sides. Apply it to $f = Q$ and $g = -P$ to state and prove @thm:green-rectangle in Lean, for real functions $P$ and $Q$ that are differentiable at each point of $\mathbb{R}^2$ and have continuous derivatives.
:::

::: lean exr:green-rectangle-lean
:::

::: exercise exr:green-pick {level=4 source=pick1899}
A lattice polygon is a polygon whose corners have integer coordinates. Let $P$ be a lattice polygon whose boundary is a simple closed curve, with $I$ lattice points inside it and $B$ lattice points on its boundary. Prove Pick's theorem:
$$ \operatorname{area}(P) = I + \frac{B}{2} - 1 . $$
First prove it for a lattice triangle with no lattice points other than its corners, and show that such a triangle has area $1/2$. Then cut a general lattice polygon into such triangles, and count. Pick published the theorem in 1899 [@pick1899].
:::
