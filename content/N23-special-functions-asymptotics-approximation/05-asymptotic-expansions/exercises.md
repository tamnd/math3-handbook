---
title: Exercises
---

::: exercise exr:asxp-square-root {level=1}
Find the first three terms of the expansion of $\sqrt{x^2 + x}$ as $x \to \infty$. Compute $\sqrt{110}$ from them, and compare the error with the next term.
:::

::: exercise exr:asxp-exponential {level=1}
1. Show that $e^{-x} \sim 0 + \frac0x + \frac{0}{x^2} + \cdots$ as $x \to \infty$.
2. Find three different functions with the expansion $1 + \frac1x + \frac{1}{x^2} + \cdots$ as $x \to \infty$.
:::

::: exercise exr:asxp-exponential-integral {level=1}
Let $E(x) = \int_x^\infty \frac{e^{-t}}{t} \, dt$ for $x > 0$.

1. Integrate by parts $N$ times to find the first $N$ terms of an expansion as $x \to \infty$, with an integral for the remainder.
2. Show that the remainder is less than the first omitted term.
3. Between which two numbers does $E(10)$ lie by the sums with four and with five terms?
:::

::: exercise exr:asxp-tan-x {level=1}
For $k \ge 1$ let $x_k$ be the solution of $\tan x = x$ in $(k\pi, k\pi + \frac\pi2)$, and let $q = (k + \frac12) \pi$. Show that
$$ x_k = q - \frac1q - \frac{2}{3q^3} + O(q^{-5}) \qquad (k \to \infty) , $$
and compute $x_1$ in this way.
:::

::: exercise exr:asxp-erfc {level=2}
Let $\operatorname{erfc} x = \frac{2}{\sqrt\pi} \int_x^\infty e^{-v^2} \, dv$ be the function of @def:gmfn-erf.

1. Show that $\operatorname{erfc} x = \frac{e^{-x^2}}{x \sqrt\pi} \int_0^\infty \frac{e^{-u}}{\sqrt{1 + u/x^2}} \, du$ for $x > 0$.
2. Deduce that $\operatorname{erfc} x \sim \frac{e^{-x^2}}{x \sqrt\pi} \sum_{n \ge 0} (-1)^n (\frac12)_n \, x^{-2n}$ as $x \to \infty$. Show that the error after $N$ terms has the sign of the first omitted term, and that it is smaller than this term.
3. How many terms are best at $x = 3$?
:::

::: exercise exr:asxp-derivative {level=2}
1. Find a smooth function $f$ on $(0, \infty)$ with $f \sim 0 + \frac0x + \frac{0}{x^2} + \cdots$ as $x \to \infty$ whose derivative is unbounded on each interval $(r, \infty)$.
2. Let $f$ have a continuous derivative for $x \ge x_0$. Let $f \sim \sum_{n \ge 0} a_n x^{-n}$ and $f' \sim \sum_{n \ge 0} b_n x^{-n}$ as $x \to \infty$. Show that $b_0 = b_1 = 0$ and $b_{n+1} = -n a_n$ for $n \ge 1$.
:::

::: exercise exr:asxp-log-laplace {level=2}
1. Find the expansion of $F(x) = \int_0^\infty e^{-xt} \ln(1 + t) \, dt$ as $x \to \infty$.
2. Show that $F(x) = \frac{1}{x^2} \, S \big( \frac1x \big)$. What follows for the error after $N$ terms?
3. Compute $F(10)$ with the best number of terms.
:::

::: exercise exr:asxp-arctan-laplace {level=2}
Let $G(x) = \int_0^\infty \frac{e^{-xt}}{1 + t^2} \, dt$ for $x > 0$.

1. Show that $G(x) \sim \sum_{n \ge 0} \frac{(-1)^n (2n)!}{x^{2n+1}}$ as $x \to \infty$, and that the error after $N$ terms is at most $\frac{(2N)!}{x^{2N+1}}$.
2. Which $N$ gives the best bound at $x = 10$? Compute $G(10)$ with it.
3. Show that $G'' + G = \frac1x$, and find the expansion again from this equation.
:::

::: exercise exr:asxp-borel {level=2}
Let $(a_n)$ be a sequence of real numbers. Use @thm:asxp-borel-ritt to construct a smooth function $f \colon \mathbb{R} \to \mathbb{R}$ with $f^{(n)}(0) = a_n$ for all $n \ge 0$. (@exr:tay-borel has a proof without complex numbers.)
:::

::: exercise exr:asxp-liouville {level=2}
Let $w'' = xw$ for $x > 0$. Put $\xi = \frac23 x^{3/2}$ and $w(x) = x^{-1/4} \, W(\xi)$.

1. Show that $\frac{d^2 W}{d\xi^2} = \big( 1 - \frac{5}{36 \xi^2} \big) W$.
2. Find the expansion of a decaying solution $w$ up to the term with $\xi^{-2}$.
3. How do the real solutions of $w'' = xw$ behave as $x \to -\infty$?
:::

::: exercise exr:asxp-x-to-x {level=2}
Let $x(y) > 1$ be the solution of $x^x = y$ for $y > 1$. Let $L = \ln y$, $\ell = \ln L$ and $m = \ln \ell$.

1. Show that $x(y) = \frac{L}{W(L)}$ with Lambert's function $W$.
2. Show that $x(y) = \frac L\ell \big( 1 + \frac m\ell + O \big( \frac{m^2}{\ell^2} \big) \big)$ as $y \to \infty$.
3. Test the two terms with $y = 10^{10}$, where you know the solution.
:::

::: exercise exr:asxp-gamma-quotient {level=2}
Let $a, b$ be real, and let $s = b - a$ be no positive integer. Let $c_n$ be the coefficients of $e^{at} \big( \frac{e^t - 1}{t} \big)^{s-1} = \sum_{n \ge 0} c_n t^n$ near 0.

1. Let $H$ be a path that comes from $-\infty - i$ on the line $\operatorname{Im} t = -1$, goes around 0 on the right side, and leaves to $-\infty + i$ on the line $\operatorname{Im} t = 1$. Show for $x > -a$ that
$$ \frac{1}{\Gamma(1 - s)} \cdot \frac{\Gamma(x + a)}{\Gamma(x + b)} = \frac{1}{2\pi i} \int_H e^{(x + a) t} (e^t - 1)^{s-1} \, dt . $$
2. Deduce as in @thm:asxp-loop that, as $x \to +\infty$,
$$ \frac{\Gamma(x + a)}{\Gamma(x + b)} \sim x^{-s} \sum_{n=0}^{\infty} (-1)^n (s)_n \, c_n \, x^{-n} . $$
3. Compute $c_1$, and test two terms for $a = \frac13$, $b = -\frac13$ at $x = 10$.
:::

::: exercise exr:asxp-series-ends {level=3}
Let $a$ be a real number, and let $w'' = \big( 1 + \frac{a}{x^2} \big) w$ for $x > 0$.

1. For which $a$ do the series in @thm:asxp-irregular end?
2. Write down the solutions $w_-$ for the three smallest numbers $a \ge 0$ of this kind.
3. Show that in all other cases the series diverge for every $x$.
:::

::: exercise exr:asxp-half {level=3}
By @prop:asxp-euler-error the error of the best partial sum of $S(x)$ is between about $\frac12$ and 1 times the first omitted term. Show that it is about one half. For $x = \frac1N$
$$ S \Big( \frac1N \Big) - s_N \Big( \frac1N \Big) = \frac12 \, (-1)^N \frac{N!}{N^N} \, (1 + \eta_N) \qquad \text{with} \qquad |\eta_N| \le \frac{\sqrt{N + 2}}{N} . $$
How can you use this to improve the best partial sum? Try it at $x = 0.1$.
:::

::: exercise exr:asxp-log-factor {level=3}
Let $f$ be locally integrable on $(0, \infty)$ with $\int_0^\infty |f(t)| e^{-ct} \, dt < \infty$ for some $c \ge 0$. Let $0 < \lambda_0 < \lambda_1 < \cdots$ with $\lambda_n \to \infty$, and for each $N \ge 0$ let
$$ f(t) = \sum_{n=0}^{N-1} a_n t^{\lambda_n - 1} \ln t + O \big( t^{\lambda_N - 1} |\ln t| \big) \qquad (t \to 0+) . $$

1. Show that $\int_0^\infty e^{-zt} t^{\lambda - 1} \ln t \, dt = z^{-\lambda} \big( \Gamma'(\lambda) - \Gamma(\lambda) \operatorname{Log} z \big)$ for $\lambda > 0$ and $\operatorname{Re} z > 0$.
2. Find the expansion of $\int_0^\infty e^{-zt} f(t) \, dt$ for $|\operatorname{Arg} z| \le \frac\pi2 - \delta$, with the error after $N$ terms.
3. Find two terms for $f(t) = \frac{\ln t}{1 + t}$, and test them at $z = 10$.
:::

::: exercise exr:asxp-watson-unique {level=4 source=watson1912}
Let $\delta \in (0, \frac\pi2)$ and $r > 0$, and let $f$ be holomorphic for $0 < |z| < r$, $|\arg z| < \frac\pi2 + \delta$. Suppose that there are constants $C, A > 0$ with
$$ |f(z)| \le C A^N N! \, |z|^N \qquad \text{for all } N \ge 0 \text{ and all such } z . $$

1. Show that $f = 0$. So a function in this sector is determined by its expansion $\sum a_n z^n$ if the error after $N$ terms is at most $C A^N N! \, |z|^N$ for all $N$.
2. Show with $e^{-1/z}$ that the statement is false for the sector $|\arg z| < \frac\pi2 - \delta$.

Watson proved this in 1911 [@watson1912]. A smaller region is enough, a disc that touches the imaginary axis at 0 [@sokal1980].
:::

::: exercise exr:asxp-table {level=2 compute=true}
1. Write a program for the partial sums $s_N(x)$, and compute them for $x = 0.05$, $x = 0.1$, $x = 0.2$ and $N \le 25$.
2. Compute $S(x)$ in a way that does not use the series, to twelve decimals.
3. For each $x$ find the best $N$ and the error. Which $N \le 25$ give an error above one percent of $S(x)$?
:::

::: exercise exr:asxp-lean {level=2 lean=true}
Prove @prop:asxp-unique in Lean for the powers of $\frac1x$ as $x \to \infty$. Let $f \colon \mathbb{R} \to \mathbb{R}$, and let $(a_n)$ and $(b_n)$ be real sequences. If for each $N$ both $f(x) - \sum_{n<N} a_n x^{-n}$ and $f(x) - \sum_{n<N} b_n x^{-n}$ are $O(x^{-N})$ as $x \to \infty$, then $a_n = b_n$ for all $n$. The symbol $O$ is `Asymptotics.IsBigO` in Mathlib, with the filter `Filter.atTop`.
:::

## Talk about it

- A friend says that a divergent series has no meaning. You have the table of @sec:asxp-opening on one page. What do you show, and which question do you ask?
- @thm:asxp-borel-ritt says that every sequence of coefficients belongs to a function. Does this make the statement $f \sim \sum a_n x^n$ stronger or weaker than you expected?
- In physics a computation often gives the first few coefficients of a series, and nobody knows whether the series converges. What would you want to know before you trust the sum of these terms?
