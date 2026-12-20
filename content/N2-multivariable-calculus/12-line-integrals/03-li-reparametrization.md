---
title: Changing the parameter
---

A curve is a map, but in most problems we care about the path it traces and the direction in which it runs. The circle $(\cos t, \sin t)$ for $0 \le t \le 2\pi$ and the circle $(\cos 2u, \sin 2u)$ for $0 \le u \le \pi$ trace the same path in the same direction, at different speeds. This section shows that a line integral does not see the speed. It sees the direction only through a sign.

## Reparametrization

Recall from @def:reparametrization that a reparametrization of $\boldsymbol{\gamma} \colon [a, b] \to \mathbb{R}^n$ is a curve $\boldsymbol{\delta} = \boldsymbol{\gamma} \circ \varphi$, where $\varphi \colon [c, d] \to [a, b]$ is a bijection of class $C^1$ with $\varphi'(u) \ne 0$ for all $u$. Since $\varphi'$ is continuous and never 0, it has one sign on all of $[c, d]$.

- If $\varphi' > 0$, then $\varphi$ is increasing, $\varphi(c) = a$ and $\varphi(d) = b$. We say that $\varphi$ keeps the direction.
- If $\varphi' < 0$, then $\varphi$ is decreasing, $\varphi(c) = b$ and $\varphi(d) = a$. We say that $\varphi$ reverses the direction.

The reversed curve $-\boldsymbol{\gamma}$ of @sec:li-integrals is the reparametrization with $\varphi(t) = a + b - t$, which reverses the direction. For a piecewise smooth curve, $\varphi$ maps the partition points of $\boldsymbol{\delta}$ to the partition points of $\boldsymbol{\gamma}$, and $\boldsymbol{\delta}$ is again piecewise smooth.

::: theorem thm:line-integral-reparametrization (Line integrals and reparametrization)
Let $\boldsymbol{\gamma} \colon [a, b] \to \mathbb{R}^n$ be piecewise smooth, let $\boldsymbol{\delta} = \boldsymbol{\gamma} \circ \varphi$ be a reparametrization, and let $\mathbf{F}$ and $f$ be continuous on an open set that contains the trace.

1. If $\varphi$ keeps the direction, then $\int_{\boldsymbol{\delta}} \mathbf{F} \cdot d\mathbf{r} = \int_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r}$.
2. If $\varphi$ reverses the direction, then $\int_{\boldsymbol{\delta}} \mathbf{F} \cdot d\mathbf{r} = -\int_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r}$. In particular $\int_{-\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r} = -\int_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r}$.
3. In both cases $\int_{\boldsymbol{\delta}} f \, ds = \int_{\boldsymbol{\gamma}} f \, ds$.
:::

::: proof
It is sufficient to prove the theorem for one smooth piece, and then add the pieces. So let $\boldsymbol{\gamma}$ be of class $C^1$ on $[a, b]$. By the chain rule $\boldsymbol{\delta}'(u) = \boldsymbol{\gamma}'(\varphi(u)) \, \varphi'(u)$, so
$$ \int_{\boldsymbol{\delta}} \mathbf{F} \cdot d\mathbf{r} = \int_c^d \mathbf{F}(\boldsymbol{\gamma}(\varphi(u))) \cdot \boldsymbol{\gamma}'(\varphi(u)) \, \varphi'(u) \, du . $$
Let $g(t) = \mathbf{F}(\boldsymbol{\gamma}(t)) \cdot \boldsymbol{\gamma}'(t)$, a continuous function on $[a, b]$. The integral is $\int_c^d g(\varphi(u)) \, \varphi'(u) \, du$, and by the substitution rule (@thm:substitution) it is equal to $\int_{\varphi(c)}^{\varphi(d)} g(t) \, dt$.

If $\varphi$ keeps the direction, the limits are $a$ and $b$, and we get $\int_a^b g(t) \, dt = \int_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r}$. If $\varphi$ reverses the direction, the limits are $b$ and $a$, and we get $\int_b^a g(t) \, dt = -\int_a^b g(t) \, dt$. This proves parts 1 and 2.

For part 3 the integrand is $f(\boldsymbol{\gamma}(\varphi(u))) \, \lVert \boldsymbol{\gamma}'(\varphi(u)) \rVert \, |\varphi'(u)|$, with the absolute value of $\varphi'$. If $\varphi' > 0$, the substitution gives $\int_a^b f(\boldsymbol{\gamma}(t)) \lVert \boldsymbol{\gamma}'(t) \rVert \, dt$. If $\varphi' < 0$, then $|\varphi'| = -\varphi'$, and the substitution gives $-\int_b^a$ of the same function, which is again $\int_a^b$.
:::

::: lean thm:line-integral-reparametrization
:::

So the line integral of a vector field depends on the trace and on a direction, which we call an orientation of the curve. The line integral of a function depends on the trace only. @fig:li-reversal shows the reason. When the direction changes, each velocity vector turns around and each dot product $\mathbf{F} \cdot \boldsymbol{\gamma}'$ changes sign, but the speed $\lVert \boldsymbol{\gamma}' \rVert$ stays the same.

::: figure fig:li-reversal {fig=n2-reversal width=0.85}
The rotation field $\mathbf{F}(x, y) = (-y, x)$ along the upper half of the unit circle, run in the two directions. At three points the velocity (short, black) and the field (long, coloured) start at the curve. On the left the curve runs counterclockwise from $(1, 0)$ to $(-1, 0)$, each velocity points along $\mathbf{F}$, and the line integral is $\pi$. On the right the same half circle runs clockwise, each velocity points against $\mathbf{F}$, and the line integral is $-\pi$.
:::

::: example ex:li-speed-free (Speed does not matter)
Let $\mathbf{F}(x, y) = (-y, x)$ and let $\boldsymbol{\delta}(u) = (\cos u^2, \sin u^2)$ for $0 \le u \le \sqrt{\pi}$. This runs along the upper half circle with the speed $2u$, slowly at the start and fast at the end. Then $\boldsymbol{\delta}'(u) = 2u(-\sin u^2, \cos u^2)$ and $\mathbf{F}(\boldsymbol{\delta}(u)) \cdot \boldsymbol{\delta}'(u) = 2u$, so
$$ \int_{\boldsymbol{\delta}} \mathbf{F} \cdot d\mathbf{r} = \int_0^{\sqrt{\pi}} 2u \, du = \pi , $$
the same value as for $(\cos t, \sin t)$ with $0 \le t \le \pi$ in @fig:li-reversal.
:::

## Oriented paths and sums

Because of @thm:line-integral-reparametrization we can give a curve by its trace and its direction, and we do not need to name a parameter. "The segment from $\mathbf{p}$ to $\mathbf{q}$" means any parametrization in that direction. We use $\boldsymbol{\gamma}(t) = \mathbf{p} + t(\mathbf{q} - \mathbf{p})$ for $0 \le t \le 1$. "The unit circle, counterclockwise" means $(\cos t, \sin t)$ for $0 \le t \le 2\pi$, or any parametrization that runs once around in the same direction. For a closed curve we sometimes write $\oint_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r}$ to show that the curve is closed.

With @prop:li-rules, the integral along a path made of pieces is the sum of the integrals along the pieces, each with its own direction. A path that goes along a piece and then back along the same piece adds nothing, by part 2 of the theorem.

::: example ex:li-square (Around a square)
Let $\boldsymbol{\gamma}$ run counterclockwise around the boundary of the square $[0, 1]^2$, and let $\mathbf{F}(x, y) = (-y, x)$. The four sides and their integrals are as follows.

- Bottom, $(t, 0)$ for $0 \le t \le 1$: $\mathbf{F} = (0, t)$ and $\boldsymbol{\gamma}' = (1, 0)$, so the integral is 0.
- Right, $(1, t)$ for $0 \le t \le 1$: $\mathbf{F} = (-t, 1)$ and $\boldsymbol{\gamma}' = (0, 1)$, so the integral is 1.
- Top, from $(1, 1)$ to $(0, 1)$, which is the reversed curve of $(t, 1)$ for $0 \le t \le 1$. On $(t, 1)$, $\mathbf{F} = (-1, t)$ and the velocity is $(1, 0)$, so the integral is $-1$, and on the top side it is $+1$.
- Left, from $(0, 1)$ to $(0, 0)$, the reversed curve of $(0, t)$. On $(0, t)$, $\mathbf{F} = (-t, 0)$ and the velocity is $(0, 1)$, so the integral is 0.

The sum is 2, which is twice the area of the square. @sec:li-winding and the next chapter explain this.
:::

::: pitfall pit:li-not-reparametrization
Two curves with the same trace are not always reparametrizations of each other. The curve $(\cos t, \sin t)$ for $0 \le t \le 4\pi$ runs twice around the circle, and the line integral of $(-y, x)$ along it is $4\pi$, not $2\pi$. The map $t \mapsto 2t$ from $[0, 2\pi]$ to $[0, 4\pi]$ does not make the two curves equal. The rule "the integral depends only on the trace and the direction" is for curves that run once along their trace.
:::

::: check chk:li-reparametrization
1. Let $\boldsymbol{\gamma}$ be the segment from $(0, 0)$ to $(1, 1)$ and $\mathbf{F}(x, y) = (y^2, x)$. Use @ex:li-two-paths to find the line integral along the segment from $(1, 1)$ to $(0, 0)$.
2. Is the line integral of $f(x, y) = x^2$ with respect to arc length along the segment from $(1, 0)$ to $(0, 1)$ the same as along the segment from $(0, 1)$ to $(1, 0)$?
3. Let $\boldsymbol{\gamma}$ be a closed curve. A different start point on the same closed curve, with the same direction, gives the same line integral. Why?
:::
