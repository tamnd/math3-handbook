---
title: Taylor series
---

By @eq:ps-coefficient, the derivatives of the sum at the centre determine a power series. Turn this around: start with a smooth $f$ and form the series with the coefficients $f^{(n)}(a)/n!$. Its partial sums are the Taylor polynomials of Chapter 9 (@def:taylor-polynomial). Does the series converge, and is its sum $f$?

::: definition def:taylor-series (Taylor series)
Let $f$ have derivatives of all orders on an open interval that contains $a$. The **Taylor series** of $f$ at $a$ is the power series
$$ \sum_{n=0}^\infty \frac{f^{(n)}(a)}{n!} (x - a)^n . $$
Its partial sum of degree $n$ is the Taylor polynomial $T_n(x)$ of $f$ at $a$.
:::

::: lean def:taylor-series
:::

::: definition def:analytic-at (Analytic function)
A function $f$ is **analytic** at $a$ when there are a $\delta > 0$ and coefficients $c_n$ with
$$ f(x) = \sum_{n=0}^\infty c_n (x - a)^n \qquad\text{for all } x \text{ with } |x - a| < \delta . $$
It is analytic on an open interval $I$ when it is analytic at each point of $I$.
:::

::: lean def:analytic-at
:::

If $f$ is analytic at $a$, then by @cor:ps-smooth, with the centre moved to $a$, the series in the definition is the Taylor series of $f$ at $a$. So $f$ is analytic at $a$ exactly when its Taylor series at $a$ converges to $f$ on some interval around $a$.

::: example ex:ps-taylor-examples (Analytic functions)
1. A polynomial is analytic at every point: its Taylor series at $a$ ends after finitely many terms, and its sum is the polynomial (@exr:ps-recenter has the proof for all power series).
2. $f(x) = 1/x$ at $a = 1$. Here $f^{(n)}(x) = (-1)^n n!/x^{n+1}$, so $f^{(n)}(1)/n! = (-1)^n$, and the Taylor series is $\sum (-1)^n (x - 1)^n$. It is geometric in $1 - x$, with the sum $1/(1 + (x - 1)) = 1/x$ for $|x - 1| < 1$. So $f$ is analytic at 1, and the series converges exactly on $(0, 2)$, up to the point 0 where $f$ is not defined.
:::

The next theorem answers the second question with a bound on the remainder.

::: theorem thm:taylor-series-converges (Convergence of a Taylor series)
Let $f$ have derivatives of all orders on $I = (a - r, a + r)$, and suppose that there are constants $M$ and $K$ with
$$ |f^{(n)}(x)| \le M K^n \qquad\text{for all } n \ge 0 \text{ and all } x \in I . $$
Then the Taylor series of $f$ at $a$ converges to $f(x)$ for every $x \in I$.
:::

::: proof
Let $x \in I$. By Taylor's theorem with the Lagrange remainder (@thm:taylor-lagrange) there is a $\xi$ between $a$ and $x$, so $\xi \in I$, with
$$ f(x) - T_n(x) = \frac{f^{(n+1)}(\xi)}{(n + 1)!} (x - a)^{n+1} . $$
So $|f(x) - T_n(x)| \le M \, b^{n+1}/(n + 1)!$ with $b = K|x - a|$. For each $b \ge 0$ the series $\sum b^n/n!$ converges by @thm:ratio-test, since the ratio $b/(n + 1)$ tends to 0 (for $b = 0$ there is nothing to prove). Its terms tend to 0 by @prop:ser-terms-to-zero, so $T_n(x) \to f(x)$.
:::

::: lean thm:taylor-series-converges
:::

::: example ex:ps-exp-sin-cos (Exponential, sine and cosine)
With the functions of Chapter 16: all derivatives of $\exp$ are $\exp$, and on $(-r, r)$ they are at most $e^r$, so $M = e^r$ and $K = 1$ work. The derivatives of $\sin$ and $\cos$ are $\pm \sin$ and $\pm \cos$, bounded by $M = 1$ with $K = 1$, on every interval. So for all real $x$
$$ e^x = \sum_{n=0}^\infty \frac{x^n}{n!} , \qquad \sin x = \sum_{n=0}^\infty \frac{(-1)^n x^{2n+1}}{(2n + 1)!} , \qquad \cos x = \sum_{n=0}^\infty \frac{(-1)^n x^{2n}}{(2n)!} . $$
Chapter 16 goes the other way and defines the three functions by these series.
:::

The hypothesis is not necessary: the derivatives $n!/(1 - x)^{n+1}$ of $1/(1 - x)$ have no bound $M K^n$ near 0, but the function is analytic there. The next example is a smooth function whose Taylor series converges everywhere, but not to the function.

::: example ex:ps-flat (A smooth function that is not analytic)
Let $g(x) = e^{-1/x^2}$ for $x \ne 0$ and $g(0) = 0$. Chapter 9, in its last section, proves that $g$ has derivatives of all orders on $\mathbb{R}$ and that $g^{(n)}(0) = 0$ for all $n$. So the Taylor series of $g$ at 0 is the zero series. It converges for every $x$, with the sum 0, but $g(x) > 0$ for $x \ne 0$. The Taylor series equals $g$ only at 0, and $g$ is not analytic at 0. @fig:ps-analytic-smooth compares $g$ with $\exp$.
:::

::: figure fig:ps-analytic-smooth {fig=n1-analytic-vs-smooth width=1}
Analytic and only smooth. (a) $e^x$ and its Taylor polynomials $T_1$, $T_2$ and $T_4$ at 0, which approach it on the whole interval. (b) $g(x) = e^{-1/x^2}$ and its Taylor polynomials at 0, which are all the zero polynomial on the axis. The graph of $g$ is too flat at 0 for any Taylor polynomial to see it.
:::

::: example ex:ps-taylor-no-derivatives (A Taylor series without derivatives)
Find the Taylor series of $f(x) = 1/(1 + x^2)$ at $a = 0$ and its radius, without computing derivatives.

By @prop:ser-geometric with $-x^2$, $f(x) = \sum_{n=0}^\infty (-1)^n x^{2n}$ for $|x| < 1$. This is a power series with the sum $f$ near 0, so by @cor:ps-uniqueness it is the Taylor series of $f$ at 0. The coefficients give the derivatives: $f^{(2n)}(0) = (-1)^n (2n)!$ and $f^{(2n+1)}(0) = 0$. At $x = 1$ the terms are $\pm 1$, so the radius is exactly 1, although $f$ is smooth on all of $\mathbb{R}$. The notes explain this radius.
:::

::: pitfall pit:ps-taylor-converges
"The Taylor series converges" and "the Taylor series converges to $f$" are different statements. The series of $g$ in @ex:ps-flat converges everywhere, to the wrong function. To prove that the sum is $f$, bound the remainder $f - T_n$ as in @thm:taylor-series-converges, or find a power series for $f$ by another route and use @cor:ps-uniqueness.
:::

::: check chk:ps-taylor-series
1. Find the Taylor series of $f(x) = 1/(2 - x)$ at $a = 0$ and its radius.
2. Find the Taylor series of $x^3$ at $a = 1$.
3. A function $f$ is smooth on $\mathbb{R}$ with $|f^{(n)}(x)| \le 2^n$ for all $n$ and $x$, and $f^{(n)}(0) = 0$ for all $n$. What is $f$?
:::
