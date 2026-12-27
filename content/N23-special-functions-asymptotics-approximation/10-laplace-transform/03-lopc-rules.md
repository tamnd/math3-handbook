---
title: Rules, products and limits
---

## The table of rules

The rules of N4 hold for all locally integrable functions, but now the conditions need care. In the table $f$ is locally integrable with the abscissa of convergence $\sigma_c < \infty$, and $F$ is its transform.

| Function | Transform | Valid for |
| --- | --- | --- |
| $e^{at} f(t)$ with $a \in \mathbb{C}$ | $F(s - a)$ | $\operatorname{Re} s > \sigma_c + \operatorname{Re} a$ |
| $f(ct)$ with $c > 0$ | $\frac1c F\big(\frac sc\big)$ | $\operatorname{Re} s > c \sigma_c$ |
| $f(t - a)$ for $t \ge a$, and 0 for $t < a$, with $a > 0$ | $e^{-as} F(s)$ | $\operatorname{Re} s > \sigma_c$ |
| $t^n f(t)$ with $n = 1, 2, \dots$ | $(-1)^n F^{(n)}(s)$ | $\operatorname{Re} s > \sigma_c$ |
| $\int_0^t f(u) \, du$ | $\frac{F(s)}{s}$ | $\operatorname{Re} s > \max(0, \sigma_c)$ |

The first three rows are substitutions in the integral over $[0, T]$. The fourth row is @eq:lopc-derivative. For the last row let $f_1(t) = \int_0^t f(u) \, du$ and take a real $s_0 > \max(0, \sigma_c)$. With $\Phi$ from @eq:lopc-phi, integration by parts gives
$$ f_1(t) = \int_0^t e^{s_0 u} \Phi'(u) \, du = e^{s_0 t} \Phi(t) - s_0 \int_0^t e^{s_0 u} \Phi(u) \, du . $$
The function $\Phi$ is bounded, and so
$$ |f_1(t)| \le 2 e^{s_0 t} \sup_{u \ge 0} |\Phi(u)| . $$ {#eq:lopc-primitive-bound}
For $\operatorname{Re} s > s_0$ the transform of $f_1$ converges absolutely. In
$$ \int_0^T e^{-st} f(t) \, dt = e^{-sT} f_1(T) + s \int_0^T e^{-st} f_1(t) \, dt $$
the first term on the right tends to 0 as $T \to \infty$. This is the rule, and $s_0$ can be any number above $\max(0, \sigma_c)$.

The rule for a derivative is the last row, read in the other direction. Let $f$ be absolutely continuous on each interval $[0, T]$, and let the transform of $f'$ have the abscissa of convergence $\sigma < \infty$. Then $f(t) = f(0) + \int_0^t f'(u) \, du$, and
$$ \mathcal{L}\{f'\}(s) = s F(s) - f(0) \qquad (\operatorname{Re} s > \max(0, \sigma)) . $$ {#eq:lopc-derivative-rule}
Here the convergence of the transform of $f$ is a result, and no bound on $f$ is assumed. The converse direction is false: $f$ can have a transform while $f'$ has a larger abscissa. For $f(t) = \sin(e^t)$ the transform of $f$ converges at each $s$ with $\operatorname{Re} s > -1$, while $f'(t) = e^t \cos(e^t)$ needs $\operatorname{Re} s > 0$ by @ex:lopc-abscissa.

## The transform of a Bessel function

::: example ex:lopc-bessel (The transform of $J_0$)
We want the transform of the [[bessel-function]] $J_0(t) = \sum_{m \ge 0} \frac{(-1)^m}{(m!)^2} \big( \frac t2 \big)^{2m}$ (@def:frob-bessel). Let $s > 1$. The sum of the moduli of the terms is at most $\sum_m \frac{t^{2m}}{(2m)!} \le e^t$, because $4^m (m!)^2 \ge (2m)!$. So we can integrate term by term (@thm:mct-dominated for the partial sums). With $\mathcal{L}\{t^{2m}\} = (2m)! \, s^{-2m-1}$,
$$ \mathcal{L}J_0(s) = \sum_{m=0}^{\infty} \frac{(-1)^m (2m)!}{4^m (m!)^2} \, s^{-2m-1} = \frac1s \sum_{m=0}^\infty \binom{-1/2}{m} s^{-2m} = \frac1s \Big( 1 + \frac{1}{s^2} \Big)^{-1/2} = \frac{1}{\sqrt{s^2 + 1}} , $$
by the binomial series (@prop:cps-binomial).

This holds for $s > 1$, but more is true. From $J_0'' + \frac1t J_0' + J_0 = 0$ we get $\big( J_0^2 + (J_0')^2 \big)' = -\frac2t (J_0')^2 \le 0$ for $t > 0$. So $J_0^2 + (J_0')^2$ is at most its value 1 at $t = 0$, and $|J_0| \le 1$. Hence the transform converges absolutely for $\operatorname{Re} s > 0$ and is holomorphic there. The number $s^2 + 1$ is in $(-\infty, 0]$ only for imaginary $s$. So $\frac{1}{\sqrt{s^2 + 1}}$ with the principal root is holomorphic for $\operatorname{Re} s > 0$ too. By the [[identity-theorem]] (@thm:cif-identity)
$$ \mathcal{L}J_0(s) = \frac{1}{\sqrt{s^2 + 1}} \qquad (\operatorname{Re} s > 0) . $$ {#eq:lopc-bessel}
:::

The method is typical. A calculation for large real $s$ gives the formula, and the identity theorem carries it to the half-plane.

## Convolution

For locally integrable $f$ and $g$ on $[0, \infty)$ let
$$ (f * g)(t) = \int_0^t f(t - u) \, g(u) \, du . $$ {#eq:lopc-convolution}
This is the convolution of N6 (@def:fub-convolution) if we extend $f$ and $g$ by 0 to the negative axis. For two functions with singularities the integral can be infinite at some points. For example, let $f(t) = t^{-1/2}$ and $g(t) = |t - 1|^{-1/2}$. Then $(f * g)(1) = \int_0^1 (1 - u)^{-1/2} (1 - u)^{-1/2} \, du = \infty$.

::: theorem thm:lopc-convolution (The transform of a convolution) {lean="none: Mathlib has the convolution as MeasureTheory.convolution and no theorem on its Laplace transform"}
Let $f$ and $g$ be locally integrable on $[0, \infty)$.

1. The integral @eq:lopc-convolution converges absolutely for almost every $t \ge 0$. The function $f * g$ is locally integrable, and $f * g = g * f$ almost everywhere.
2. If the transforms of $f$ and $g$ converge absolutely at $s \in \mathbb{C}$, then so does the transform of $f * g$, and
$$ \mathcal{L}\{f * g\}(s) = F(s) \, G(s) . $$ {#eq:lopc-product}
:::

::: proof
*Part 1.* Fix $T > 0$. Let $f_T$ and $g_T$ be equal to $f$ and $g$ on $[0, T]$ and 0 on the rest of $\mathbb{R}$. They are integrable on $\mathbb{R}$. By @prop:fub-convolution-l1 the integral $\int f_T(t - u) \, g_T(u) \, du$ converges absolutely for almost every $t$, and it is an integrable function of $t$. For $0 \le t \le T$ the integrand is 0 unless $0 \le u \le t$, and there $f_T$ and $g_T$ are equal to $f$ and $g$. So the integral is $(f * g)(t)$ for almost every $t \in [0, T]$, and $\int_0^T |f * g| \, dt < \infty$. The number $T$ is arbitrary. The substitution $u \to t - u$ gives $f * g = g * f$ wherever the integral converges.

*Part 2.* Let $f_s(t) = e^{-st} f(t)$ and $g_s(t) = e^{-st} g(t)$ for $t \ge 0$, and 0 for $t < 0$. By hypothesis both are integrable on $\mathbb{R}$. Since $e^{-s(t - u)} e^{-su} = e^{-st}$, we have $(f_s * g_s)(t) = e^{-st} (f * g)(t)$ for almost every $t \ge 0$. By @prop:fub-convolution-l1 this function is integrable, and its integral is the product of the integrals of $f_s$ and $g_s$. This is @eq:lopc-product.
:::

::: example ex:lopc-bessel-convolution (An integral without a calculation)
By @eq:lopc-bessel and the theorem, the transform of $J_0 * J_0$ is $\frac{1}{s^2 + 1}$ for $\operatorname{Re} s > 0$. This is the transform of $\sin t$. Both functions are continuous, so by @cor:lopc-unique
$$ \int_0^t J_0(t - u) \, J_0(u) \, du = \sin t \qquad (t \ge 0) . $$
For $t = 2$ both sides are $0.909297$ to six digits.
:::

The theorem needs absolute convergence for both functions. In @ex:lopc-abscissa this means $\operatorname{Re} s > 1$, although $F$ converges for $\operatorname{Re} s > 0$.

## The two ends

Large $t$ and small $s$ belong together, and so do small $t$ and large $s$. The reason is that $e^{-st}$ is close to 1 for $t$ much smaller than $\frac1s$ and close to 0 for $t$ much larger.

::: proposition prop:lopc-limits (Limits at the two ends) {lean="none: Mathlib has no statement on the limits of a Laplace transform"}
Let $f$ be locally integrable on $[0, \infty)$, and let $s$ be real.

1. If $f(t) \to L$ as $t \to \infty$, then the transform converges absolutely for $s > 0$, and $s F(s) \to L$ as $s \to 0+$.
2. If the transform converges at some point and $f(t) \to A$ as $t \to 0+$, then $s F(s) \to A$ as $s \to +\infty$.
:::

::: proof
*Part 1.* Let $\varepsilon > 0$, and take $T$ with $|f(t) - L| \le \varepsilon$ for $t \ge T$. Then $f$ is bounded on $[T, \infty)$ and integrable on $[0, T]$, so the transform converges absolutely for $s > 0$. Since $s \int_0^\infty e^{-st} \, dt = 1$,
$$ |s F(s) - L| = \Big| s \int_0^\infty e^{-st} \big( f(t) - L \big) \, dt \Big| \le s \int_0^T |f(t) - L| \, dt + \varepsilon . $$
The first term tends to 0 as $s \to 0+$. So the upper limit of $|s F(s) - L|$ is at most $\varepsilon$, for each $\varepsilon > 0$.

*Part 2.* By @thm:lopc-abscissa there is a real $s_0$ at which the transform converges. Let $\varepsilon > 0$, and take $\delta > 0$ with $|f(t) - A| \le \varepsilon$ for $0 < t \le \delta$. For $s > \max(0, s_0)$
$$ s F(s) - A = s \int_0^\delta e^{-st} \big( f(t) - A \big) \, dt - A e^{-s\delta} + s \int_\delta^\infty e^{-st} f(t) \, dt . $$
The first term is at most $\varepsilon$ in modulus, and the second tends to 0 as $s \to \infty$. The third integral may converge only conditionally. With $\rho$ from @eq:lopc-rest, $R = \sup_{t \ge 0} |\rho(t)|$ and $w = s - s_0 > 0$, @eq:lopc-parts for $T = \delta$ and $T' \to \infty$ gives
$$ \Big| \int_\delta^\infty e^{-st} f(t) \, dt \Big| \le e^{-w\delta} R + w \int_\delta^\infty e^{-wt} R \, dt = 2 R e^{-(s - s_0) \delta} . $$ {#eq:lopc-tail}
This times $s$ tends to 0 as $s \to \infty$. So the upper limit of $|s F(s) - A|$ is at most $\varepsilon$.
:::

Part 1 is a theorem of Abel's kind: the function has a limit, and so a mean of it has the same limit. The number $s F(s)$ is a mean of $f$ with the density $s e^{-st}$. The converse is false, as @exr:lopc-no-converse shows. It becomes true with a Tauberian condition on $f$, as in Chapter 4.

::: check chk:lopc-rules
1. Find the transform of $t e^{-t} J_0(t)$ for $\operatorname{Re} s > -1$.
2. Let $f(t) = 1$ for $0 \le t < 1$ and $f(t) = 0$ for $t \ge 1$. Find $f * f$ and its transform.
3. The function $F(s) = \frac{s}{s + 1}$ is holomorphic for $\operatorname{Re} s > -1$. Show that it is not the transform of a locally integrable function. Apply @prop:lopc-limits to the function $\Phi$ in @eq:lopc-by-parts.
:::
