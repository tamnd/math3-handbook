---
title: Improper integrals
---

The Riemann integral of Chapter 10 needs a bounded function on a closed and bounded interval. Two natural questions break both conditions. What is the area under $1/x^2$ from 1 to infinity? What is the area under $1/\sqrt x$ from 0 to 1, where the function is unbounded? In both cases we integrate over a smaller interval where the integral exists, and let the interval grow.

## Two kinds of improper integral

Look again at @fig:tech-improper-tail. For each $b > 1$,
$$ \int_1^b \frac{dx}{x^2} = \Big[ -\frac1x \Big]_1^b = 1 - \frac1b , \qquad \int_1^b \frac{dx}{x} = \ln b . $$
As $b \to \infty$, the first tends to 1 and the second grows without a bound. For the unbounded function $1/\sqrt x$ on $(0, 1]$, the integral over $[c, 1]$ exists for each $c \in (0, 1)$, since the function is continuous there. @fig:tech-improper-singular shows the region.

::: figure fig:tech-improper-singular {fig=n1-improper-singular width=0.8}
The graph of $1/\sqrt x$ on $(0, 1]$, which is unbounded near 0. The region over $[c, 1]$ with $c = 0.04$ is shaded, and its area is $2 - 2\sqrt c = 1.6$. As $c \to 0^+$ the area tends to 2, and the thin spike near the axis adds less and less.
:::

The antiderivative $2 \sqrt x$ gives $\int_c^1 dx/\sqrt x = 2 - 2 \sqrt c$, which tends to 2 as $c \to 0^+$. These limits are the definition.

::: definition def:improper-integral (Improper integral)
1. Let $f$ be a function on $[a, \infty)$ that is integrable on $[a, b]$ for each $b > a$. The **improper integral** of $f$ from $a$ to $\infty$ is
$$ \int_a^\infty f = \lim_{b \to \infty} \int_a^b f , $$ {#eq:tech-improper-infinite}
when the limit exists in $\mathbb{R}$.
2. Let $f$ be a function on $(a, b]$ that is integrable on $[c, b]$ for each $c \in (a, b)$. The improper integral of $f$ from $a$ to $b$ is
$$ \int_a^b f = \lim_{c \to a^+} \int_c^b f , $$ {#eq:tech-improper-singular}
when the limit exists in $\mathbb{R}$.

The integrals $\int_{-\infty}^b f$ and $\int_a^b f$ for a function on $[a, b)$ are defined in the same way, with $a \to -\infty$ and with $c \to b^-$.
:::

The limits are limits of functions of $b$ and of $c$, as in @def:limit-at-infinity and @def:one-sided-limit. If $f$ is integrable on $[a, b]$ in the sense of Chapter 10, then @eq:tech-improper-singular gives the same number as the Riemann integral. Indeed $\lvert \int_a^b f - \int_c^b f \rvert = \lvert \int_a^c f \rvert \le B (c - a)$ for a bound $B$ of $\lvert f \rvert$. So the notation $\int_a^b f$ has no conflict.

::: definition def:improper-converges (Convergence of an improper integral)
An improper integral *converges* when the limit in @def:improper-integral exists in $\mathbb{R}$, and it *diverges* otherwise. If the integral of $\lvert f \rvert$ converges, then the integral of $f$ converges *absolutely*. If $f$ is improper at both ends of an interval $(a, b)$, where $a$ may be $-\infty$ and $b$ may be $\infty$, choose a point $m \in (a, b)$. Then $\int_a^b f$ converges when $\int_a^m f$ and $\int_m^b f$ both converge, and its value is their sum.
:::

The value in the last part does not depend on $m$, by the additivity of the integral (@thm:integral-properties). The same rule splits an interval at an inner point where $f$ is unbounded.

::: example ex:tech-power-integrals (Powers of x)
Let $p$ be a real number, with the real powers of Chapter 16 (@def:real-power).

1. For $p \ne 1$ and $b > 1$, $\int_1^b x^{-p} \, dx = \frac{b^{1-p} - 1}{1 - p}$. As $b \to \infty$, $b^{1-p} \to 0$ for $p > 1$ and $b^{1-p} \to \infty$ for $p < 1$. For $p = 1$ the integral is $\ln b \to \infty$. So $\int_1^\infty x^{-p} \, dx$ converges exactly when $p > 1$, and then it is $\frac{1}{p - 1}$.
2. For $p \ne 1$ and $0 < c < 1$, $\int_c^1 x^{-p} \, dx = \frac{1 - c^{1-p}}{1 - p}$. As $c \to 0^+$, $c^{1-p} \to 0$ for $p < 1$ and $c^{1-p} \to \infty$ for $p > 1$. For $p = 1$ the integral is $-\ln c \to \infty$. So $\int_0^1 x^{-p} \, dx$ converges exactly when $p < 1$, and then it is $\frac{1}{1 - p}$.
3. So $\int_0^\infty x^{-p} \, dx$ diverges for each $p$: one of the two ends always fails.
:::

::: example ex:tech-exponential-tail (An exponential tail)
For $a > 0$, $\int_0^b e^{-ax} \, dx = \frac{1 - e^{-ab}}{a} \to \frac1a$ as $b \to \infty$, so $\int_0^\infty e^{-ax} \, dx = \frac1a$. In the same way $\int_0^\infty \frac{dx}{1 + x^2} = \lim_{b \to \infty} \arctan b = \frac\pi2$, by Chapter 16. By the symmetry of $1/(1 + x^2)$, $\int_{-\infty}^{\infty} \frac{dx}{1 + x^2} = \pi$.
:::

::: pitfall pit:tech-symmetric-limit
For $\int_{-\infty}^{\infty} f$ the two ends go to infinity separately. The function $f(x) = x$ has $\int_{-b}^{b} x \, dx = 0$ for each $b$, but $\int_0^\infty x \, dx$ diverges, so $\int_{-\infty}^{\infty} x \, dx$ diverges. The limit of $\int_{-b}^{b} f$ is a different notion, the principal value, and it can exist when the integral diverges.
:::

The integral of @pit:ftc-unbounded is now an improper integral at the inner point 0. Its piece $\int_0^1 dx/x^2$ diverges by part 2 of @ex:tech-power-integrals with $p = 2$. So $\int_{-1}^{1} dx/x^2$ diverges, and the wrong value $-2$ came from an antiderivative across a point where it does not exist.

## Comparison

Most improper integrals have no antiderivative in closed form. We then decide convergence by comparison with a known integral. For a nonnegative function, convergence depends only on a bound, as for series with nonnegative terms (@prop:ser-nonneg-bounded).

::: proposition prop:improper-comparison (Comparison test for improper integrals)
Let $f$ and $g$ be functions on $[a, \infty)$ that are integrable on $[a, b]$ for each $b > a$, with $0 \le f(x) \le g(x)$ for all $x \ge a$.

1. If $\int_a^\infty g$ converges, then $\int_a^\infty f$ converges, and $\int_a^\infty f \le \int_a^\infty g$.
2. If $\int_a^\infty f$ diverges, then $\int_a^\infty g$ diverges.

The same holds for functions on $(a, b]$ and the improper integral @eq:tech-improper-singular.
:::

::: proof
Let $F(b) = \int_a^b f$ and $G(b) = \int_a^b g$ for $b > a$. Since $f \ge 0$, the function $F$ is increasing: for $b < b'$, $F(b') - F(b) = \int_b^{b'} f \ge 0$ by the order property of @thm:integral-properties. The same holds for $G$, so $G(b) \le \lim_{b' \to \infty} G(b') = \int_a^\infty g$ for each $b$. By the order property, $F(b) \le G(b) \le \int_a^\infty g$. So $F$ is increasing and bounded above. Let $L = \sup_{b > a} F(b)$. For $\varepsilon > 0$ there is a $b_0$ with $F(b_0) > L - \varepsilon$, and for $b > b_0$ we get $L - \varepsilon < F(b_0) \le F(b) \le L$. So $F(b) \to L$ as $b \to \infty$, which is part 1, with $L \le \int_a^\infty g$. Part 2 is the contrapositive of part 1. For functions on $(a, b]$, the function $c \mapsto \int_c^b f$ increases as $c$ decreases to $a$, and the same proof works.
:::

::: lean prop:improper-comparison
:::

The proof shows more: for $f \ge 0$, the integral $\int_a^\infty f$ converges exactly when the integrals $\int_a^b f$ are bounded. Absolute convergence implies convergence, as for series (@prop:absolute-implies-convergent).

::: proposition prop:tech-absolute-convergence (Absolute convergence implies convergence)
Let $f$ be integrable on $[a, b]$ for each $b > a$. If $\int_a^\infty \lvert f \rvert$ converges, then $\int_a^\infty f$ converges, and $\big\lvert \int_a^\infty f \big\rvert \le \int_a^\infty \lvert f \rvert$.
:::

::: proof
The function $\lvert f \rvert$ is integrable on each $[a, b]$ by @thm:integral-properties, and so is $f + \lvert f \rvert$. We have $0 \le f + \lvert f \rvert \le 2 \lvert f \rvert$. By @prop:improper-comparison, $\int_a^\infty (f + \lvert f \rvert)$ converges. Then $\int_a^b f = \int_a^b (f + \lvert f \rvert) - \int_a^b \lvert f \rvert$ has a limit as $b \to \infty$. The bound follows from $-\lvert f \rvert \le f \le \lvert f \rvert$ and the order property, in the limit.
:::

::: example ex:tech-comparisons (Comparisons)
1. For $x \ge 1$, $0 \le e^{-x^2} \le e^{-x}$, since $x^2 \ge x$ and $\exp$ is increasing. By @ex:tech-exponential-tail, $\int_1^\infty e^{-x^2} \, dx$ converges, and it is at most $\int_1^\infty e^{-x} \, dx = 1/e$.
2. For $x \ge 1$, $\lvert \sin x / x^2 \rvert \le 1/x^2$. So $\int_1^\infty \frac{\sin x}{x^2} \, dx$ converges absolutely, by part 1 of @ex:tech-power-integrals with $p = 2$.
3. For $x \ge 2$, $\ln x < x$, since $e^x \ge 1 + x > x$ (@prop:elem-exp-positive). So $\frac{1}{\ln x} > \frac1x$, and $\int_2^\infty \frac{dx}{\ln x}$ diverges by part 2 of the proposition.
4. On $(0, 1]$, $0 < \frac{e^{-x}}{\sqrt x} \le \frac{1}{\sqrt x}$, so $\int_0^1 \frac{e^{-x}}{\sqrt x} \, dx$ converges, with a value at most 2.
:::

An integral can converge without converging absolutely. @exr:tech-sin-over-x shows this for $\int_1^\infty \frac{\sin x}{x} \, dx$. The areas of the humps of $\sin x / x$ alternate in sign and decrease, as the terms of an alternating series do (@thm:alternating-series-test).

::: check chk:tech-improper
1. Compute $\int_0^\infty x e^{-x^2} \, dx$ and $\int_0^1 \frac{dx}{\sqrt{1 - x}}$.
2. Does $\int_1^\infty \frac{dx}{x^3 + x}$ converge? Does $\int_0^1 \frac{dx}{x^3 + x}$ converge?
3. Does the convergence of $\int_1^\infty f$ imply that $f(x) \to 0$ as $x \to \infty$? Think of @exr:tech-tail-not-zero before you answer.
:::
