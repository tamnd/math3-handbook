---
title: Growth
---

Which is larger for large $x$, $e^x$ or $x^{10}$? At $x = 10$ the power wins by far: $e^{10} = 22026$, while $10^{10}$ is ten billion. At $x = 20$ it still wins, $e^{20}/20^{10} = 4.7 \times 10^{-5}$. But the exponential function wins in the end, against every power. This section proves it, and the matching fact that $\ln x$ loses to every positive power of $x$.

::: proposition prop:exp-dominates-polynomials (exp beats every power)
For every integer $n \ge 0$,
$$ \lim_{x \to \infty} \frac{x^n}{e^x} = 0 . $$
:::

::: proof
For $x > 0$ all terms of the series @eq:elem-exp-series are positive, so $e^x$ is larger than any one of them. With the term of degree $n + 1$,
$$ 0 < \frac{x^n}{e^x} < \frac{x^n (n + 1)!}{x^{n+1}} = \frac{(n + 1)!}{x} , $$
and the right side tends to 0 as $x \to \infty$.
:::

::: lean prop:exp-dominates-polynomials
:::

The proof is short, but its bound is crude. For $n = 10$ it gives $x^{10}/e^x < 11!/x = 39916800/x$, which is less than 1 only for $x > 39916800$. The truth comes much earlier. @fig:elem-exp-growth plots both functions on a logarithmic scale, where $e^x$ is a straight line. The curves cross at $x = 1.1183$ and at $x = 35.7715$, and after the second crossing $e^x$ stays ahead: $e^{35}/35^{10} = 0.575$ and $e^{40}/40^{10} = 22.4$.

::: figure fig:elem-exp-growth {fig=n1-exp-growth width=0.8}
The functions $e^x$ (colour) and $x^{10}$ (dashed) for $0 < x \le 50$, with a logarithmic scale on the vertical axis, so that $e^x$ is a straight line. The power is larger between $x = 1.12$ and $x = 35.77$; after that the exponential is larger, and the gap grows without bound.
:::

A polynomial $p$ of degree $n$ is a sum of multiples of $1, x, \dots, x^n$, so @prop:exp-dominates-polynomials and @thm:limit-algebra give $p(x)/e^x \to 0$ as well. Chapter 2 proved the same fact for sequences, $n^k/b^n \to 0$ for $b > 1$ (@prop:seq-power-over-exp).

## The logarithm loses to every power

::: proposition prop:elem-log-slow (ln loses to every power)
For every real $a > 0$,
$$ \lim_{x \to \infty} \frac{\ln x}{x^a} = 0 \qquad\text{and}\qquad \lim_{x \to 0^+} x^a \ln x = 0 . $$
:::

::: proof
For $x > 1$ put $t = a \ln x$, so $t > 0$, $x^a = e^t$, and $t \to \infty$ as $x \to \infty$. Then
$$ \frac{\ln x}{x^a} = \frac{t}{a e^t} , $$
which tends to 0 by @prop:exp-dominates-polynomials with $n = 1$. For the second limit put $x = 1/y$. Then $x^a \ln x = -(\ln y)/y^a$, and $y \to \infty$ as $x \to 0^+$.
:::

::: lean prop:elem-log-slow
:::

So $\ln x$ grows more slowly than $\sqrt x$, and more slowly than $x^{0.01}$. Again the limit comes late. At $x = 10^{100}$ we have $\ln x = 230.3$, while $x^{0.01} = 10$. The two meet near $x = 1.3 \times 10^{281}$, where $\ln x = 647.3$. The limit $x \ln x \to 0$ as $x \to 0^+$ gives a value to $x^x = e^{x \ln x}$ at $0^+$: it tends to $e^0 = 1$.

## A limit for exp

Chapter 3 met $e$ as the limit of $(1 + 1/n)^n$, the value of one unit of money after a year at 100 per cent interest that is paid $n$ times a year. At the rate $x$ the account holds $(1 + x/n)^n$ after one year.

::: proposition prop:elem-exp-limit (exp as a limit)
For every real $x$,
$$ \lim_{n \to \infty} \Bigl( 1 + \frac{x}{n} \Bigr)^n = e^x . $$
:::

::: proof
For $x = 0$ both sides are 1. Let $x \ne 0$ and $n > |x|$, so that $1 + x/n > 0$. Then
$$ \Bigl( 1 + \frac{x}{n} \Bigr)^n = \exp\Bigl( n \ln\Bigl(1 + \frac xn\Bigr) \Bigr) , \qquad n \ln\Bigl(1 + \frac xn\Bigr) = x \cdot \frac{\ln(1 + h_n) - \ln 1}{h_n} , $$
with $h_n = x/n \to 0$ and $h_n \ne 0$. The quotient tends to $\ln' 1 = 1$ by @thm:elem-log-derivative, so the exponent tends to $x$. Since $\exp$ is continuous, @cor:cont-sequential gives the limit $e^x$.
:::

::: lean prop:elem-exp-limit
:::

For $x = 1$ this is a new proof of @prop:elem-exp-one, once we know that $\ln$ is differentiable. For $x = -1$ it says $(1 - 1/n)^n \to 1/e = 0.367879$. The convergence is slow: for $n = 100$ the value is $0.366032$.

::: check chk:elem-growth
1. Find $\lim_{x \to \infty} x^3 e^{-x/2}$. Put $x = 2t$.
2. Find $\lim_{x \to \infty} (\ln x)^2/\sqrt x$.
3. Find $\lim_{n \to \infty} (1 + 2/n)^{3n}$.
:::
