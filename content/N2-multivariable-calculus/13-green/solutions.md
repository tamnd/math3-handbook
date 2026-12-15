---
title: Solutions
---

## Check yourself

::: answer chk:green-rectangle
1. $\operatorname{curl} \mathbf{F} = 2x - x = x$, so the integral is $\int_0^3 \int_0^1 x \, dx \, dy = 3 \cdot \tfrac{1}{2} = \tfrac{3}{2}$.
2. From $(-1, 0)$ to $(1, 0)$, from $(1, 0)$ to $(1, 2)$, from $(1, 2)$ to $(-1, 2)$, and from $(-1, 2)$ to $(-1, 0)$.
:::

::: answer chk:green-elementary
1. As a region over the $x$-axis: $-2 \le x \le 2$ and $-\sqrt{4 - x^2} \le y \le \sqrt{4 - x^2}$. As a region over the $y$-axis: $-2 \le y \le 2$ and $-\sqrt{4 - y^2} \le x \le \sqrt{4 - y^2}$.
2. $\operatorname{curl} \mathbf{F} = -3x^2 - 3y^2$. In polar coordinates the double integral is $\int_0^{2\pi} \int_0^1 (-3r^2) \, r \, dr \, d\theta = -\tfrac{3}{4} \cdot 2\pi = -\tfrac{3\pi}{2}$.
:::

::: answer chk:green-pieces
1. The rectangles $[-2, 2] \times [1, 2]$, $[-2, 2] \times [-2, -1]$, $[-2, -1] \times [-1, 1]$ and $[1, 2] \times [-1, 1]$. The outer square runs counterclockwise and the inner square runs clockwise.
2. The field is of class $C^1$ on an open set that contains the annulus $1 \le \lVert \mathbf{x} \rVert \le 5$, which can be cut into four elementary quarters as in @sec:green-pieces. By @prop:green-pieces, $\int_{C_5} \mathbf{F} \cdot d\mathbf{r} - \int_{C_1} \mathbf{F} \cdot d\mathbf{r} = \iint 0 \, dA = 0$.
:::

::: answer chk:green-general
1. The origin lies outside the first square, so the integral is 0. It lies inside $[-1, 1]^2$, so the integral is $2\pi$ by @prop:green-angle-field.
2. The origin lies inside the ellipse. Run counterclockwise the integral is $2\pi$, so run clockwise it is $-2\pi$.
:::

::: answer chk:green-area
1. The terms are $1 \cdot 2 - 4 \cdot 1 = -2$, $4 \cdot 5 - 2 \cdot 2 = 16$ and $2 \cdot 1 - 1 \cdot 5 = -3$. Their sum is 11, so the area is $11/2$.
2. At $t = 0$ the curve is at $(1, 0)$ and moves upwards, so it runs counterclockwise. With $\int x \, dy$ and $dy = 2\cos 2t \, dt$, the area is $\int_{-\pi/2}^{\pi/2} 2 \cos t \cos 2t \, dt = \int_{-\pi/2}^{\pi/2} (\cos 3t + \cos t) \, dt = -\tfrac{2}{3} + 2 = \tfrac{4}{3}$.
:::

::: answer chk:green-flux
1. $\operatorname{div} \mathbf{F} = 2x + x = 3x$ and $\operatorname{curl} \mathbf{F} = y - (-1) = y + 1$.
2. $\operatorname{div} \mathbf{F} = 3x^2 + 3y^2$, and $\int_0^1 \int_0^1 (3x^2 + 3y^2) \, dx \, dy = 1 + 1 = 2$.
:::

## Exercises

::: solution exr:green-verify-rectangle
On the bottom side $y = 0$, so $P = 0$ and $dy = 0$, and the side gives 0. The right side is $(1, t)$ for $0 \le t \le 2$ and gives $\int_0^2 t^2 \, dt = 8/3$. The top side runs from $(1, 2)$ to $(0, 2)$, and $P(x, 2) = 2x^2$, so it gives $\int_1^0 2x^2 \, dx = -2/3$. On the left side $x = 0$, so $Q = 0$ and $dx = 0$. The line integral is $8/3 - 2/3 = 2$.

The scalar curl is $y^2 - x^2$, and $\int_0^1 \int_0^2 (y^2 - x^2) \, dy \, dx = \int_0^1 (8/3 - 2x^2) \, dx = 8/3 - 2/3 = 2$.
:::

::: solution exr:green-compute
1. $\operatorname{curl} = 2 - 1 = 1$, so the integral is the area $1/2$ of the triangle.
2. $\operatorname{curl} = 7 - 3 = 4$, so the integral is $4 \cdot 4\pi = 16\pi$. The terms $e^{\sin x}$ and $\sqrt{y^4 + 1}$ have no effect.
3. $\operatorname{curl} = 2x - x = x$, and $\int_0^2 \int_0^2 x \, dx \, dy = 2 \cdot 2 = 4$.
:::

::: solution exr:green-curl-div
1. $\operatorname{curl} \mathbf{F} = 1 - (-1) = 2$ and $\operatorname{div} \mathbf{F} = 1 + 1 = 2$.
2. $\operatorname{curl} \mathbf{F} = -e^x \sin y - (-e^x \sin y) = 0$ and $\operatorname{div} \mathbf{F} = e^x \cos y - e^x \cos y = 0$.
3. $\nabla f = (2xy, \ x^2 - y^2)$. Then $\operatorname{curl} \mathbf{F} = 2x - 2x = 0$, as for each gradient field, and $\operatorname{div} \mathbf{F} = 2y - 2y = 0$.
:::

::: solution exr:green-orientation
1. The boundary of the square runs counterclockwise, and the unit circle runs clockwise.
2. The circle of radius 4 runs counterclockwise, and the two small circles run clockwise.
3. One closed curve: the segment from $(-1, 0)$ to $(1, 0)$, then the upper half of the unit circle from $(1, 0)$ to $(-1, 0)$.
:::

::: solution exr:green-cycloid-area
1. With $x = 3\cos t$ and $dy = 2\cos t \, dt$ we get $\int_0^{2\pi} 6\cos^2 t \, dt = 6\pi$. With $y = 2\sin t$ and $dx = -3\sin t \, dt$ we get $-\int_0^{2\pi} (-6\sin^2 t) \, dt = 6\pi$.
2. The positively oriented boundary runs along the $x$-axis from $(0, 0)$ to $(2\pi, 0)$, and then back along the arch, from $t = 2\pi$ to $t = 0$. We use $-\int y \, dx$. On the axis $y = 0$, so it gives 0. On the arch $dx = (1 - \cos t) \, dt$, and the arch runs backwards, so
$$ \operatorname{area} = -\int_{2\pi}^{0} (1 - \cos t)^2 \, dt = \int_0^{2\pi} \big( 1 - 2\cos t + \cos^2 t \big) \, dt = 2\pi + \pi = 3\pi . $$
:::

::: solution exr:green-astroid
We have $dx = -3\cos^2 t \sin t \, dt$ and $dy = 3\sin^2 t \cos t \, dt$, so
$$ x \, dy - y \, dx = 3\cos^4 t \sin^2 t + 3\sin^4 t \cos^2 t = 3\sin^2 t \cos^2 t = \tfrac{3}{4} \sin^2 2t $$
times $dt$. By @eq:green-area the area is $\tfrac{1}{2} \int_0^{2\pi} \tfrac{3}{4} \sin^2 2t \, dt = \tfrac{3}{8} \pi$.
:::

::: solution exr:green-shoelace-practice
1. The terms are $1 \cdot 1 - 5 \cdot 0 = 1$, $5 \cdot 4 - 4 \cdot 1 = 16$, $4 \cdot 3 - 0 \cdot 4 = 12$ and $0 \cdot 0 - 1 \cdot 3 = -3$. Their sum is 26, so the area is 13.
2. The diagonal from $(1, 0)$ to $(4, 4)$ cuts it into two triangles. The first has the edge vectors $(4, 1)$ and $(3, 4)$ from $(1, 0)$, with determinant $16 - 3 = 13$. The second has the edge vectors $(3, 4)$ and $(-1, 3)$, with determinant $9 + 4 = 13$. Each triangle has area $13/2$, so the total is 13.
3. The terms are $4$, $-16$, $15$ and $-3$, with the sum 0. The polygon is a bow tie whose sides from $(1, 0)$ to $(4, 4)$ and from $(5, 1)$ to $(0, 3)$ cross at $(2.5, 2)$. Its two loops are triangles of area $3.25$ each. One runs counterclockwise and the other clockwise, so the formula gives $3.25 - 3.25 = 0$.
:::

::: solution exr:green-flux-practice
1. On the circle $\mathbf{F} = (\cos^3 t, \sin^3 t)$ and $ds = dt$, so the flux is $\int_0^{2\pi} (\cos^4 t + \sin^4 t) \, dt = \tfrac{3\pi}{4} + \tfrac{3\pi}{4} = \tfrac{3\pi}{2}$.
2. $\operatorname{div} \mathbf{F} = 3x^2 + 3y^2$, and $\int_0^{2\pi} \int_0^1 3r^2 \cdot r \, dr \, d\theta = 2\pi \cdot \tfrac{3}{4} = \tfrac{3\pi}{2}$.
:::

::: solution exr:green-annulus-zero
1. $\operatorname{curl} \mathbf{F} = 0 - \partial_y \ln(x^2 + y^2) = -2y/(x^2 + y^2)$. This function is odd in $y$, and the annulus is symmetric under $(x, y) \mapsto (x, -y)$, so the double integral is 0.
2. On the circle $(r\cos t, r\sin t)$ the field is $(\ln r^2, 0)$, a constant, and $dx = -r\sin t \, dt$. So the line integral is $-r \ln r^2 \int_0^{2\pi} \sin t \, dt = 0$ for each $r$. The left side of @eq:green-annulus is $0 - 0$, which agrees.
:::

::: solution exr:green-shoelace-compute
1. The program gives the areas $5.6568542495$, $6.1229349178$, $6.2428903045$ and $6.2730969811$ for $m = 8, 16, 32, 64$, with the errors $6.3 \cdot 10^{-1}$, $1.6 \cdot 10^{-1}$, $4.0 \cdot 10^{-2}$ and $1.0 \cdot 10^{-2}$.
2. The map $(x, y) \mapsto (2x, y)$ sends the regular $m$-gon inscribed in the unit circle to this polygon and doubles all areas. So the area is $2 \cdot \tfrac{m}{2}\sin(2\pi/m) = m \sin(2\pi/m)$. By the Taylor series of the sine, $m\sin(2\pi/m) = 2\pi - \tfrac{4\pi^3}{3m^2} + \dots$, so the error is about $4\pi^3/(3m^2)$, and it falls by a factor of about 4 when $m$ doubles.
:::

::: solution exr:green-angle-field
1. The rotation by a quarter turn maps the square to itself, maps each side to the next one, and maps $\mathbf{A}$ to itself. So the four sides give the same integral. The right side is $(1, t)$ for $-1 \le t \le 1$, where $\mathbf{A} \cdot d\mathbf{r} = \tfrac{1}{1 + t^2} \, dt$. It gives $\int_{-1}^{1} \tfrac{dt}{1 + t^2} = 2\arctan 1 = \tfrac{\pi}{2}$. The total is $4 \cdot \tfrac{\pi}{2} = 2\pi$.
2. Green's theorem needs a field of class $C^1$ on an open set that contains the whole square. The field $\mathbf{A}$ is not defined at the origin, which lies in the square, so the theorem does not apply.
3. The square $[1, 2] \times [-1, 1]$ does not contain the origin, and $\mathbf{A}$ is of class $C^1$ on the open half plane $x > 0$ that contains it. By Green's theorem the integral is $\iint 0 \, dA = 0$.
:::

::: hint exr:green-curl-limit
By Green's theorem the line integral is $\iint_{R_h} \operatorname{curl} \mathbf{F} \, dA$, and $\operatorname{curl} \mathbf{F}(\mathbf{p}) = \tfrac{1}{h^2} \iint_{R_h} \operatorname{curl} \mathbf{F}(\mathbf{p}) \, dA$. Subtract, and bound the integrand of the difference. For the limit, use that $\operatorname{curl} \mathbf{F}$ is continuous at $\mathbf{p}$ and that each point of $R_h$ lies within the distance $h/\sqrt{2}$ of $\mathbf{p}$.
:::

::: hint exr:green-identities
1. By the product rule, $\operatorname{div}(u \nabla v) = \nabla u \cdot \nabla v + u \, \Delta v$, and $(u \nabla v) \cdot \mathbf{n} = u \, \partial v / \partial n$.
2. Write the first identity again with $u$ and $v$ exchanged, and subtract.
3. Take $v = u$ in the first identity. It gives $\iint_D \lVert \nabla u \rVert^2 \, dA = 0$. A continuous function that is not negative and has integral 0 is 0, so $\nabla u = \mathbf{0}$ on the interior of $D$. Then $u$ is constant on the interior, which is path connected, and $u = 0$ on the boundary gives the constant 0.
:::

::: hint exr:green-zero-curl
1. The two paths together form the boundary of the rectangle with the corners $(0, 0)$ and $(x, y)$, up to the direction. Apply @thm:green-rectangle; a rectangle with $x < 0$ or $y < 0$ is handled the same way.
2. With the first path, $f(x, y) = \int_0^x P(t, 0) \, dt + \int_0^y Q(x, t) \, dt$, and with the second path $f(x, y) = \int_0^y Q(0, t) \, dt + \int_0^x P(t, y) \, dt$. Differentiate the second form in $x$ and the first form in $y$ by the fundamental theorem of calculus.
3. For the angle field, a rectangle with the corners $(0, 0)$ and $(x, y)$ contains the origin, where the field is not defined. Starting at another point, as $(1, 0)$, the rectangle can still contain the origin.
:::

::: hint exr:green-planimeter
1. A polygon with 2000 steps on each side gives $L$ times the roll within $10^{-6}$ of 1.
2. The result does not change as long as the square stays in the strip $|y| < L$, since Green's theorem gives $\operatorname{area}/L$ for each region in the strip.
3. Each turn adds a line integral, and the clockwise turn gives the negative of a counterclockwise turn. The instrument shows $2 - 1 = 1$ times the area.
:::

::: hint exr:green-rectangle-lean
The theorem gives $\int \int (\partial_x f + \partial_y g)$ as the four side integrals $\int g(x, b_2) - \int g(x, a_2) + \int f(b_1, y) - \int f(a_1, y)$. With $f = Q$ and $g = -P$ the integrand is $Q_x - P_y$, and the side terms are the four sides of @thm:green-rectangle in the form of its proof. For the hypotheses, take `f' x` and `g' x` to be `fderiv ℝ Q x` and `-fderiv ℝ P x`. The functions are continuous because they are differentiable. The integrand is continuous on the compact rectangle, so it is integrable there.
:::

::: hint exr:green-pick
Take a lattice triangle $T$ with no lattice points other than its corners. Show first that the parallelogram on two of its sides tiles the plane by lattice translations, so that its area is 1, the area of a cell of the lattice. Then $\operatorname{area}(T) = 1/2$, which agrees with $I = 0$ and $B = 3$.

Next, show that the right side $I + B/2 - 1$ is additive: if a lattice polygon is cut into two lattice polygons along a path of lattice segments, then the values of $I + B/2 - 1$ add. Count how the points on the cut change from boundary points to inner points. Finally, cut each lattice polygon into lattice triangles, and each lattice triangle into triangles with no other lattice points.
:::
