---
title: Integrals with a parameter
---

Many functions are defined by integrals, such as the gamma function $\Gamma(s) = \int_0^\infty x^{s - 1} e^{-x} \, dx$ of N1, or
$$ F(t) = \int_0^\infty e^{-tx} \, \frac{\sin x}{x} \, dx \qquad (t > 0). $$ {#eq:mct-sinc-laplace}
@fig:mct-parameter shows the functions under this integral for a few values of $t$, and the function $F$ that they give. Is $F$ continuous? Can we differentiate under the integral sign? Both questions are about limits of integrals, so dominated convergence answers them.

::: figure fig:mct-parameter {fig=n6-mct-parameter width=0.95}
Left: the functions $x \mapsto e^{-tx} \frac{\sin x}{x}$ for $t = 0.2, 0.5, 1$ on $(0, 12]$. A larger $t$ damps the waves faster. Right: the integral $F(t)$ of @eq:mct-sinc-laplace for $0 < t \le 4$, which @prop:mct-sinc-laplace shows to be $\frac{\pi}{2} - \arctan t$.
:::

In this section $T$ is a metric space or an interval of $\mathbb{R}$, and $f : T \times X \to \mathbb{R}$ is a function such that $f(t, \cdot)$ is measurable for every $t \in T$.

## Continuity

::: theorem thm:mct-parameter-continuity (Continuity of an integral with a parameter)
Let $t_0 \in T$. Suppose that $t \mapsto f(t, x)$ is continuous at $t_0$ for almost every $x$, and that there is an integrable $g$ with $|f(t, x)| \le g(x)$ for all $t \in T$ and almost every $x$. Then $F(t) = \int f(t, x) \, d\mu(x)$ is defined for every $t$ and continuous at $t_0$.
:::

::: proof
Each $f(t, \cdot)$ is integrable, since $|f(t, \cdot)| \le g$. Let $t_n \to t_0$. Then $f(t_n, x) \to f(t_0, x)$ for almost every $x$, with the envelope $g$, so $F(t_n) \to F(t_0)$ by @thm:mct-dominated. In a metric space, a function that preserves the limits of sequences is continuous at $t_0$.
:::

## Differentiation

::: theorem thm:mct-parameter-derivative (Differentiation under the integral sign)
Let $T$ be an open interval, and let $f(t, \cdot)$ be integrable for every $t \in T$. Suppose that the partial derivative $\partial_t f(t, x)$ exists for all $t \in T$ and all $x$, and that there is an integrable $g$ with $|\partial_t f(t, x)| \le g(x)$ for all $t$ and $x$. Then $F(t) = \int f(t, x) \, d\mu(x)$ is differentiable on $T$, and
$$ F'(t) = \int \partial_t f(t, x) \, d\mu(x) . $$ {#eq:mct-derivative}
:::

::: proof
Fix $t \in T$ and let $h_n \to 0$ with $h_n \ne 0$ and $t + h_n \in T$. The difference quotients
$$ q_n(x) = \frac{f(t + h_n, x) - f(t, x)}{h_n} $$
are measurable and tend to $\partial_t f(t, x)$, which is therefore measurable by @thm:mfn-limits. By the mean value theorem (@thm:mean-value), $q_n(x) = \partial_t f(c, x)$ for some $c$ between $t$ and $t + h_n$, so $|q_n| \le g$. By @thm:mct-dominated,
$$ \frac{F(t + h_n) - F(t)}{h_n} = \int q_n \, d\mu \to \int \partial_t f(t, x) \, d\mu(x) . $$
This holds for every sequence $h_n \to 0$, so $F'(t)$ exists and is given by @eq:mct-derivative.
:::

The envelope only has to work near each point. If every $t_0 \in T$ has an open interval $J \ni t_0$ in $T$ and an integrable $g_J$ with $|\partial_t f| \le g_J$ on $J \times X$, apply the theorem on each $J$.

## The integral of $e^{-tx} \sin x / x$

::: proposition prop:mct-sinc-laplace
For every $t > 0$, the function $F$ of @eq:mct-sinc-laplace is
$$ F(t) = \frac{\pi}{2} - \arctan t . $$
:::

::: proof
Let $f(t, x) = e^{-tx} \frac{\sin x}{x}$ for $x > 0$. Since $|\sin x| \le x$, we have $|f(t, x)| \le e^{-tx}$, so $F(t)$ is defined and $|F(t)| \le \int_0^\infty e^{-tx} \, dx = \frac1t$. The partial derivative is $\partial_t f(t, x) = -e^{-tx} \sin x$. On the interval $J = (\delta, \infty)$ with $\delta > 0$ it has the envelope $e^{-\delta x}$, which is integrable. By @thm:mct-parameter-derivative, for $t > 0$,
$$ F'(t) = -\int_0^\infty e^{-tx} \sin x \, dx = -\frac{1}{1 + t^2} , $$
where the last integral comes from two integrations by parts. So $F(t) = C - \arctan t$ for a constant $C$. As $t \to \infty$, $|F(t)| \le \frac1t \to 0$ and $\arctan t \to \frac{\pi}{2}$, so $C = \frac{\pi}{2}$.
:::

As $t \to 0$, $F(t) \to \frac{\pi}{2}$. The function $\frac{\sin x}{x}$ is not Lebesgue integrable on $(0, \infty)$ (@prop:lint-sinc), so no envelope works near $t = 0$. But @exr:mct-sinc-limit shows that $F(t)$ tends to the improper Riemann integral $\int_0^\infty \frac{\sin x}{x} \, dx$, which is therefore $\frac{\pi}{2}$.

## The gamma function

::: example ex:mct-gamma
The gamma function is differentiable on $(0, \infty)$, with
$$ \Gamma'(s) = \int_0^\infty x^{s - 1} \ln x \, e^{-x} \, dx . $$
Let $0 < a < b$. For $s \in (a, b)$ and $x > 0$ we have $x^{s - 1} \le x^{a - 1} + x^{b - 1}$, since $x^{s - 1} \le x^{a - 1}$ for $x \le 1$ and $x^{s - 1} \le x^{b - 1}$ for $x \ge 1$. So $\partial_s (x^{s - 1} e^{-x}) = x^{s - 1} \ln x \, e^{-x}$ has the envelope
$$ g(x) = (x^{a - 1} + x^{b - 1}) \, |\ln x| \, e^{-x} . $$
Near $0$, $|\ln x| \le C_\varepsilon x^{-\varepsilon}$ for each $\varepsilon > 0$, and with $\varepsilon = \frac{a}{2}$ the function $g$ is at most a constant times $x^{a/2 - 1}$, which is integrable on $(0, 1]$. Near $\infty$, $e^{-x}$ beats every power and the logarithm. So $g$ is integrable, and @thm:mct-parameter-derivative applies on $(a, b)$. The same argument gives all higher derivatives.
:::

::: check chk:mct-parameter
1. Let $F(t) = \int_0^1 e^{tx} \, dx$. Find $F'(0)$ by @eq:mct-derivative, and check it with $F(t) = \frac{e^t - 1}{t}$.
2. In the proof of @prop:mct-sinc-laplace, why does the envelope $e^{-\delta x}$ not work on all of $(0, \infty)$?
3. Let $f(t, x) = \mathbf{1}_{[0, t]}(x)$ on $[0, 1]$. Is $F(t) = \int_0^1 f(t, x) \, dx$ continuous? Does @thm:mct-parameter-continuity apply at $t_0 = \frac12$?
:::
