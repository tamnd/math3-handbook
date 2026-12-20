---
title: Weierstrass's theorem again
---

N1 proved that each continuous function on $[a, b]$ is a uniform limit of polynomials (@thm:weierstrass-approximation). The proof used the Bernstein polynomials of @def:bernstein-polynomial. This section recalls the idea of that proof and gives a second proof, in which a sum is replaced by an integral.

## The idea of the Bernstein proof

The Bernstein polynomial $B_n f(x) = \sum_k f(k/n)\, b_{n,k}(x)$ is an average of the values of $f$ with weights $b_{n,k}(x) \ge 0$ of total $1$. For large $n$ almost all of the weight sits on the points $k/n$ near $x$. So $B_n f(x)$ is close to an average of the values of $f$ near $x$, and these are close to $f(x)$ when $f$ is uniformly continuous. Each weight is a polynomial in $x$, and so $B_n f$ is a polynomial.

The same idea works with an integral. We average $f$ near $x$ against a weight function, a kernel, whose mass gathers at $0$. If the kernel is a polynomial, the average is a polynomial in $x$.

## Landau's kernels

For $n \ge 1$ let
$$ Q_n(t) = c_n (1 - t^2)^n \quad (-1 \le t \le 1) , \qquad c_n = \Big( \int_{-1}^{1} (1 - t^2)^n \, dt \Big)^{-1} . $$ {#eq:sw-landau}
These are the [Landau kernels]{.idx}. @fig:sw-landau shows three of them. They are polynomials of degree $2n$, and the constant $c_n$ makes the integral equal to $1$.

::: figure fig:sw-landau {fig=n3-sw-landau width=0.85}
The Landau kernels $Q_2$, $Q_8$ and $Q_{32}$ on $[-1, 1]$. Each has the integral $1$. The peaks are $c_2 = 0.9375$, $c_8 = 1.6692$ and $c_{32} = 3.2288$, and the mass gathers near $t = 0$ as $n$ grows.
:::

::: lemma lem:sw-landau-kernel (The Landau kernels concentrate)
1. $Q_n \ge 0$ on $[-1, 1]$, and $\int_{-1}^{1} Q_n = 1$.
2. $c_n < \sqrt n$.
3. For $0 < \delta < 1$ and $\delta \le |t| \le 1$, we have $Q_n(t) \le \sqrt n\, (1 - \delta^2)^n$. This bound tends to $0$ as $n \to \infty$.
:::

::: proof
Part 1 holds by the choice of $c_n$. For part 2, Bernoulli's inequality (@ex:mvt-bernoulli) gives $(1 - t^2)^n \ge 1 - nt^2$ for $|t| \le 1$. The right side is positive for $|t| < 1/\sqrt n$. So
$$ \int_{-1}^{1} (1 - t^2)^n \, dt \ge 2 \int_0^{1/\sqrt n} (1 - nt^2) \, dt = \frac{4}{3\sqrt n} > \frac{1}{\sqrt n} , $$
and $c_n < \sqrt n$. For part 3, the function $(1 - t^2)^n$ decreases in $|t|$, so $Q_n(t) \le c_n (1 - \delta^2)^n < \sqrt n\, (1 - \delta^2)^n$. Put $q = 1 - \delta^2 < 1$. The ratio of consecutive terms of $\sqrt n\, q^n$ tends to $q$, so the terms tend to $0$.
:::

::: theorem thm:sw-weierstrass (Weierstrass's theorem by Landau's kernels)
Let $f$ be continuous on $[0, 1]$ with $f(0) = f(1) = 0$, and put $f = 0$ outside $[0, 1]$. For $0 \le x \le 1$ let
$$ P_n(x) = \int_{-1}^{1} f(x + t)\, Q_n(t) \, dt . $$
Then $P_n$ is a polynomial of degree at most $2n$, and $P_n \to f$ uniformly on $[0, 1]$. So each continuous function on $[a, b]$ is a uniform limit of polynomials.
:::

::: proof
The extended $f$ is continuous on $\mathbb{R}$, since $f(0) = f(1) = 0$. It is uniformly continuous on $[-1, 2]$ by @thm:mcont-heine-cantor, and $|f| \le M$ for $M = \lVert f \rVert_\infty$.

First, $P_n$ is a polynomial. Fix $x \in [0, 1]$ and substitute $u = x + t$. The integrand vanishes unless $0 \le u \le 1$, and $[0, 1]$ lies inside $[x - 1, x + 1]$, so
$$ P_n(x) = \int_0^1 f(u)\, Q_n(u - x) \, du . $$
Expand $Q_n(u - x) = c_n \big(1 - (u - x)^2\big)^n$ as $\sum_{j=0}^{2n} g_j(u)\, x^j$ with polynomials $g_j$. Then $P_n(x) = \sum_j a_j x^j$ with $a_j = \int_0^1 f(u) g_j(u) \, du$.

Next, the convergence. Let $\varepsilon > 0$, and choose $\delta \in (0, 1)$ with $|f(y) - f(z)| < \varepsilon/2$ for $|y - z| < \delta$ and $y, z \in [-1, 2]$. Since $\int Q_n = 1$,
$$ |P_n(x) - f(x)| = \Big| \int_{-1}^{1} \big( f(x + t) - f(x) \big) Q_n(t) \, dt \Big| \le \int_{|t| < \delta} \frac\varepsilon2 Q_n(t) \, dt + \int_{\delta \le |t| \le 1} 2M Q_n(t) \, dt . $$
The first integral is at most $\varepsilon/2$, and by @lem:sw-landau-kernel the second is at most $4M\sqrt n\,(1 - \delta^2)^n$. This is less than $\varepsilon/2$ for all large $n$, with a bound that does not depend on $x$.

For a general $g \in C[0, 1]$, the function $f(x) = g(x) - g(0) - x\big(g(1) - g(0)\big)$ vanishes at $0$ and $1$. Polynomials close to $f$, plus the linear function $g(0) + x(g(1) - g(0))$, are close to $g$. An interval $[a, b]$ goes to $[0, 1]$ by the change of variable of the proof of @thm:weierstrass-approximation.
:::

::: lean thm:sw-weierstrass
:::

The proof needs two facts about the kernel: it is a polynomial, and its mass gathers at $0$. Weierstrass used the kernel $e^{-t^2/s}$ of the heat equation in 1885. It is not a polynomial, and he replaced it by a part of its power series.

For the tent $f(x) = \frac12 - |x - \frac12|$ the largest error of $P_n$ occurs at $x = \frac12$, with the values $0.1839$, $0.0978$, $0.0496$ and $0.0249$ for $n = 8$, $32$, $128$ and $512$. Four times the degree halves the error, as for the Bernstein polynomials in N1. The Bernstein polynomial of the same degree $2n$ has about half the error.

::: pitfall pit:sw-landau-ends
The condition $f(0) = f(1) = 0$ is needed for this form of the proof. For $f = 1$ on $[0, 1]$ the extension by $0$ jumps at $0$ and $1$. Then $P_n(0) = \int_0^1 Q_n = \frac12$ for all $n$, and $P_n$ does not tend to $f$ at the ends.
:::

::: check chk:sw-weierstrass
1. Compute $c_1$, and the polynomial $P_1$ for $f(x) = x(1 - x)$.
2. Explain why the integral $\int_{-1}^{1} Q_n = 1$ is used in the proof, and where.
3. Which property of the Bernstein weights $b_{n,k}(x)$ plays the role of part 3 of @lem:sw-landau-kernel?
:::
