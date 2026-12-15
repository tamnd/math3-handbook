---
title: A table of antiderivatives
---

By the second form of the fundamental theorem (@thm:ftc-second), $\int_a^b f = [G]_a^b$ when $f$ is integrable on $[a, b]$ and $G$ is an antiderivative of $f$ on an interval that contains $[a, b]$. So a table of antiderivatives is a table of integrals. At school such a table is a list of rules to learn. Here each entry is a claim about a derivative, and we prove it. The table uses functions from Chapter 16: the exponential function $e^x = \exp x$ (@def:exp), the natural logarithm $\ln$ (@def:log), the sine and the cosine (@def:sin, @def:cos), and the tangent and the arctangent (@def:tan, @def:arctan).

| $f(x)$ | an antiderivative $G(x)$ | interval | reason |
| --- | --- | --- | --- |
| $x^n$, $n \ge 0$ an integer | $\dfrac{x^{n+1}}{n+1}$ | $\mathbb{R}$ | @prop:power-rule |
| $x^n$, $n \le -2$ an integer | $\dfrac{x^{n+1}}{n+1}$ | $(0, \infty)$ or $(-\infty, 0)$ | @prop:power-rule |
| $x^r$, $r \ne -1$ a real number | $\dfrac{x^{r+1}}{r+1}$ | $(0, \infty)$ | @eq:elem-xr-derivative |
| $\dfrac1x$ | $\ln \lvert x \rvert$ | $(0, \infty)$ or $(-\infty, 0)$ | @thm:elem-log-derivative |
| $e^{ax}$, $a \ne 0$ | $\dfrac{e^{ax}}{a}$ | $\mathbb{R}$ | @thm:exp-derivative |
| $\sin x$ | $-\cos x$ | $\mathbb{R}$ | @thm:sin-cos-derivatives |
| $\cos x$ | $\sin x$ | $\mathbb{R}$ | @thm:sin-cos-derivatives |
| $\dfrac{1}{\cos^2 x}$ | $\tan x$ | $(-\pi/2, \pi/2)$ | @eq:elem-tan-derivative |
| $\dfrac{1}{1 + x^2}$ | $\arctan x$ | $\mathbb{R}$ | @eq:elem-arctan-derivative |
| $\dfrac{1}{\sqrt{1 - x^2}}$ | $\arcsin x$ | $(-1, 1)$ | @exr:elem-arcsin |
| $\ln x$ | $x \ln x - x$ | $(0, \infty)$ | the product rule |

::: proposition prop:tech-table (The table of antiderivatives)
In each row of the table above, the function $G$ is an antiderivative of $f$ on each interval of the row.
:::

::: proof
We differentiate $G$ in each row. The power rule (@prop:power-rule) gives $(x^{n+1})' = (n + 1) x^n$ for each integer $n$, on $\mathbb{R}$ for $n \ge 0$ and away from 0 for $n \le -2$. We divide by $n + 1 \ne 0$. For a real $r$, @eq:elem-xr-derivative gives $(x^{r+1})' = (r + 1) x^r$ on $(0, \infty)$. On $(0, \infty)$ we have $\ln' x = 1/x$ by @thm:elem-log-derivative. On $(-\infty, 0)$ the chain rule (@thm:chain-rule) gives $\big(\ln(-x)\big)' = \frac{1}{-x} \cdot (-1) = \frac1x$. By @thm:exp-derivative and the chain rule, $(e^{ax})' = a e^{ax}$. The rows of the sine and the cosine are @thm:sin-cos-derivatives: $(-\cos)' = \sin$ and $\sin' = \cos$. The rows of the tangent and the arctangent are @eq:elem-tan-derivative and @eq:elem-arctan-derivative. The row of the arcsine is part 2 of @exr:elem-arcsin. In the last row the product rule (@thm:derivative-rules) gives $(x \ln x - x)' = \ln x + x \cdot \frac1x - 1 = \ln x$.
:::

::: lean prop:tech-table
:::

## Three rules that extend the table

The chain rule turns each entry into a family of entries.

1. If $G$ is an antiderivative of $f$ on an interval and $a \ne 0$, then $\frac1a G(ax + b)$ is an antiderivative of $f(ax + b)$, on the set of $x$ with $ax + b$ in that interval.
2. If $g$ is differentiable and has no zero on an interval, then $\ln \lvert g \rvert$ is an antiderivative of $g'/g$ there. The reason is the row of $1/x$ and the chain rule.
3. If $g$ is differentiable on an interval and $r \ne -1$, then $g^{r+1}/(r + 1)$ is an antiderivative of $g^r g'$, where $g > 0$ when $r$ is not an integer.

The third rule is substitution (@thm:substitution) read backwards, and so are the other two. Integration by parts (@thm:integration-by-parts) gives one more entry: for $\ln x = 1 \cdot \ln x$ take $g' = 1$. Then
$$ \int_1^x \ln t \, dt = \big[ t \ln t \big]_1^x - \int_1^x t \cdot \frac1t \, dt = x \ln x - x + 1 , $$
and this is how you find the last row of the table if you do not know it.

::: example ex:tech-table (Integrals from the table)
1. By rule 1 with $a = 2$, $\int_0^1 e^{2x} \, dx = \big[ \tfrac12 e^{2x} \big]_0^1 = \tfrac12 (e^2 - 1) \approx 3.1945$.
2. By rule 1 with $a = 2$ and the row of the arctangent, $\int_0^{1/2} \frac{dx}{1 + 4x^2} = \big[ \tfrac12 \arctan(2x) \big]_0^{1/2} = \tfrac12 \arctan 1 = \frac\pi8$, since $\arctan 1 = \pi/4$ by Chapter 16.
3. By rule 2 with $g(x) = 1 + x^2$, $\int_0^1 \frac{x}{1 + x^2} \, dx = \tfrac12 \big[ \ln(1 + x^2) \big]_0^1 = \tfrac12 \ln 2 \approx 0.3466$.
4. By rule 2 with $g = \cos$, which is positive on $(-\pi/2, \pi/2)$, the function $-\ln(\cos x)$ is an antiderivative of $\tan x = \sin x / \cos x$ there. So $\int_0^{\pi/4} \tan x \, dx = -\ln \cos(\pi/4) = \ln \sqrt 2 = \tfrac12 \ln 2$, with $\cos(\pi/4) = 1/\sqrt 2$ from Chapter 16.
5. By rule 3 with $g(x) = 1 + x^3$ and $r = \tfrac12$, $\int_0^2 x^2 \sqrt{1 + x^3} \, dx = \tfrac13 \cdot \tfrac23 \big[ (1 + x^3)^{3/2} \big]_0^2 = \tfrac29 (27 - 1) = \tfrac{52}{9}$.
:::

::: pitfall pit:tech-different-forms
Two methods can give antiderivatives that look different. For $2 \sin x \cos x$, rule 3 with $g = \sin$ gives $\sin^2 x$, and rule 3 with $g = \cos$ gives $-\cos^2 x$. Both are correct. They differ by the constant $\sin^2 x + \cos^2 x = 1$ (@prop:sin-sq-add-cos-sq), as @prop:antiderivatives-differ-by-constant says they must. Before you look for a mistake, check whether the two answers differ by a constant.
:::

## Functions with no formula for an antiderivative

Each continuous function has an antiderivative, namely its integral function (@cor:ftc-antiderivative-exists). But the antiderivative need not be a formula built from the functions of the table. Joseph Liouville proved in the 1830s that $e^{-x^2}$, $\sin x / x$ and $1/\ln x$ have no antiderivative built from rational functions, $\exp$, $\ln$, the trigonometric functions and their inverses by sums, products, quotients and compositions. We do not prove this. It means that the methods of this chapter have a limit. For such functions we compute particular integrals by other means, as in @sec:tech-gaussian for $e^{-x^2}$ over the whole line. Chapter 13 computes the others numerically.

::: check chk:tech-table
1. Compute $\int_0^1 \frac{dx}{2x + 1}$ and $\int_0^{\pi/2} \cos(2x) \, dx$.
2. Find an antiderivative of $\frac{e^x}{1 + e^x}$ on $\mathbb{R}$.
3. Why is $\ln \lvert x \rvert$ not an antiderivative of $1/x$ on $[-1, 1]$?
:::
