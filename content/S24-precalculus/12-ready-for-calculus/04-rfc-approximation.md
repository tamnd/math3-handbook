---
title: "Near a point, a curve is almost a line"
---

Zoom in on the graph of $e^x$ at $(0, 1)$. In a window of half-width 1, the curve and the line $y = 1 + x$ are far apart at the edges. In a window of half-width $0.1$ they are hard to tell apart, as @fig:rfc-zoom shows. This section turns the picture into formulas with error bounds.

::: figure fig:rfc-zoom {fig=s24-rfc-zoom width=1}
The curve $y = e^x$ and the line $y = 1 + x$ in three windows centred at $(0, 1)$, of half-width 1, $0.3$ and $0.1$. Each window is drawn at the same size, so each one magnifies the one before.
:::

## The line that fits best

::: definition def:rfc-linear-approximation (Linear approximation)
Let the curve $y = f(x)$ have slope $m$ at the point $(a, f(a))$. The **linear approximation** of $f$ at $a$ is the line
$$ L(x) = f(a) + m(x - a), $$
and we write $f(x) \approx L(x)$ for $x$ near $a$. The *error* is $f(x) - L(x)$.
:::

Of all lines through $(a, f(a))$, the tangent line has the smallest error. For another line the error shrinks like $|x - a|$, but for the tangent it shrinks like $(x - a)^2$. Conversely, an error of size $(x - a)^2$ identifies the slope.

::: proposition prop:rfc-error-slope (A small error fixes the slope)
Suppose there are numbers $m$ and $C$ with
$$ |f(x) - f(a) - m(x - a)| \le C(x - a)^2 $$
for all $x$ near $a$. Then the secant slopes $\frac{f(a + h) - f(a)}{h}$ tend to $m$ as $h$ tends to 0. So $m$ is the slope of the curve at $a$, and no other number $m$ satisfies such a bound.
:::

::: proof
Put $x = a + h$ and divide by $|h|$:
$$ \left| \frac{f(a + h) - f(a)}{h} - m \right| \le C|h|. $$
The right side tends to 0, so the secant slopes tend to $m$. By @prop:sql-unique, applied to $h = \frac1n$, they cannot also tend to a second number.
:::

## Five approximations

::: theorem thm:rfc-five (Five linear approximations at 0)
1. For $x \ge 0$: $\ 0 \le 1 + \frac{x}{2} - \sqrt{1 + x} \le \frac{x^2}{8}$.
2. For $x \ge 0$, a whole number $n \ge 1$ and $nx \le \frac12$: $\ 0 \le (1 + x)^n - (1 + nx) \le (nx)^2$.
3. For $0 < x < \frac{\pi}{2}$: $\ 0 < x - \sin x < \frac{x^3}{2}$.
4. For $x < 1$: $\ 0 \le e^x - (1 + x) \le \frac{x^2}{1 - x}$.
5. For $x > -1$: $\ 0 \le x - \ln(1 + x) \le \frac{x^2}{1 + x}$.

So, near $x = 0$,
$$ \sqrt{1 + x} \approx 1 + \frac{x}{2}, \quad (1 + x)^n \approx 1 + nx, \quad \sin x \approx x, \quad e^x \approx 1 + x, \quad \ln(1 + x) \approx x. $$
:::

::: proof
1. Since $\left(1 + \frac{x}{2}\right)^2 = 1 + x + \frac{x^2}{4}$, the difference of squares gives
$$ 1 + \frac{x}{2} - \sqrt{1 + x} = \frac{x^2/4}{1 + \frac{x}{2} + \sqrt{1 + x}}. $$
The denominator is at least 2, so the error lies between 0 and $\frac{x^2}{8}$.

2. The lower bound is the inequality of Bernoulli @prop:dbl-bernoulli. For the upper bound, the [[binomial-theorem-school|binomial theorem]] gives $(1 + x)^n - 1 - nx = \sum_{k=2}^{n} \binom{n}{k} x^k$. For $k \ge 2$, $\binom{n}{k} = \frac{n(n-1)\cdots(n-k+1)}{k!} \le \frac{n^k}{2}$, so with $t = nx \le \frac12$ the sum is at most
$$ \frac12\left(t^2 + t^3 + t^4 + \cdots\right) = \frac{t^2}{2(1 - t)} \le t^2. $$

3. By @thm:nfo-sinc, $x \cos x < \sin x < x$, so $0 < x - \sin x < x(1 - \cos x)$. By @prop:rad-cos-bound, $1 - \cos x < \frac{x^2}{2}$.

4. The lower bound is @lem:rfc-exp-line. Applied to $-x$, the same lemma gives $e^{-x} \ge 1 - x > 0$, so $e^x \le \frac{1}{1 - x}$ and
$$ e^x - 1 - x \le \frac{1}{1 - x} - (1 + x) = \frac{1 - (1 - x^2)}{1 - x} = \frac{x^2}{1 - x}. $$

5. By @lem:rfc-log-bounds, $\frac{x}{1 + x} \le \ln(1 + x) \le x$, so $0 \le x - \ln(1 + x) \le x - \frac{x}{1 + x} = \frac{x^2}{1 + x}$.
:::

The bounds also hold, up to a constant, on the left of 0. For $|x| \le \frac12$, the bounds in parts 4 and 5 are at most $2x^2$. Part 1 holds for $-\frac12 \le x < 0$, where the denominator is more than $1.2$. The proof of part 2 with $|x|$ in place of $x$ bounds the error by $(nx)^2$ for $|nx| \le \frac12$. Part 3 extends to negative $x$ because the sine is odd. So @prop:rfc-error-slope applies to each part, and the slopes of the five curves at $x = 0$ are $\frac12$, $n$, 1, 1 and 1. For $e^x$ this agrees with @sec:rfc-slope-area. @fig:rfc-lines shows four of the curves with their lines.

::: figure fig:rfc-lines {fig=s24-rfc-lines width=1}
Four curves and their linear approximations at 0, for $-1 \le x \le 1$: (a) $\sqrt{1 + x}$ and $1 + \frac{x}{2}$; (b) $\sin x$ and $x$; (c) $e^x$ and $1 + x$; (d) $\ln(1 + x)$ and $x$. Each curve touches its line at 0 and bends away on both sides.
:::

## How fast the error shrinks

The table gives the errors at $x = 0.1$ and $x = 0.01$, and the ratio of each error to $x^2$, or to $x^3$ for the sine.

| approximation | error at $0.1$ | error at $0.01$ | error $\div x^2$ at $0.1$ |
|---|---|---|---|
| $\sqrt{1 + x} \approx 1 + \frac{x}{2}$ | 0.001191 | 0.0000124 | 0.119 |
| $e^x \approx 1 + x$ | 0.005171 | 0.0000502 | 0.517 |
| $\ln(1 + x) \approx x$ | 0.004690 | 0.0000497 | 0.469 |
| $\sin x \approx x$ | 0.000167 | 0.000000167 | $0.1666$ (error $\div x^3$) |

When $x$ is ten times smaller, the first three errors are a hundred times smaller, and their ratios to $x^2$ settle near $\frac18$, $\frac12$ and $\frac12$. The error of the sine is a thousand times smaller: it is odd, so it has no term in $x^2$. N1 explains the numbers $\frac18$, $\frac12$ and $\frac16$ with the Taylor series, which adds powers $x^2$, $x^3$, and so on to the line.

## Away from 0

A change of variable moves the five approximations to other points. Near $x = 100$,
$$ \sqrt{100 + h} = 10\sqrt{1 + \frac{h}{100}} \approx 10\left(1 + \frac{h}{200}\right) = 10 + \frac{h}{20}. $$
The line $10 + \frac{h}{20}$ is the linear approximation of $\sqrt{x}$ at 100, with slope $\frac{1}{20}$. Part 1 of @thm:rfc-five bounds its error by $10 \cdot \frac{1}{8}\left(\frac{h}{100}\right)^2 = \frac{h^2}{8000}$ for $h \ge 0$.

::: example ex:rfc-mental (Arithmetic in the head)
$\sqrt{101} \approx 10.05$ (true $10.0499$, error bound $\frac{1}{8000}$). $\sqrt{4.1} = 2\sqrt{1.025} \approx 2.025$ (true $2.02485$). $1.02^5 \approx 1.10$ (true $1.10408$, error bound $0.1^2 = 0.01$). $e^{0.05} \approx 1.05$ (true $1.05127$). $\ln 1.03 \approx 0.03$ (true $0.02956$).
:::

## Two uses

::: example ex:rfc-pendulum (The pendulum clock)
A pendulum of length $L$ swinging through small angles has period $T = 2\pi\sqrt{L/g}$, with $g = 9.81$ metres per second squared. For $L = 1$ m, $T = 2.006$ s. The formula itself rests on the [[small-angle-approximation|small-angle approximation]] $\sin\theta \approx \theta$ for the pull of gravity.

On a warm day the rod grows longer by $0.01\%$. The new period is
$$ T\sqrt{1.0001} \approx T\left(1 + \frac{0.0001}{2}\right) = 1.00005\,T. $$
The clock runs $0.005\%$ slow. A day has $86\,400$ seconds, so the clock loses about $0.00005 \cdot 86\,400 = 4.32$ seconds a day.
:::

::: example ex:rfc-interest (Compound interest and the rule of 70)
A loan grows by $1\%$ a month. After a year it has grown by the factor $1.01^{12}$. Part 2 of @thm:rfc-five gives $1.01^{12} \approx 1.12$, a rise of $12\%$, with an error of at most $0.12^2 = 0.0144$. The true factor is $1.12683$, a rise of $12.7\%$. The [[compound-interest|compound interest]] adds the extra $0.7\%$ as interest on interest.

How long does money take to double at $r\%$ a year? We need $\left(1 + \frac{r}{100}\right)^n = 2$, that is, $n = \frac{\ln 2}{\ln(1 + r/100)}$. Part 5 gives $\ln\left(1 + \frac{r}{100}\right) \approx \frac{r}{100}$, so
$$ n \approx \frac{100 \ln 2}{r} = \frac{69.3}{r} \approx \frac{70}{r}. $$
At $5\%$ the rule of 70 gives 14 years. The true value is $14.2$ years.
:::

::: pitfall pit:rfc-far (Too far from the point, or in degrees)
A linear approximation is good only near its point. At $x = 1$, $e^x \approx 1 + x$ gives 2 instead of $2.718$, and $\sqrt{1 + 3} \approx 2.5$ instead of 2. A second trap is the unit: $\sin x \approx x$ holds in radians. $\sin 5^\circ$ is not near 5; convert first, $5^\circ = 0.0873$, and $\sin 5^\circ = 0.0872$.
:::

::: check chk:rfc-approximation
1. Estimate $\sqrt{26}$ with a linear approximation at 25, and bound the error.
2. Estimate $0.99^{20}$ and $e^{-0.03}$.
3. Which approximation is better at $x = 0.2$: $\sin x \approx x$ or $e^x \approx 1 + x$? Use the error bounds.
4. Find the linear approximation of $\ln x$ at $x = 1$, and use it to estimate $\ln 0.98$.
:::
