---
title: The isoperimetric inequality
---

Of all closed fences of a given length, which one encloses the largest field? The answer is a circle. This section proves the inequality $L^2 \ge 4\pi A$ between the length and the area of a region, with equality only for the circle. The proof is Erhard Schmidt's, and it compares the curve with a circle of the same width.

## Area and length

Let $\boldsymbol{\beta}$ be a simple closed curve, regular and of class $C^1$ on each of finitely many pieces, with length $L$. By the Jordan curve theorem (@thm:jordan-curve) it bounds a region, and we let $A$ be its area. We run the curve as the [[positively-oriented-boundary|positively oriented boundary]] of this region. Then Green's theorem gives the area as a line integral (@prop:area-line-integral):
$$ A = \oint_{\boldsymbol{\beta}} x\,dy = -\oint_{\boldsymbol{\beta}} y\,dx = \int_0^L x(s)\,y'(s)\,ds . $$ {#eq:gpc-area}

::: theorem thm:gpc-isoperimetric (The isoperimetric inequality)
Let $\boldsymbol{\beta}$ be a simple closed plane curve, regular and of class $C^1$ on each of finitely many pieces, with length $L$, and let $A$ be the area of the region it bounds. Then
$$ L^2 \ge 4\pi A , $$ {#eq:gpc-isoperimetric}
with equality if and only if $\boldsymbol{\beta}$ is a circle.
:::

::: proof
Let $\boldsymbol{\beta}$ have unit speed and run as the positively oriented boundary. Its first coordinate $x$ takes a largest and a smallest value. After a translation these are $r$ and $-r$, for some $r > 0$, so the curve lies between the lines $x = r$ and $x = -r$ and touches both. After a change of the start point, $x(0) = r$ and $x(s_1) = -r$ for some $s_1 \in (0, L)$.

Now take the circle of radius $r$ about the origin, which touches the same two lines. Run it with the same first coordinate as the curve. For $s \in [0, L]$ put
$$ \bar y(s) = \sqrt{r^2 - x(s)^2} \ \text{ for } 0 \le s \le s_1 , \qquad \bar y(s) = -\sqrt{r^2 - x(s)^2} \ \text{ for } s_1 \le s \le L . $$
The point $\bar{\boldsymbol{\alpha}}(s) = (x(s), \bar y(s))$ lies on the circle, on the upper half while $\boldsymbol{\beta}$ runs from the right line to the left line and on the lower half while it runs back, as in @fig:gpc-schmidt. The function $F(x) = \int_{-r}^x \sqrt{r^2 - u^2}\,du$ has $F' = \sqrt{r^2 - x^2}$, so the chain rule gives
$$ -\int_0^{s_1} \bar y\,x'\,ds = -\big( F(x(s_1)) - F(x(0)) \big) = F(r) - F(-r) = \frac{\pi r^2}{2} , $$
the area of a half disc. In the same way the integral over $[s_1, L]$ is $\pi r^2/2$. So $-\int_0^L \bar y\,x'\,ds = \pi r^2$. This step does not need $x$ to be monotone.

Add this to @eq:gpc-area:
$$ A + \pi r^2 = \int_0^L \big( x\,y' - \bar y\,x' \big)\,ds = \int_0^L (x, -\bar y) \cdot (y', x')\,ds . $$
At each $s$ the vector $(x, -\bar y)$ has the length $r$, and $(y', x')$ has the length $1$. By the Cauchy-Schwarz inequality the integrand is at most $r$, so
$$ A + \pi r^2 \le L r . $$ {#eq:gpc-schmidt}
The inequality of arithmetic and geometric means (@prop:lag-am-gm) gives $2\sqrt{A\,\pi r^2} \le A + \pi r^2 \le Lr$. Square and divide by $r^2$: $4\pi A \le L^2$.

Equality. If $L^2 = 4\pi A$, both inequalities are equalities. From the first, $A = \pi r^2$, so $L = 2\pi r$ and $r = L/2\pi$. From @eq:gpc-schmidt, the continuous function $r - (x, -\bar y) \cdot (y', x')$, which is $\ge 0$, has the integral $0$ over each piece, so it is $0$. Equality in the Cauchy-Schwarz inequality gives $(x, -\bar y) = r\,(y', x')$, and in particular $x = r\,y'$. The same argument works in rotated coordinates, and $r = L/2\pi$ does not depend on the direction. Take the coordinates $(X, Y) = (y, -x)$, rotated by $-\pi/2$. The rotation is proper, so the curve is still positively oriented. Its two lines are $X = c \pm r$ for a constant $c$, and the result $X - c = r\,dY/ds$ reads $y - c = -r\,x'$. Then
$$ x^2 + (y - c)^2 = r^2\big( y'^2 + x'^2 \big) = r^2 , $$
so $\boldsymbol{\beta}$ lies on a circle. Since it is simple and closed, it runs once around the circle. Conversely, the circle of radius $r$ has $L^2 = 4\pi^2 r^2 = 4\pi A$.
:::

::: figure fig:gpc-schmidt {fig=g3-gpc-schmidt width=0.7}
Schmidt's comparison circle. The curve lies between the lines $x = \pm r$ and touches both. The circle of radius $r$ touches the same lines. The point $\bar{\boldsymbol{\alpha}}(s)$ of the circle has the same first coordinate as $\boldsymbol{\beta}(s)$, on the upper half while $\boldsymbol{\beta}$ runs from right to left.
:::

## The isoperimetric ratio

::: definition def:gpc-isoperimetric-ratio (Isoperimetric ratio)
The [isoperimetric ratio]{.idx} of a simple closed curve with length $L$ that bounds the area $A$ is $Q = 4\pi A/L^2$.
:::

::: lean def:gpc-isoperimetric-ratio
:::

The ratio does not change under rigid motions and scalings. By @thm:gpc-isoperimetric, $0 < Q \le 1$, and $Q = 1$ only for a circle. So $Q$ measures how round a curve is. The square of side $1$ has $Q = 4\pi/16 = \pi/4 \approx 0.785$. The inequality $L^2 \ge 4\pi A$ of @thm:gpc-isoperimetric is the **isoperimetric inequality** of the plane. @fig:gpc-polygons shows the ratios of the regular polygons.

::: proposition prop:gpc-polygons (Regular polygons)
The regular $n$-gon has the isoperimetric ratio
$$ Q_n = \frac{\pi}{n\tan(\pi/n)} . $$ {#eq:gpc-polygon-ratio}
The ratio increases with $n$ and tends to $1$.
:::

::: proof
Take the regular $n$-gon inscribed in the unit circle. It consists of $n$ triangles with two sides $1$ and the angle $2\pi/n$ between them. So $A = \frac{n}{2}\sin(2\pi/n) = n\sin(\pi/n)\cos(\pi/n)$, and each side has the length $2\sin(\pi/n)$, so $L = 2n\sin(\pi/n)$. Then $Q_n = 4\pi n \sin\cos/(4n^2\sin^2) = \pi/(n\tan(\pi/n))$.

Put $x = \pi/n$, so that $Q_n = x/\tan x$ with $0 < x \le \pi/3$. The function $g(x) = \tan x/x$ has the derivative $(x - \sin x\cos x)/(x^2\cos^2 x)$, which is positive since $\sin 2x < 2x$. So $g$ increases, and $Q_n = 1/g(\pi/n)$ increases with $n$. As $x \to 0$, $\tan x/x \to 1$.
:::

::: lean prop:gpc-polygons
:::

::: figure fig:gpc-polygons {fig=g3-gpc-polygons width=1.0}
Left: the regular $n$-gons with $n = 3, 4, 6, 12$ inscribed in the unit circle. Right: the ratio $Q_n$ of @eq:gpc-polygon-ratio for $3 \le n \le 24$, which approaches the value $1$ of the circle. The ratios $0.605$, $0.785$, $0.907$ and $0.977$ of the four polygons on the left are marked.
:::

A polygon is a simple closed curve with corners, so the theorem applies to it. In @sec:gpc-numeric a program computes the ratio of thousands of random polygons, and none beats the regular polygon with as many sides. That among all $n$-gons the regular one has the largest ratio is a classical theorem, which we do not prove.

There are many other proofs of @thm:gpc-isoperimetric. Adolf Hurwitz gave one in 1902 with Fourier series [@hurwitz1902]. He wrote the coordinates of a curve by arc length as Fourier series and compared the coefficients in the formulas for $L^2$ and $A$. @exr:gpc-wirtinger carries out his proof for curves whose coordinates are trigonometric polynomials.

::: check chk:gpc-isoperimetric
1. Find the isoperimetric ratio of a rectangle with sides $1$ and $2$, and of the equilateral triangle.
2. A closed fence of length $100$ m encloses a field. What is the largest possible area?
3. In Schmidt's proof, where does the proof use that the curve touches both lines $x = \pm r$?
:::
