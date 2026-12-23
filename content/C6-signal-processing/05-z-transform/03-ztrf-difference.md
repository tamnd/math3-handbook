---
title: Difference equations
---

Take $y[n] = x[n] + y[n-1] - \frac14 y[n-2]$ and send in the impulse. By hand you get $1, 1, \frac34, \frac12, \frac{5}{16}$. These are the numbers $(n+1)\, 2^{-n}$ of @ex:ztrf-inversion. How can you see this without guessing?

## A recursion with a zero past

Fix numbers $b_0, \dots, b_M$ and $a_1, \dots, a_N$ and consider
$$ y[n] = \sum_{k=0}^{M} b_k\, x[n-k] + \sum_{j=1}^{N} a_j\, y[n-j] \qquad (n \in \mathbb{Z}) . $$ {#eq:ztrf-recursion}
This is a [[linear-difference-equation|linear difference equation]] with an input (@thm:lmm-difference-equation has the case $x = 0$). It has many solutions $y$, as @rem:ltis-many-solutions showed, and a zero past selects one of them. Let $x[n] = 0$ for all $n < n_0$. Then there is exactly one solution with $y[n] = 0$ for all $n < n_0$, because the equation gives $y[n_0]$, then $y[n_0 + 1]$, and so on. This solution depends linearly on $x$, and a shifted input gives the shifted solution. So the recursion defines one LTI system on the signals with a zero past, and this system is causal.

Its impulse response $h$ grows at most geometrically. Put $L = \max(1, \sum_j |a_j|)$ and let $m_n$ be the maximum of $|h[k]|$ over $k \le n$. For $n > M$ the input is over, so $|h[n]| \le \sum_j |a_j|\, |h[n-j]|$ gives $m_n \le L\, m_{n-1}$. Hence the transform of $h$ converges at least for $|z| > L$.

::: definition def:ztrf-transfer-function (Transfer function)
Let an LTI system have the impulse response $h$ with a nonempty region of convergence. Its **transfer function** is the z-transform $H(z) = \sum_n h[n]\, z^{-n}$ of $h$, together with the region of convergence.
:::

::: lean def:ztrf-transfer-function
:::

For the recursion, put $x = \delta$ in @eq:ztrf-recursion and take transforms. A delay by $j$ steps is a factor $z^{-j}$, so
$$ H(z) = \frac{B(z)}{A(z)} , \qquad B(z) = \sum_{k=0}^{M} b_k\, z^{-k} , \qquad A(z) = 1 - \sum_{j=1}^{N} a_j\, z^{-j} . $$ {#eq:ztrf-quotient}
The taps stand in the numerator, and the old outputs in the denominator with the opposite sign. On the unit circle it is @eq:ltis-rational. The recursion at the start of this section has $H(z) = \frac{1}{1 - 1/z + 1/(4z^2)} = \frac{1}{(1 - 0.5/z)^2}$, which explains the numbers.

## Poles and powers

Both $A$ and $B$ are polynomials in $w = \frac1z$. We say that $H = B/A$ is in lowest terms if $b_M \ne 0$, if $a_N \ne 0$ or $N = 0$, and if $A$ and $B$ have no common zero. The constant term of $A$ is $1$, so
$$ A(z) = \prod_{i=1}^{\ell} \Big( 1 - \frac{p_i}{z} \Big)^{m_i} , \qquad m_1 + \dots + m_\ell = N , $$ {#eq:ztrf-factored}
with distinct numbers $p_i \ne 0$. We always name a pole by its place $p_i$ in the plane of $z$, not by the zero $\frac{1}{p_i}$ of $A$ in $w$.

::: theorem thm:ztrf-rational (Impulse responses of recursions) {lean="none: the impulse responses of a recursion as sums of polynomials times powers of the poles need partial fractions for rational functions, which Mathlib does not have in this form"}
Let $H = B/A$ be in lowest terms, with $A$ as in @eq:ztrf-factored, and let $h$ be the impulse response of the recursion @eq:ztrf-recursion with a zero past.

(a) There are polynomials $q_1, \dots, q_\ell$, where $q_i$ has exactly the degree $m_i - 1$, such that
$$ h[n] = \sum_{i=1}^{\ell} q_i(n)\, p_i^n \qquad \text{for all } n \ge 0 \text{ with } n > M - N . $$ {#eq:ztrf-powers}
For $0 \le n \le M - N$ there are numbers $s_n$ with $h[n] = s_n + \sum_i q_i(n)\, p_i^n$, and $s_{M-N} \ne 0$.

(b) The region of convergence of $h$ is $|z| > \max_i |p_i|$. If $N = 0$ it is $\mathbb{C} \setminus \{0\}$.

(c) In $\mathbb{C} \setminus \{0\}$ the poles of $H$ are the $p_i$, with the orders $m_i$. At $0$ the function $H$ has a pole of order $M - N$ if $M > N$, a zero of order $N - M$ if $M < N$, and a value that is not $0$ if $M = N$.
:::

::: proof
For $N = 0$ we have $h[n] = b_n$, and all parts follow. Let $N \ge 1$. The zeros of $A$ in $w$ are the points $\frac{1}{p_i}$, with the orders $m_i$. By @cor:laur-partial-fractions
$$ \frac BA = \sum_{n=0}^{M-N} s_n w^n + \sum_{i=1}^{\ell} \sum_{l=1}^{m_i} \frac{A_{il}}{(w - 1/p_i)^l} , \qquad A_{i m_i} \ne 0 . $$
The first sum is the quotient in the division of $B$ by $A$. It has the degree $M - N$, and it is $0$ if $M < N$. For $|w| < \min_i \frac{1}{|p_i|}$ we expand each fraction. Since $w - \frac{1}{p} = -\frac1p (1 - pw)$,
$$ \frac{1}{(w - 1/p)^l} = \frac{(-p)^l}{(1 - pw)^l} = (-p)^l \sum_{n \ge 0} \binom{n + l - 1}{l - 1}\, p^n w^n . $$
The binomial coefficient is a polynomial in $n$ of degree $l - 1$. So the terms with the pole $p_i$ add up to $\sum_n q_i(n) p_i^n w^n$. The degree of $q_i$ is $m_i - 1$, because only the term with $l = m_i$ reaches this degree, and its factor $A_{i m_i}$ is not $0$. The transform of $h$ is the power series $\sum_{n \ge 0} h[n] w^n$, and it equals $B/A$ near $w = 0$. Its coefficients are unique, which gives (a).

(b) The expansion shows convergence for $|w| < \min_i \frac{1}{|p_i|}$. A larger region would contain a point $p_i$, and $H$ would be holomorphic there. But $B(p_i) \ne 0 = A(p_i)$, so $H$ is unbounded near $p_i$.

(c) The orders at the $p_i$ follow from @eq:ztrf-factored and $B(p_i) \ne 0$. As $z \to 0$, that is, $|w| \to \infty$, the quotient $B/A$ behaves like $-\frac{b_M}{a_N} w^{M-N}$, with a factor that is not $0$.
:::

So each pole gives one kind of motion. A pole $0 < p < 1$ gives a decay, and a simple pair $re^{\pm i\theta}$ of a real recursion gives $r^n$ times a tone of the frequency $\theta$. A pole at $0$ only changes the first $M - N + 1$ samples.

::: example ex:ztrf-double-pole (A double pole and two exceptional samples)
Let $y[n] = x[n] + x[n-3] + y[n-1] - \frac14 y[n-2]$. Here $M = 3$ and $N = 2$. With $g[n] = (n+1) 2^{-n}$ for $n \ge 0$ we get $h[n] = g[n] + g[n-3]$. For $n \ge 3$ this is $\frac{n+1}{2^n} + \frac{8(n-2)}{2^n} = \frac{9n - 15}{2^n}$, a polynomial of degree $1$ times $0.5^n$. The theorem says that this formula holds already for $n > M - N = 1$. At $n = 2$ it gives $\frac34 = g[2]$. At $n = 0$ and $n = 1$ it gives $-15$ and $-3$, but the samples are $1$ and $1$. So $s_0 = 16$ and $s_1 = 4$, and the division of $1 + w^3$ by $1 - w + \frac14 w^2$ has the quotient $16 + 4w$.
:::

::: example ex:ztrf-fibonacci (The Fibonacci numbers)
The recursion $y[n] = x[n] + y[n-1] + y[n-2]$ answers the impulse with $1, 1, 2, 3, 5, 8, \dots$, the Fibonacci numbers. Its transfer function is $H(z) = \frac{1}{1 - 1/z - 1/z^2}$. The poles are the roots of $z^2 - z - 1$, namely $\varphi = \frac{1 + \sqrt5}{2} = 1.618$ and $\psi = \frac{1 - \sqrt5}{2} = -0.618$. By the theorem $h[n] = c\, \varphi^n + d\, \psi^n$ for $n \ge 0$, and $h[0] = h[1] = 1$ gives $h[n] = \frac{1}{\sqrt5} (\varphi^{n+1} - \psi^{n+1})$. The region is $|z| > 1.618$, and it does not contain the unit circle. The filter is unstable: one knock at the time $0$ gives the output $h[50] = 20\,365\,011\,074$.
:::

::: check chk:ztrf-difference
1. Find the transfer function of $y[n] = 2x[n] - x[n-1] + 0.9\, y[n-1]$, its pole and its zero.
2. Find $h[n]$ for $H(z) = \frac{1}{(1 - 1/z)(1 - 0.5/z)}$ with the region $|z| > 1$. Compute the first four samples in two ways.
3. A causal recursion has $H(z) = \frac{1}{1 + 0.81/z^2}$. What are its poles? With which period does $h$ change its sign pattern?
:::
