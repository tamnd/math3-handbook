---
title: Smoothing, and the direction of time
---

## Solutions are smooth

By @thm:pht-cauchy the solution $K_t * g$ is smooth for $t > 0$, even when $g$ has jumps. This is not an accident of the formula. Every solution in a small piece of space and time is smooth, whatever happens outside.

::: definition def:pht-smoothing (Smoothing effect)
An equation of evolution has a **smoothing effect** if its solutions have derivatives of all orders at each time $t > 0$, also when their data at $t = 0$ are not smooth.
:::

The transport equation has no such effect: it moves a corner and keeps it.

::: proposition prop:pht-interior (Smoothness inside)
Let $U \subset \mathbb{R}^n$ be open, and let $u$ have continuous derivatives $u_t$, $u_{x_i}$, $u_{x_i x_j}$ on $U \times (0, T]$ with $u_t = \Delta u$ there.

1. $u$ has continuous partial derivatives of all orders on $U \times (0, T]$.
2. For each $t \in (0, T]$ the function $x \mapsto u(x, t)$ is analytic on $U$: near each point it is the sum of its Taylor series.
:::

::: proof
The plan. Step 1 multiplies $u$ by a cut-off function and writes the product as an integral of the heat kernel. Step 2 sees that the singularity of the kernel is never met, so we may differentiate. Step 3 lets $x$ become complex and uses Cauchy's estimates.

Step 1. Fix $(x_0, t_0)$ with $x_0 \in U$ and $0 < t_0 \le T$. Choose $r > 0$ such that the closed ball $|x - x_0| \le 3r$ lies in $U$, and put $t_1 = \frac{t_0}{4}$, $t_2 = \frac{t_0}{2}$. Take smooth functions $\eta(y)$, which is $1$ for $|y - x_0| \le 2r$ and $0$ for $|y - x_0| \ge 3r$, and $\theta(s)$, which is $0$ for $s \le t_1$ and $1$ for $s \ge t_2$. They exist. Let $\varphi$ be a mollifier (@def:lsp-mollifier). For $\eta$ take $\mathbf{1}_A * \varphi_{r/2}$, where $A$ is the ball $|y - x_0| \le \frac52 r$. For $\theta$ take $\mathbf{1}_I * \varphi_{t_0/8}$ in one dimension, where $I = [\frac38 t_0, 2T]$, and use it for $s \le T$. Both are smooth by the text after @prop:lsp-mollify. Let $\zeta(y, s) = \eta(y) \theta(s)$ and $v = \zeta u$, with $v = 0$ where $\zeta = 0$. Then
$$ v_s - \Delta v = \zeta_s u - 2 \nabla\zeta \cdot \nabla u - u \Delta\zeta = F(y, s) , $$ {#eq:pht-cutoff}
since $u_s = \Delta u$. The function $F$ is continuous on $\mathbb{R}^n \times [0, T]$ and $0$ outside a compact subset of $U \times (0, T]$, so it is bounded. It is also $0$ where $\zeta$ is constant, in particular for $|y - x_0| < 2r$ and $s > t_2$.

Fix $x$ and $0 < t \le T$, and for $0 \le s < t$ let $G(s) = \int K_{t-s}(x - y) v(y, s) \, dy$. The integral is over the ball $|y - x_0| \le 3r$, and the integrand has a continuous derivative in $s$. So by @thm:mct-parameter-derivative
$$ G'(s) = \int_{\mathbb{R}^n} \big( -\Delta K_{t-s}(x - y) \, v + K_{t-s}(x - y) \, v_s \big) \, dy = \int_{\mathbb{R}^n} K_{t-s}(x - y) F(y, s) \, dy . $$
In the last step we moved the Laplacian to $v$ by two integrations by parts, with no boundary terms since $v = 0$ near the edge of the ball. Now $G(0) = 0$. For $s \to t$ the bound @eq:pht-near-far for the bounded, uniformly continuous function $v$ gives $G(s) \to v(x, t)$. The function $G'$ is bounded by $\sup |F|$. So
$$ v(x, t) = \int_0^t \int_{\mathbb{R}^n} K_{t-s}(x - y) F(y, s) \, dy \, ds . $$ {#eq:pht-representation}

Step 2. Let $K(z, \tau) = K_\tau(z)$ for $\tau > 0$ and $K(z, \tau) = 0$ for $\tau \le 0$. This function is smooth on $\mathbb{R}^n \times \mathbb{R}$ without the origin. Only the points $(z, 0)$ with $z \ne 0$ need a reason. Near such a point each derivative for $\tau > 0$ is a finite sum of terms $q(z) \tau^{-l} e^{-|z|^2/(4\tau)}$ with polynomials $q$ and exponents $l$, and these tend to $0$ as $\tau \to 0$ (@lem:tay-exp-small).

Now let $|x - x_0| < r$ and $\frac34 t_0 < t \le T$. If $F(y, s) \ne 0$, then $|y - x_0| \ge 2r$ or $s \le t_2$. So
$$ |x - y| \ge r \qquad \text{or} \qquad t - s \ge \tfrac14 t_0 . $$ {#eq:pht-gap}
The point $(x - y, t - s)$ stays in a compact set that does not contain the origin. There all the derivatives of $K$ are bounded. So we may differentiate
$$ v(x, t) = \int_0^T \int_{\mathbb{R}^n} K(x - y, t - s) F(y, s) \, dy \, ds $$
under the integral as often as we like, and the results are continuous. For these $(x, t)$ we have $v = u$. This proves part 1.

Step 3. Let $t = t_0$, and replace $x$ by a point $z = x + ix' \in \mathbb{C}^n$ with $|x - x_0| < r$ and $|x'| < \frac r2$. In the kernel we replace $|x - y|^2$ by $\sum_j (z_j - y_j)^2$, whose real part is $|x - y|^2 - |x'|^2$. By @eq:pht-gap we have two cases. If $|x - y| \ge r$, the real part is at least $\frac34 r^2$, and with $\tau = t_0 - s$ the kernel is at most $(4\pi\tau)^{-n/2} e^{-3r^2/(16\tau)}$, which is bounded for $\tau > 0$. If $\tau \ge \frac14 t_0$, it is at most $(\pi t_0)^{-n/2} e^{r^2/(4t_0)}$. So the integral over $(y, s)$ converges for all these $z$. It is a bounded function $V(z)$, say $|V| \le C$, continuous in $z$ and holomorphic in each $z_j$ (@prop:cif-integral-holomorphic). For real $z$ it is $u(z, t_0)$.

Let $\rho > 0$ with $\rho\sqrt n < \frac r2$. For real $x$ with $|x - x_0| < \frac r2$ all $z$ with $|z_j - x_j| \le \rho$ are allowed. Cauchy's estimate (@thm:cif-estimates), used in one variable after the other, gives
$$ |D^\alpha u(x, t_0)| \le C \, \alpha! \, \rho^{-|\alpha|} $$ {#eq:pht-analytic-bound}
for each multi-index $\alpha$. By Taylor's formula at $x_0$ (@thm:taylor-higher-order-rn), the remainder after the terms of the order less than $m$ at $x_0 + h$ is at most $C\rho^{-m} \sum_{|\alpha| = m} |h^\alpha| \le C\big( \frac{n|h|}{\rho} \big)^m$. For $|h| < \frac\rho n$ this tends to $0$ as $m \to \infty$. This is part 2.
:::

In $t$ the solution is smooth but not analytic in general. Tychonoff's example shows it: $u(0, t) = \varphi(t)$ has the Taylor series $0$ at $t = 0$, and it is not $0$ for $t > 0$. The kernel says the same in another way. For $x \ne 0$ the function $K_t(x)$, continued by $0$ for $t \le 0$, is smooth in $t$ and not analytic at $t = 0$.

For bounded data one also has bounds. The integral of $|\partial_{x_i} K_t|$ is $\frac{1}{\sqrt{\pi t}}$ (@eq:pht-kernel-gradient), so the solution of @thm:pht-cauchy satisfies
$$ |u_{x_i}(x, t)| \le \frac{\sup |g|}{\sqrt{\pi t}} . $$ {#eq:pht-gradient}
The slope may be infinite at the start, but it is finite at once and gets smaller.

## Time does not run backward

Suppose that we know the temperature $h$ at the time $T$ and ask for the past. We want a solution on $\mathbb{R}^n \times (0, T]$ with $u(\cdot, T) = h$. By part 2 of @prop:pht-interior, $h$ must be analytic. So if $h$ has a corner, or is $0$ on an open set but not everywhere, there is no past at all, on no time interval, however short.

If a past exists, a small error in $h$ can make a huge error in it.

::: example ex:pht-backward (An error backward in time)
At the time $t = \frac12$ the true temperature is $e^{-1/2} \cos x$. A thermometer shows
$$ e^{-1/2} \cos x + 0.001 \cos 4x . $$
Both functions have a past, since $e^{-\omega^2 t} \cos \omega x$ is a solution. The first one comes from $\cos x$ at $t = 0$. The second one comes from
$$ \cos x + 0.001 \, e^{8} \cos 4x = \cos x + 2.98 \cos 4x . $$
In half a unit of time, backward, the error has grown by the factor $e^8 = 2981$. @fig:pht-backward shows both. With an error of the frequency $8$ in place of $4$ the factor would be $e^{32} = 7.9 \cdot 10^{13}$.
:::

::: figure fig:pht-backward {fig=n9-pht-backward width=0.95}
(a) The two temperatures $e^{-1/2} \cos x$ and $e^{-1/2} \cos x + 0.001 \cos 4x$ at $t = \frac12$. The curves cannot be told apart. (b) The temperatures at $t = 0$ from which they come: $\cos x$ (thin) and $\cos x + 2.98 \cos 4x$ (thick).
:::

So the backward problem is not well posed in any norm that sees only a finite number of derivatives. Forward, the equation forgets the short waves, and nobody can get them back from inexact data. In Newton's law of motion with a force that depends on the position, $t \to -t$ gives an equation of the same form. Here it changes $u_t = \Delta u$ to $u_t = -\Delta u$, a different equation. The heat equation knows the direction of time.

On a bounded set with the values $0$ at the edge the past is at least unique when it exists. Chapter 8 proves this with an energy, as in [@evans2010, Section 2.3]. In practice, one who sharpens a blurred picture solves the heat equation backward. One must then add a condition that keeps the short waves small.

::: check chk:pht-smoothing
1. Is there a solution of $u_t = u_{xx}$ on $\mathbb{R} \times (0, 1]$ with $u(x, 1) = |x|$? And with $u(x, 1) = x^2$?
2. In the proof of @prop:pht-interior, why is $F(y, s) = 0$ for $|y - x_0| < 2r$ and $s > t_2$?
3. An error $\varepsilon \cos 10x$ is made at the time $t = 0.1$. How large is it at $t = 0$?
:::
