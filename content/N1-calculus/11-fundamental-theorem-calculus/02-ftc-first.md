---
title: The first form of the fundamental theorem
---

@fig:ftc-strip shows why $F' = f$. When $x$ moves to $x + h$, the integral function gains the strip
$$ F(x + h) - F(x) = \int_x^{x + h} f(t) \, dt . $$
If $f$ is continuous at $x$ and $h$ is small, then $f(t)$ is close to $f(x)$ on the strip. The strip is then close to a rectangle of width $h$ and height $f(x)$, and the difference quotient $\big( F(x + h) - F(x) \big)/h$ is close to $f(x)$.

::: figure fig:ftc-strip {fig=n1-ftc-strip width=0.8}
The strip under $f(t) = 0.6 + 0.8t - 0.15t^2$ from $x = 1.4$ to $x + h = 2.1$, with $h = 0.7$ large enough for the parts to show. The strip has the area $F(x + h) - F(x) = 1.07415$, and the dashed rectangle of height $f(x) = 1.426$ has the area $f(x) h = 0.9982$. The difference is the thin region above the rectangle, and it becomes small compared with $h$ as $h \to 0$.
:::

::: theorem thm:ftc-first (Fundamental theorem of calculus, first form)
Let $f$ be integrable on $[a, b]$, and let $F(x) = \int_a^x f$ be its integral function. If $f$ is continuous at a point $c \in [a, b]$, then $F$ is differentiable at $c$ and
$$ F'(c) = f(c) . $$
At $c = a$ and $c = b$ the derivative is the one-sided derivative of @def:differentiable-on.
:::

::: proof
Let $h \ne 0$ with $c + h \in [a, b]$. By additivity in the form @eq:ri-additivity-any-order, $F(c + h) - F(c) = \int_c^{c + h} f$, also for $h < 0$. The constant $f(c)$ has the integral $\int_c^{c + h} f(c) \, dt = f(c) h$, so
$$ \frac{F(c + h) - F(c)}{h} - f(c) = \frac1h \int_c^{c + h} \big( f(t) - f(c) \big) \, dt . $$ {#eq:ftc-quotient}
Let $\varepsilon > 0$. Since $f$ is continuous at $c$, there is a $\delta > 0$ with $|f(t) - f(c)| < \varepsilon$ for all $t \in [a, b]$ with $|t - c| < \delta$. Let $0 < |h| < \delta$. Each $t$ between $c$ and $c + h$ has $|t - c| \le |h| < \delta$, so on that interval $-\varepsilon < f(t) - f(c) < \varepsilon$. The interval has the length $|h|$, and @eq:ri-integral-bounds gives
$$ \Big| \int_c^{c + h} \big( f(t) - f(c) \big) \, dt \Big| \le \varepsilon |h| . $$
With @eq:ftc-quotient, the difference quotient differs from $f(c)$ by at most $\varepsilon$. This holds for each $h$ with $0 < |h| < \delta$, so the limit of the difference quotient as $h \to 0$ is $f(c)$. At $c = a$ only $h > 0$ occurs, and at $c = b$ only $h < 0$, which gives the one-sided derivatives.
:::

::: lean thm:ftc-first
:::

::: corollary cor:ftc-continuous (Continuous integrands)
If $f$ is continuous on $[a, b]$, then its integral function $F$ is differentiable on $[a, b]$, and $F' = f$.
:::

::: lean cor:ftc-continuous
:::

So integration makes a function smoother by one step. An integrable function gives a continuous $F$ (@prop:integral-function-continuous), and a continuous function gives a differentiable $F$ with a continuous derivative. On an open interval, a function of class $C^k$ has integral functions of class $C^{k+1}$ (@def:class-ck).

## Points of discontinuity

The theorem says nothing at a point where $f$ is not continuous. @fig:ftc-chain shows what can happen at a jump.

::: figure fig:ftc-chain {fig=n1-ftc-chain width=1}
(a) The function $f(t) = 0.5 + 0.5t$ for $t < 2$ and $f(t) = 0.5$ for $t \ge 2$ on $[0, 4]$, with a jump at 2. (b) Its integral function $F$, with $F(x) = 0.5x + 0.25x^2$ for $x \le 2$ and $F(x) = 2 + 0.5(x - 2)$ for $x \ge 2$. (c) The derivative of $F$, which agrees with $f$ except at 2. There the left derivative is $1.5$ and the right derivative is $0.5$, so $F'(2)$ does not exist.
:::

At the jump the strip of @fig:ftc-strip has a height close to $1.5$ on the left of 2 and close to $0.5$ on the right, so the two one-sided difference quotients have different limits. @exr:ftc-jumps proves this in general. A change of $f$ at one point, on the other hand, changes no integral (@exr:ri-change-one-point), so it does not change $F$ at all.

::: example ex:ftc-one-point (A derivative that is not the integrand)
Let $f(0) = 1$ and $f(t) = 0$ for $t \ne 0$, on $[-1, 1]$. Then $F(x) = \int_{-1}^x f = 0$ for all $x$, so $F'(0) = 0 \ne f(0)$. The function $F$ is differentiable at 0, but its derivative there is not $f(0)$. The first form needs continuity at the point.
:::

## Limits that depend on $x$

With the chain rule (@thm:chain-rule), the first form also differentiates integrals whose limits are functions of $x$.

::: example ex:ftc-variable-limit (An upper limit $x^2$)
Let $G(x) = \int_0^{x^2} \sqrt{1 + t^4} \, dt$ for $x \in \mathbb{R}$. The integrand is continuous on $\mathbb{R}$. So $F(u) = \int_0^u \sqrt{1 + t^4} \, dt$ is defined for all real $u$, and @cor:ftc-continuous on each interval $[-r, r]$ gives $F'(u) = \sqrt{1 + u^4}$. Since $G(x) = F(x^2)$, the chain rule gives
$$ G'(x) = F'(x^2) \cdot 2x = 2x \sqrt{1 + x^8} . $$
For a lower limit that depends on $x$, use $\int_{u(x)}^{c} f = -\int_c^{u(x)} f$ first. For example, $H(x) = \int_x^1 \sqrt{1 + t^4} \, dt = -F(x) + F(1)$ has $H'(x) = -\sqrt{1 + x^4}$.
:::

We never computed $F$ in this example, and no formula with the functions of school gives it. The first form still gives the derivative of $F$.

::: pitfall pit:ftc-not-a-formula
The first form proves that a continuous function has a function with the derivative $f$, namely $F$. It does not promise a formula for $F$ in terms of polynomials, roots, $\exp$, $\ln$, $\sin$ and $\cos$. For $\sqrt{1 + t^4}$ or for $\exp(-t^2)$ no such formula exists, and this is a theorem of Liouville from the 1830s. The function $F$ exists all the same, and it has values that you can compute with sums.
:::

::: check chk:ftc-first
1. Find $F'(x)$ for $F(x) = \int_0^x (1 + t^2)^5 \, dt$, without expanding the power.
2. Find $G'(x)$ for $G(x) = \int_x^3 \frac{dt}{1 + t^4}$.
3. Let $f(t) = -1$ for $t < 0$ and $f(t) = 1$ for $t \ge 0$, on $[-1, 1]$. At which points is its integral function $F$ differentiable, and what is $F'$ there? Use @ex:ftc-integral-functions.
:::
