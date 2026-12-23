---
title: Exercises
---

::: exercise exr:sg-compute {level=1}
Compute the curl and the divergence of each field.

1. $\mathbf{F} = (xy, \ yz, \ zx)$.
2. $\mathbf{F} = (e^x \sin y, \ e^x \cos y, \ z)$.
3. $\mathbf{F} = \boldsymbol{\omega} \times \mathbf{x}$, where $\boldsymbol{\omega} = (\omega_1, \omega_2, \omega_3)$ is a constant vector.
4. $\mathbf{F} = f(\rho) \, \mathbf{x}$, where $\rho = \lVert \mathbf{x} \rVert$ and $f$ is of class $C^1$ on $(0, \infty)$. For which $f$ is the divergence 0?
:::

::: exercise exr:sg-gauss-flux {level=1}
Use Gauss's theorem to compute the flux out of the solid, with the outward normal.

1. $\mathbf{F} = (x^3, \ y^3, \ z^3)$ out of the unit ball.
2. $\mathbf{F} = (x + y, \ y + z, \ z + x)$ out of the box $[0, 1] \times [0, 2] \times [0, 3]$.
3. $\mathbf{F} = (e^y, \ z \sin x, \ x^2)$ out of any elementary solid.
4. $\mathbf{F} = (x, y, z)$ out of the solid cylinder $x^2 + y^2 \le 1$, $0 \le z \le 2$.
:::

::: exercise exr:sg-stokes-plane {level=1}
Let $T$ be the triangle with the corners $\mathbf{e}_1$, $\mathbf{e}_2$ and $\mathbf{e}_3$, and let its edge run from $\mathbf{e}_1$ to $\mathbf{e}_2$ to $\mathbf{e}_3$ and back to $\mathbf{e}_1$. Let $\mathbf{F} = (z, x, y)$.

1. Find the unit normal of $T$ for which this direction is the induced orientation.
2. Use Stokes's theorem to compute the circulation of $\mathbf{F}$ around the edge.
3. Compute the line integral along the side from $\mathbf{e}_1$ to $\mathbf{e}_2$ directly, and use the symmetry of $\mathbf{F}$ to check your answer to part 2.
:::

::: exercise exr:sg-orientation {level=1}
Find the induced orientation of the edge of each oriented surface. Describe it as clockwise or counterclockwise, seen from above.

1. The lower half of the unit sphere, with the outward normal.
2. The unit disc in the $xy$-plane, with the normal $-\mathbf{e}_3$.
3. The annulus $1 \le x^2 + y^2 \le 4$ in the $xy$-plane, with the normal $\mathbf{e}_3$.
4. The part of the paraboloid $z = x^2 + y^2$ with $z \le 1$, with the normal $(-2x, -2y, 1)$ of the graph.
:::

::: exercise exr:sg-inverse-square {level=2}
Let $\mathbf{E} = \mathbf{x}/\lVert \mathbf{x} \rVert^3$ be the inverse square field.

1. Compute the flux of $\mathbf{E}$ out of the sphere of radius 1 around the point $(3, 0, 0)$.
2. Compute the flux of $\mathbf{E}$ out of the cube $[-1, 1]^3$, and through one face of the cube.
3. Write the flux through the face $z = 1$ as a double integral over $[-1, 1]^2$. What is the value of this integral?
4. Compute the flux of $\mathbf{E}$ out of the ellipsoid $x^2/4 + y^2 + z^2 = 1$.
:::

::: exercise exr:sg-hemisphere {level=2}
Let $\mathbf{F} = (yz, \ xz + x, \ xy)$, as in @ex:sg-hemisphere-disc.

1. Compute the flux of $\operatorname{curl} \mathbf{F} = (0, 0, 1)$ through the upper half of the unit sphere, with the outward normal, with the patch of spherical coordinates and @eq:surf-sphere-normal.
2. Compute the circulation of $\mathbf{F}$ around the unit circle in the $xy$-plane, counterclockwise, from the definition of the line integral.
3. Do the same for the lower half of the sphere with the outward normal, and explain why the two fluxes add up to 0.
:::

::: exercise exr:sg-product-rules {level=2}
Let $f$ and $g$ be functions and $\mathbf{F}$ a vector field, all of class $C^2$ on an open set of $\mathbb{R}^3$.

1. Prove the two product rules of @eq:sg-product-rules.
2. Use the first rule to compute $\operatorname{div}(\mathbf{x}/\rho^3)$ again, with $\rho = \lVert \mathbf{x} \rVert$.
3. Show that $\operatorname{div}(f \nabla g) = \nabla f \cdot \nabla g + f \Delta g$.
:::

::: exercise exr:sg-volume-flux {level=2}
Use the formula @eq:sg-volume-flux.

1. Let $E$ be the solid ellipsoid $x^2/a^2 + y^2/b^2 + z^2/c^2 \le 1$, with the patch $\mathbf{r}(\varphi, \theta) = (a \sin\varphi \cos\theta, \ b \sin\varphi \sin\theta, \ c \cos\varphi)$ on $[0, \pi] \times [0, 2\pi]$. Show that $\mathbf{r} \cdot (\mathbf{r}_\varphi \times \mathbf{r}_\theta) = abc \sin\varphi$, and deduce that $\operatorname{vol}(E) = \frac{4}{3} \pi abc$.
2. Compute the volume of the solid cone $\sqrt{x^2 + y^2} \le z \le h$ in the same way, with @thm:gauss-general. Why is $\mathbf{x} \cdot \mathbf{n} = 0$ on the curved side?
:::

::: exercise exr:sg-box-compute {level=2 compute=true}
Use the functions `FluxOut` and `DivIntegral` of the examples, or write your own.

1. For $\mathbf{F} = (x^3, \ y^3, \ z^2)$ on the box $[0, 1] \times [0, 2] \times [0, 3]$, compute both sides of @thm:gauss-box with $m = 5, 10, 20, 40$. One side is exact for each $m$. Which one, and why? How does the error of the other side depend on $m$?
2. Repeat with $\mathbf{F} = (\sin(xy) + z, \ e^x \cos(y + z), \ x y z^2)$ on $[-1, 1] \times [0, 1.5] \times [0.5, 2]$.
3. Compute both sides for the inverse square field on $[-1, 1]^3$, with an even $m$. Explain why they do not agree.
:::

::: exercise exr:sg-stokes-graph {level=3}
This exercise proves @thm:stokes-patch for a graph by the route of Hankel. Let $f$ be of class $C^2$ near the rectangle $R$, let $S$ be the graph of $f$ over $R$ with the upward normal, and let $\mathbf{F} = (P, Q, R_3)$ be of class $C^1$ near $S$.

1. Along the edge of $S$ we have $dz = f_x \, dx + f_y \, dy$. Show that
$$ \oint_{\partial S} P \, dx + Q \, dy + R_3 \, dz = \int_{\partial R} (P + R_3 f_x) \, dx + (Q + R_3 f_y) \, dy , $$
where $P$, $Q$ and $R_3$ are evaluated at $(x, y, f(x, y))$.
2. Apply Green's theorem, and expand the scalar curl with the chain rule. Show that the terms with $f_{xy}$ cancel.
3. Compare the result with the flux of $\operatorname{curl} \mathbf{F}$ given by @eq:surf-graph-flux.
:::

::: exercise exr:sg-gauss-graphs {level=3}
Let $D$ be an elementary region, let $\varphi \le \psi$ be of class $C^1$ near $D$, and let $E$ be the solid between their graphs over $D$. Do not assume that $E$ has descriptions in the directions $x$ and $y$.

1. Let $\boldsymbol{\gamma}(s) = (\gamma_1(s), \gamma_2(s))$ for $\alpha \le s \le \beta$ run along $\partial D$. Parametrize the side wall by $(s, z) \mapsto (\gamma_1(s), \gamma_2(s), z)$, and show that its normal is horizontal.
2. Prove @eq:sg-gauss-third for $E$ in full.
3. Let $E$ be the solid between $z = x^2 + y^2$ and $z = 2 - x^2 - y^2$. Compute both sides of @eq:sg-gauss-third for $R = z$.
:::

::: exercise exr:sg-green-identities {level=3}
Let $E$ be a solid as in @thm:gauss-general, and let $f$ and $g$ be of class $C^2$ on an open set that contains $E$. Write $\partial g / \partial n = \nabla g \cdot \mathbf{n}$ for the derivative along the outward normal.

1. Prove Green's first identity, $\iint_{\partial E} f \, \partial g / \partial n \, dS = \iiint_E (\nabla f \cdot \nabla g + f \Delta g) \, dV$.
2. Prove Green's second identity, $\iint_{\partial E} (f \, \partial g / \partial n - g \, \partial f / \partial n) \, dS = \iiint_E (f \Delta g - g \Delta f) \, dV$.
3. Let $E$ be connected, and let $f$ be harmonic with $f = 0$ on $\partial E$. Show that $f = 0$ on $E$. Deduce that two harmonic functions with the same values on $\partial E$ are equal.
:::

::: exercise exr:sg-wire {level=3}
A long straight wire along the $z$-axis carries an electric current. Up to a constant factor, its magnetic field is $\mathbf{B} = (-y, \ x, \ 0)/(x^2 + y^2)$ on the space without the $z$-axis.

1. Show that $\operatorname{curl} \mathbf{B} = \mathbf{0}$, and that the circulation of $\mathbf{B}$ around the unit circle in the $xy$-plane, counterclockwise, is $2\pi$.
2. Let $C$ be the closed curve $t \mapsto \big( (2 + \cos 3t) \cos t, \ (2 + \cos 3t) \sin t, \ \sin 3t \big)$, $0 \le t \le 2\pi$. Find a map $\mathbf{r}(s, t)$ on $[0, 1] \times [0, 2\pi]$ whose image avoids the $z$-axis, with $\mathbf{r}(0, t)$ on the unit circle and $\mathbf{r}(1, t) = C(t)$.
3. Use @thm:stokes-patch to show that the circulation of $\mathbf{B}$ around $C$ is $2\pi$. This is the law of Ampère for a straight wire.
:::

::: exercise exr:sg-gauss-lean {level=3 lean=true}
Mathlib proves the divergence theorem on a box in $\mathbb{R}^{n+1}$ as `MeasureTheory.integral_divergence_of_hasFDerivAt_off_countable` [@mathlib2026]. In this statement the space is `Fin (n + 1) → ℝ`, the box is `Set.Icc a b`, and the field is one function `f` with values in `Fin (n + 1) → E`, together with its derivative `f'`. The boundary term is a sum over the coordinates `i` of the differences of the integrals over the two faces orthogonal to `i`, written with `Fin.insertNth` and `Fin.succAbove`. The variant with a prime takes a family of functions, one for each coordinate. The hypotheses allow a countable set of points where the field has no derivative. Use the theorem with $n = 2$ and the empty set of bad points to state and prove @thm:gauss-box in Lean, for a field that is of class $C^1$ on all of $\mathbb{R}^3$.
:::

::: lean exr:sg-gauss-lean
:::

::: exercise exr:sg-gauss-charge {level=4 source=gauss1813}
In 1813 Gauss computed the attraction of a solid ellipsoid with integrals over its boundary surface, and he proved special cases of the divergence theorem for this purpose [@gauss1813]. This exercise proves Gauss's law for a continuous charge, and with it the theorem of Newton that a ball attracts outside points as if its mass sat at its centre.

Let $\rho$ be continuous on $\mathbb{R}^3$ and 0 outside a ball $B$, and let
$$ \mathbf{E}(\mathbf{x}) = \iiint_B \rho(\mathbf{y}) \, \frac{\mathbf{x} - \mathbf{y}}{\lVert \mathbf{x} - \mathbf{y} \rVert^3} \, dV(\mathbf{y}) \quad \text{for } \mathbf{x} \notin B . $$

1. Let $W$ be a solid as in @thm:gauss-general that contains $B$ inside it, with $\partial W$ outside $B$. Exchange the order of the integrals, and use @prop:sg-gauss-law to show that $\iint_{\partial W} \mathbf{E} \cdot \mathbf{n} \, dS = 4\pi \iiint_B \rho \, dV$.
2. Let $B$ be the ball of radius $a$ around the origin, and let $\rho$ depend only on $\lVert \mathbf{y} \rVert$. Show that a rotation $T$ around the origin maps $\mathbf{E}(\mathbf{x})$ to $\mathbf{E}(T\mathbf{x})$. Deduce that $\mathbf{E}(\mathbf{x}) = g(\lVert \mathbf{x} \rVert) \, \mathbf{x} / \lVert \mathbf{x} \rVert$ for a function $g$.
3. Use parts 1 and 2 with $W$ a ball of radius $r > a$ to show that $\mathbf{E}(\mathbf{x}) = q \, \mathbf{x}/\lVert \mathbf{x} \rVert^3$ for $\lVert \mathbf{x} \rVert > a$, where $q = \iiint_B \rho \, dV$ is the total charge.
:::
