---
title: Directional derivatives and the Gâteaux derivative
---

The Fréchet derivative asks for one bound on the remainder in all directions at once. A weaker notion looks at one direction at a time. Along the line $t \mapsto a + t v$ the map $f$ becomes a curve in $Y$, and its derivative at $t = 0$ is a vector of $Y$.

## Derivatives along lines

Let $U \subseteq X$ be open, let $f \colon U \to Y$, and let $a \in U$ and $v \in X$. The [directional derivative]{.idx} of $f$ at $a$ in the direction $v$ is the limit
$$ \partial_v f(a) = \lim_{t \to 0} \frac{f(a + t v) - f(a)}{t} $$ {#eq:bder-directional}
in $Y$, when it exists. Here $t$ is real and $t \ne 0$. For $X = \mathbb{R}^n$ and $v = e_i$ it is the partial derivative.

::: definition def:bder-gateaux (Gâteaux derivative)
The map $f$ is Gâteaux differentiable at $a$ when $\partial_v f(a)$ exists for each $v \in X$, and the map $v \mapsto \partial_v f(a)$ is linear and bounded. This bounded linear map is the **Gâteaux derivative** of $f$ at $a$.
:::

::: lean def:bder-gateaux
:::

Some books do not ask for the linearity, or for the boundedness. We ask for both, so that the Gâteaux derivative is an element of $L(X, Y)$, like the Fréchet derivative.

::: proposition prop:bder-frechet-gateaux (Fréchet implies Gâteaux)
Let $f$ be differentiable at $a$. Then $f$ is Gâteaux differentiable at $a$, and $\partial_v f(a) = Df(a) v$ for each $v \in X$.
:::

::: proof
For $v = 0$ both sides are $0$. For $v \ne 0$ put $h = t v$ in @eq:bder-frechet. Then
$$ \Big\lVert \frac{f(a + t v) - f(a)}{t} - Df(a) v \Big\rVert = \frac{\lVert r(t v) \rVert}{\lVert t v \rVert} \, \lVert v \rVert , $$
and the right side tends to $0$ as $t \to 0$.
:::

::: lean prop:bder-frechet-gateaux
:::

So a Fréchet derivative can be computed one direction at a time. This is the practical method: compute $\partial_v f(a)$ as the derivative of the real variable $t$, check that the result is linear and bounded in $v$, and then bound the remainder. The derivatives of @sec:bder-examples come out in this way. For $F(f) = \int_0^1 f^2$,
$$ \frac{d}{dt} \Big|_{t = 0} \int_0^1 (f + t h)^2 \, dx = \frac{d}{dt} \Big|_{t = 0} \Big( \int_0^1 f^2 + 2 t \int_0^1 f h + t^2 \int_0^1 h^2 \Big) = 2 \int_0^1 f h . $$

## A Gâteaux derivative that is not a Fréchet derivative

The converse of @prop:bder-frechet-gateaux fails, already in the plane. A map can have a Gâteaux derivative at a point and fail to be continuous there.

::: proposition prop:bder-gateaux-not-frechet (Gâteaux without Fréchet)
Let $f(x, y) = x^3 y / (x^6 + y^2)$ for $(x, y) \ne (0, 0)$, and $f(0, 0) = 0$. Then $f$ has the Gâteaux derivative $0$ at the origin, but $f$ is not continuous there, so it is not differentiable there.
:::

::: proof
Let $v = (u, w) \ne 0$. For $t \ne 0$,
$$ \frac{f(t u, t w)}{t} = \frac{t u^3 w}{t^4 u^6 + w^2} . $$
For $w = 0$ the quotient is $0$. For $w \ne 0$ it tends to $0 / w^2 = 0$ as $t \to 0$. So $\partial_v f(0) = 0$ for each $v$, and the zero map is linear and bounded. On the curve $y = s x^3$ with $x \ne 0$,
$$ f(x, s x^3) = \frac{s x^6}{x^6 + s^2 x^6} = \frac{s}{1 + s^2} . $$
For $s = 1$ this is $\frac12$, at points as near to the origin as we wish. So $f$ is not continuous at $0$, and by @prop:bder-unique it is not differentiable there.
:::

::: lean prop:bder-gateaux-not-frechet
:::

@fig:bder-gateaux-fail shows the level curves. The function $f$ is constant on each cubic $y = s x^3$. A point $(x, m x)$ of a line with slope $m \ne 0$ lies on the cubic with $s = m / x^2$, and $s / (1 + s^2) \to 0$ as $x \to 0$. So $f$ tends to $0$ along each line, but the cubics enter the origin tangent to the $x$-axis and carry the value $\frac12$ with them.

::: figure fig:bder-gateaux-fail {fig=n3-bder-gateaux-fail width=0.95}
The function $f(x, y) = x^3 y / (x^6 + y^2)$. (a) The curves $y = s x^3$, on which $f = s/(1 + s^2)$; the value is $\frac12$ on $y = x^3$ and $-\frac12$ on $y = -x^3$. (b) The values along the line $y = x$, which tend to $0$ at $t = 0$, and the constant value $\frac12$ along the curve $y = x^3$.
:::

The directional derivatives can also exist and fail to be linear. For $f(x, y) = x^2 y / (x^4 + y^2)$ with $f(0, 0) = 0$, one finds $\partial_v f(0) = u^2 / w$ for $v = (u, w)$ with $w \ne 0$ (@exr:bder-gateaux-examples). This function has directional derivatives in all directions and no Gâteaux derivative.

::: pitfall
A Gâteaux derivative does not give a chain rule. The map $g(t) = (t, t^3)$ is smooth, and $f$ of @prop:bder-gateaux-not-frechet has Gâteaux derivative $0$ at the origin. But $f(g(t)) = \frac12$ for $t \ne 0$ and $f(g(0)) = 0$, so $f \circ g$ is not even continuous at $0$. The chain rule of @sec:bder-rules needs the Fréchet derivative of the outer map.
:::

The Gâteaux derivative is still useful. When it exists near $a$ and depends continuously on the point, it is a Fréchet derivative. We prove this in @sec:bder-c1, with the mean value inequality.

::: check chk:bder-gateaux
1. Let $f(x, y) = x y^2 / (x^2 + y^2)$ for $(x, y) \ne 0$ and $f(0) = 0$. Compute $\partial_v f(0)$ for $v = (u, w)$. Is it linear in $v$?
2. Show that the norm $f(x) = \lVert x \rVert$ of a normed space $X \ne \{0\}$ has no Gâteaux derivative at $0$.
3. Let $\delta(f) = f(0)^2$ on $C[0, 1]$. Compute $\partial_h \delta(f)$.
:::
