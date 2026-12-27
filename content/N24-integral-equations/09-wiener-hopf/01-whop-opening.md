---
title: A half-line with no far end
---

A particle starts at a point $x > 0$ of the line. At each point that it visits it stops with the probability $\frac14$. Otherwise it jumps by a random distance $t$ with the density $\frac12 e^{-|t|}$, to the left or to the right. A particle that lands at a point $x < 0$ is lost. Let $u(x)$ be the mean number of points $\ge 0$ that the particle visits, with the start as the first one. After the first jump the count starts again from the new point, so
$$ u(x) = 1 + \lambda \int_0^\infty e^{-|x - y|} \, u(y) \, dy , \qquad x > 0 , $$ {#eq:whop-opening}
with $\lambda = \frac34 \cdot \frac12 = \frac38$. We study this equation for each real $\lambda$. It is an integral equation with a kernel that depends only on $x - y$, but the interval has only one end.

::: example ex:whop-opening (The solution for λ = 3/8)
We try $u(x) = 4 - 2e^{-x/2}$ at $x = 0$. The left side is 2. The right side is
$$ 1 + \tfrac38 \int_0^\infty e^{-y} \big( 4 - 2e^{-y/2} \big) \, dy = 1 + \tfrac38 \Big( 4 - \frac{2}{3/2} \Big) = 1 + \tfrac38 \cdot \tfrac83 = 2 . $$
The function satisfies the equation at each other $x$ as well (@exr:whop-check-solution). Some of its values are here.

| $x$ | 0 | 1 | 2 | 4 | 8 |
| --- | --- | --- | --- | --- | --- |
| $u(x)$ | 2 | 2.7869 | 3.2642 | 3.7293 | 3.9634 |

Without an edge, the particle is never lost at an end. It visits $n$ points or more with the probability $\big( \frac34 \big)^{n-1}$, so the mean number is $\frac{1}{1 - 3/4} = 4$. This is the constant solution of the equation on the whole line, because $\int_{-\infty}^\infty e^{-|x-y|} \, dy = 2$ and $4 = 1 + \frac38 \cdot 2 \cdot 4$.
:::

Far from the edge $u$ is close to 4, the value for the whole line. At the edge it is half of this. The difference is $2e^{-x/2}$, so it decreases by the factor $e$ over the length 2 (@fig:whop-edge). The edge is felt over a length of about 2, although the kernel $e^{-|x-y|}$ has the length 1.

## An equation with derivatives

For this kernel we can find all solutions by hand. Let $u$ be bounded, and let
$$ v(x) = \int_0^\infty e^{-|x-y|} \, u(y) \, dy = e^{-x} \int_0^x e^y \, u(y) \, dy + e^x \int_x^\infty e^{-y} \, u(y) \, dy . $$
If $u$ is continuous, two derivatives give $v'' = v - 2u$. At the edge $v'(0) = v(0)$, because both are $\int_0^\infty e^{-y} u(y) \, dy$. A solution of @eq:whop-opening is $u = 1 + \lambda v$, so it is continuous and satisfies
$$ u'' = (1 - 2\lambda) \, u - 1 , \qquad u'(0) = u(0) - 1 . $$ {#eq:whop-opening-ode}
Conversely, let $u$ be a bounded solution of @eq:whop-opening-ode, and let $w = u - 1 - \lambda v$. Then $w'' = (1 - 2\lambda)u - 1 - \lambda v + 2\lambda u = w$ and $w'(0) = w(0)$. So $w$ is a multiple of $e^x$. Since $w$ is bounded, $w = 0$, and $u$ solves the integral equation.

*The case $\lambda < \frac12$.* With $b = \sqrt{1 - 2\lambda}$ the bounded solutions of the differential equation are $\frac{1}{b^2} + Ce^{-bx}$. The condition at 0 is $-bC = \frac{1}{b^2} + C - 1$. So there is exactly one bounded solution:
$$ u(x) = \frac{1}{b^2} - \Big( \frac{1}{b^2} - \frac1b \Big) e^{-bx} , \qquad u(0) = \frac1b , \quad u(\infty) = \frac{1}{b^2} . $$ {#eq:whop-opening-solution}
For $\lambda = \frac38$ we have $b = \frac12$.

*The case $\lambda = \frac12$.* The particle never stops. On the whole line the mean number of visits is infinite. On the half-line the solutions of the differential equation are $-\frac{x^2}{2} + ax + a + 1$, and none of them is bounded. The equation without the term 1 has the solution $1 + x$, which grows.

*The case $\lambda > \frac12$.* With $\beta = \sqrt{2\lambda - 1}$ the equation without the term 1 has the bounded solution
$$ u(x) = \sin \beta x + \beta \cos \beta x , $$ {#eq:whop-opening-wave}
because $u'(0) = \beta = u(0)$ and $u'' = -\beta^2 u$. So a bounded solution of @eq:whop-opening is never unique.

## Three numbers to explain

Three numbers describe the solution for $\lambda = \frac38$: the limit 4, the value 2 at the edge, and the rate $\frac12$ of the exponential function. We found them with a differential equation, and this works only for kernels like $e^{-|x|}$. This chapter finds the limit and the edge value for other integrable kernels $k(x - y)$ too, and the rates if the kernel is a sum of exponential functions. All three numbers come from one function, the *symbol*
$$ \sigma(\omega) = 1 - \int_{-\infty}^\infty k(x) \, e^{i\omega x} \, dx , \qquad \omega \in \mathbb{R} . $$
For $k(x) = \frac38 e^{-|x|}$ it is $\sigma(\omega) = \frac{\omega^2 + 1/4}{\omega^2 + 1}$. The limit is $\frac{1}{\sigma(0)} = 4$, and this is a fact about the whole line. The zeros of $\sigma$ are $\pm \frac i2$, and they give the rate $\frac12$. The value at the edge is $\frac{1}{\sqrt{\sigma(0)}} = 2$. This last rule is not easy to guess. It holds for each real even kernel with $\int |k| \, dx < 1$, and @prop:whop-constant proves it.

The three cases are visible in the symbol too. For $\lambda < \frac12$ it is positive on the real line. For $\lambda = \frac12$ it is 0 at $\omega = 0$, and for $\lambda > \frac12$ it is 0 at $\omega = \pm\beta$, the frequency of the wave @eq:whop-opening-wave.

::: check chk:whop-opening
1. The particle now stops at each point with the probability $\frac19$. Find $\lambda$, $u(0)$ and $u(\infty)$.
2. For which $\lambda < 0$ is the value of $u$ at the edge equal to 3 times the limit $u(\infty)$?
3. Why is $1 + x$ a solution of @eq:whop-opening without the term 1 for $\lambda = \frac12$?
:::
