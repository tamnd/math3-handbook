---
title: Reparametrization by arc length
---

A road has a shape that does not depend on how fast we drive along it. A curve has a velocity that does depend on the speed. In this section we separate the two: we change the parameter so that the speed is 1, and the parameter becomes the distance along the curve.

::: definition def:reparametrization (Reparametrization)
Let $\boldsymbol{\gamma} \colon I \to \mathbb{R}^n$ be a curve of class $C^1$ and let $\varphi \colon J \to I$ be a bijection between intervals, of class $C^1$, with $\varphi'(u) \ne 0$ for each $u \in J$. The curve $\boldsymbol{\delta} = \boldsymbol{\gamma} \circ \varphi \colon J \to \mathbb{R}^n$ is a **reparametrization** of $\boldsymbol{\gamma}$. It keeps the direction if $\varphi' > 0$ and reverses it if $\varphi' < 0$.
:::

::: lean def:reparametrization
:::

The two curves have the same trace. By the chain rule the velocity of $\boldsymbol{\delta}$ is $\boldsymbol{\delta}'(u) = \varphi'(u) \, \boldsymbol{\gamma}'(\varphi(u))$, a multiple of the velocity of $\boldsymbol{\gamma}$ at the same point. So the tangent line does not change, and a reparametrization of a regular curve is regular. Since $\varphi'$ is continuous and never 0, it has one sign on $J$ by the intermediate value theorem.

::: proposition prop:cur-length-invariant (Length does not depend on the parameter)
A reparametrization $\boldsymbol{\delta} = \boldsymbol{\gamma} \circ \varphi$ of a curve $\boldsymbol{\gamma}$ of class $C^1$ on a closed interval has the same length as $\boldsymbol{\gamma}$.
:::

::: proof
Let $\varphi \colon [c, d] \to [a, b]$ keep the direction, so $\varphi' > 0$, $\varphi(c) = a$ and $\varphi(d) = b$. By @thm:arc-length-integral and the substitution rule of N1 (@thm:substitution),
$$ L(\boldsymbol{\delta}) = \int_c^d \lVert \boldsymbol{\gamma}'(\varphi(u)) \rVert \, \varphi'(u) \, du = \int_a^b \lVert \boldsymbol{\gamma}'(t) \rVert \, dt = L(\boldsymbol{\gamma}) . $$
If $\varphi' < 0$ then $|\varphi'| = -\varphi'$, the ends change places, and the same computation gives the same result.
:::

::: lean prop:cur-length-invariant
:::

## The arc length function

Let $\boldsymbol{\gamma} \colon [a, b] \to \mathbb{R}^n$ be a regular curve. Its **arc length function** measures the distance along the curve from the start:
$$ s(t) = \int_a^t \lVert \boldsymbol{\gamma}'(u) \rVert \, du , \qquad a \le t \le b . $$ {#eq:cur-arc-length-function}
By @thm:arc-length-integral, $s(t)$ is the length of $\boldsymbol{\gamma}$ on $[a, t]$. The first fundamental theorem of N1 (@thm:ftc-first) gives $s'(t) = \lVert \boldsymbol{\gamma}'(t) \rVert$, and this is positive since the curve is regular. So $s$ increases from $s(a) = 0$ to $s(b) = L$, the length of the curve.

::: definition def:unit-speed (Unit speed)
A curve $\boldsymbol{\beta}$ of class $C^1$ has **unit speed**, or is parametrized by arc length, if $\lVert \boldsymbol{\beta}'(s) \rVert = 1$ for each $s$.
:::

::: lean def:unit-speed
:::

For a curve of unit speed on $[0, L]$, the length of the piece from $s_0$ to $s_1$ is $\int_{s_0}^{s_1} 1 \, ds = s_1 - s_0$. The parameter is then the distance along the curve, as the mile markers along a road.

::: theorem thm:arc-length-parametrization (Reparametrization by arc length) {lean="none: the proof needs a C^1 inverse of the arc length function, and it is long"}
Let $\boldsymbol{\gamma} \colon [a, b] \to \mathbb{R}^n$ be a regular curve of length $L$, and let $s$ be its arc length function. Then $s$ is a bijection from $[a, b]$ to $[0, L]$ with an inverse $t = s^{-1}$ of class $C^1$, and the reparametrization
$$ \boldsymbol{\beta}(\sigma) = \boldsymbol{\gamma}(t(\sigma)) , \qquad 0 \le \sigma \le L , $$
has unit speed.
:::

::: proof
The function $s$ is continuous and increasing, since $s' > 0$, so it is a bijection from $[a, b]$ onto $[0, L]$. By the theorem on inverse functions (@thm:inverse-derivative) its inverse $t$ is differentiable with
$$ t'(\sigma) = \frac{1}{s'(t(\sigma))} = \frac{1}{\lVert \boldsymbol{\gamma}'(t(\sigma)) \rVert} , $$
which is continuous as a composition of continuous functions. So $t$ is of class $C^1$ and $t' > 0$, and $\boldsymbol{\beta}$ is a reparametrization that keeps the direction. By the chain rule,
$$ \lVert \boldsymbol{\beta}'(\sigma) \rVert = \lVert \boldsymbol{\gamma}'(t(\sigma)) \rVert \, t'(\sigma) = 1 . $$
:::

The new parameter $\sigma$ is $s(t)$, the distance from the start, and from now on we write $s$ for it too. A regular curve has one parametrization by arc length for each choice of start and direction: @exr:cur-unit-speed-unique shows that two unit speed parametrizations of the same curve differ by $s \mapsto \pm s + c$.

::: example ex:cur-arc-length-examples (Curves by arc length)
1. The circle $(r\cos t, r\sin t)$ has the speed $r$, so $s = rt$ and $\boldsymbol{\beta}(s) = (r\cos(s/r), r\sin(s/r))$.
2. The helix $(r\cos t, r\sin t, ct)$ has the speed $w = \sqrt{r^2 + c^2}$, so $s = wt$ and $\boldsymbol{\beta}(s) = \big( r\cos(s/w), \, r\sin(s/w), \, cs/w \big)$.
3. The spiral $\boldsymbol{\gamma}(t) = (e^t\cos t, e^t\sin t)$ has the speed $\sqrt{2} \, e^t$, so $s(t) = \sqrt{2}(e^t - 1)$ from $t = 0$. The inverse is $t = \ln(1 + s/\sqrt{2})$, and $\boldsymbol{\beta}(s) = (1 + s/\sqrt{2}) \big( \cos\ln(1 + s/\sqrt{2}), \, \sin\ln(1 + s/\sqrt{2}) \big)$.
:::

::: pitfall pit:cur-arc-length-explicit (The arc length parameter is rarely explicit)
For the parabola $(t, t^2)$ the arc length function is $s(t) = \tfrac{1}{2} t\sqrt{1 + 4t^2} + \tfrac{1}{4}\ln\big(2t + \sqrt{1 + 4t^2}\big)$, and no formula of elementary functions inverts it. For the ellipse the function $s$ is itself not elementary. So in examples we compute with the given parameter, and we use the arc length parameter in definitions and proofs. The next section defines the curvature with the arc length parameter and then gives formulas for any parameter.
:::

::: remark rem:cur-regular-needed (Why the curve must be regular)
The curve $\boldsymbol{\gamma}(t) = (t^3, t^3)$ on $[-1, 1]$ traces a segment of the diagonal, and its velocity $(3t^2, 3t^2)$ is $\mathbf{0}$ at $t = 0$. Its arc length function from $t = 0$ is $s = \sqrt{2} \, t^3$, so $t = (s/\sqrt{2})^{1/3}$, which has no derivative at $s = 0$. The unit speed parametrization $(s/\sqrt{2}, s/\sqrt{2})$ still exists here, but it is not a reparametrization in the sense of @def:reparametrization. For the cycloid, which stops at its cusps, the unit tangent jumps there, and no unit speed parametrization of class $C^1$ exists near a cusp.
:::

::: check chk:cur-arc-parameter
1. Find the arc length function of the curve $(3\cos t, 3\sin t, 4t)$ from $t = 0$ and its parametrization by arc length.
2. Is $\boldsymbol{\gamma}(t) = (\cos t^2, \sin t^2)$, $t \ge 0$, a reparametrization of the circle $(\cos u, \sin u)$, $u \ge 0$? Is it regular?
:::
