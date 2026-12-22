---
title: Where a Dirichlet series converges
---

::: definition def:ands-dirichlet-series (Dirichlet series)
Let $a_1, a_2, \dots$ be complex numbers. The Dirichlet series with these coefficients is the series
$$ F(s) = \sum_{n = 1}^{\infty} \frac{a_n}{n^s} $$
with the complex variable $s = \sigma + it$. It converges at $s$ if the partial sums $\sum_{n \le N} a_n n^{-s}$ have a limit.
:::

A power series converges in a disc, and it converges absolutely at each point inside. For Dirichlet series both parts of this picture change. Look at the alternating series
$$ \sum_{n = 1}^{\infty} \frac{(-1)^{n + 1}}{n^s} = 1 - \frac{1}{2^s} + \frac{1}{3^s} - \frac{1}{4^s} + \cdots . $$ {#eq:ands-alternating}
For real $s > 0$ the terms decrease to 0 with alternating signs, so the series converges. For $\sigma \le 0$ the terms do not tend to 0, and it diverges. But the series of the absolute values is $\zeta(\sigma)$, which needs $\sigma > 1$. In the strip $0 < \sigma \le 1$ the series lives only by the signs. At $s = \frac12$ the partial sums $S_{1000} = 0.5891$ and $S_{1001} = 0.6207$ lie on the two sides of the limit $0.6049$. At $s = -\frac15$ they are $-1.5371$ and $2.4448$. @fig:ands-half-planes shows the same at three complex points.

::: figure fig:ands-half-planes {fig=t3-ands-half-planes width=1}
(a) The alternating series converges for $\sigma > 0$ (light), and converges absolutely for $\sigma > 1$ (dark). The three marked points have $t = 5$. (b) to (d) Its partial sums $S_1, \dots, S_{40}$ in the complex plane at these points, joined in their order.
:::

## The half-plane and the angle

::: theorem thm:ands-convergence (Convergence in a half-plane)
Let the Dirichlet series $F(s) = \sum a_n n^{-s}$ converge at $s_0 = \sigma_0 + it_0$. This may be conditional convergence.

(a) The series converges at every $s$ with $\sigma > \sigma_0$. For each angle $0 < \alpha < \frac\pi2$ it converges uniformly on the set of $s_0$ and all $s$ with $\lvert \arg(s - s_0) \rvert \le \alpha$.

(b) The function $F$ is holomorphic for $\sigma > \sigma_0$, and there $F^{(k)}(s) = \sum_{n = 1}^{\infty} \frac{(-\log n)^k a_n}{n^s}$ for each $k \ge 1$.
:::

::: proof
(a) Let $\varepsilon > 0$. Choose $N$ such that $R(u) = \sum_{N < n \le u} a_n n^{-s_0}$ satisfies $\lvert R(u) \rvert \le \varepsilon$ for all $u > N$. Let $w = s - s_0$ have the real part $\delta > 0$. For $M > N$, partial summation with the coefficients $a_n n^{-s_0}$, with $f(u) = u^{-w}$ and with $m = N + 1$ gives
$$ \sum_{N < n \le M} \frac{a_n}{n^s} = R(M) M^{-w} + w \int_{N + 1}^{M} R(u)\, u^{-w - 1}\, du . $$ {#eq:ands-tail}
Here $\lvert u^{-w - 1} \rvert = u^{-\delta - 1}$, and $\int_1^\infty u^{-\delta - 1}\, du = \frac1\delta$. So
$$ \Big\lvert \sum_{N < n \le M} \frac{a_n}{n^s} \Big\rvert \le \varepsilon + \varepsilon\, \frac{\lvert w \rvert}{\delta} = \varepsilon \Big( 1 + \frac{1}{\cos \arg w} \Big) \le \varepsilon \Big( 1 + \frac{1}{\cos \alpha} \Big) , $$
when $\lvert \arg w \rvert \le \alpha$. The number $N$ does not depend on $s$. At $s = s_0$ the sum is at most $\varepsilon$. By Cauchy's criterion the series converges uniformly on the set. Each $s$ with $\sigma > \sigma_0$ lies in such a set.

(b) On a closed disc in the half-plane $\sigma > \sigma_0$ the continuous function $\lvert \arg(s - s_0) \rvert$ has a largest value, and it is less than $\frac\pi2$. So by (a) the partial sums converge uniformly on each closed disc. By @thm:cif-weierstrass the limit is holomorphic and we may differentiate term by term.
:::

The factor $\frac{\lvert w \rvert}{\delta} = \frac{1}{\cos \arg w}$ is all that we lose (@fig:ands-sector). It has no bound when $s$ comes close to the line $\sigma = \sigma_0$ far from $s_0$. Can a better proof give uniform convergence on the whole half-plane? The next example says no.

::: figure fig:ands-sector {fig=t3-ands-sector width=0.9}
(a) The angle with the vertex $s_0$ in which the convergence is uniform. For $w = s - s_0$ the ratio of $\lvert w \rvert$ and the real part $\delta$ is $1/\cos \arg w$. (b) This ratio as a function of the angle.
:::

::: example ex:ands-not-uniform (Not uniform in the half-plane)
Let $F(s) = \sum_{n \ge 2} \frac{1}{n^s \log n}$ and $s_0 = 1 + i$.

The series converges at $s_0$. To see this, compare $n^{-1 - i}$ with an integral. For $n \le u \le n + 1$ we have $\lvert n^{-1 - i} - u^{-1 - i} \rvert \le \frac{2}{n^2}$, since the derivative of $u^{-1 - i}$ has the absolute value $\sqrt2\, u^{-2}$. And $\int_1^x u^{-1 - i}\, du = i(x^{-i} - 1)$ is bounded. So the sums $S(x) = \sum_{2 \le n \le x} n^{-1 - i}$ are bounded. By partial summation the sum of $\frac{1}{n^{1 + i} \log n}$ up to $x$ is $\frac{S(x)}{\log x} + \int_2^x \frac{S(u)}{u \log^2 u}\, du$, and this has a limit.

At $s = 1$ the series $\sum \frac{1}{n \log n}$ diverges by the integral test. The terms are positive, so $F(\sigma)$ has no bound as $\sigma \to 1$ from the right. If the convergence were uniform for $\sigma > 1$, then $F$ would differ from one of its partial sums by at most 1 at all these $s$. But a partial sum is bounded near $s = 1$, and $F$ is not. So the convergence is not uniform for $\sigma > 1$. An angle at $1 + i$ avoids the point 1.
:::

## The two abscissas

Let $\sigma_c$ be the infimum of the numbers $\operatorname{Re} s$ of the points $s$ where the series converges. By @thm:ands-convergence it converges for $\sigma > \sigma_c$, and it diverges for $\sigma < \sigma_c$. The number $\sigma_c$ is the **abscissa of convergence** of the series. We put $\sigma_c = -\infty$ if it converges everywhere and $\sigma_c = \infty$ if it converges nowhere. On the line $\sigma = \sigma_c$ the series can converge at all points, at some points or at none.

Absolute convergence depends only on $\sigma$, and it is better for a larger $\sigma$. So there is also a number $\sigma_a$ such that the series converges absolutely for $\sigma > \sigma_a$ and does not for $\sigma < \sigma_a$. It is the **abscissa of absolute convergence**.

::: proposition prop:ands-abscissas (The distance of the abscissas)
For every Dirichlet series $\sigma_c \le \sigma_a \le \sigma_c + 1$.
:::

::: proof
The first inequality is true because absolute convergence gives convergence. For the second let the series converge at $s_0$, and let $\sigma > \sigma_0 + 1$. The terms $a_n n^{-s_0}$ tend to 0, so there is a $C$ with $\lvert a_n \rvert n^{-\sigma_0} \le C$ for all $n$. Then $\lvert a_n n^{-s} \rvert \le C n^{-(\sigma - \sigma_0)}$, and $\sum n^{-(\sigma - \sigma_0)}$ converges. So $\sigma_a \le \sigma_0 + 1$ for each such $\sigma_0$.
:::

The alternating series has $\sigma_c = 0$ and $\sigma_a = 1$, so the distance 1 occurs. For coefficients $\ge 0$ the two numbers are equal. In @exr:ands-gap you build a series for each distance between 0 and 1.

## The function as an integral

If you know the sums $A(x)$, you know $F(s)$.

::: proposition prop:ands-integral-formula (Integral formula)
Let $A(x) = \sum_{n \le x} a_n$, and let $\sigma_c$ be the abscissa of convergence of $F(s) = \sum a_n n^{-s}$. For each $\theta > \max(0, \sigma_c)$ we have $A(x) = O(x^\theta)$ for $x \ge 1$. The constant depends on $\theta$ and the sequence. For $\sigma > \max(0, \sigma_c)$
$$ F(s) = s \int_1^\infty \frac{A(x)}{x^{s + 1}}\, dx , $$ {#eq:ands-integral-formula}
and the integral converges absolutely.
:::

::: proof
The series converges at $\theta$, so the sums $B(x) = \sum_{n \le x} a_n n^{-\theta}$ are bounded, $\lvert B(x) \rvert \le C$. Partial summation with the coefficients $a_n n^{-\theta}$ and $f(u) = u^\theta$ gives
$$ \lvert A(x) \rvert = \Big\lvert B(x) x^\theta - \theta \int_1^x B(u) u^{\theta - 1}\, du \Big\rvert \le C x^\theta + C (x^\theta - 1) \le 2C x^\theta . $$
Now let $\sigma > \max(0, \sigma_c)$, and choose $\theta$ between these two numbers. Partial summation with $a_n$ and $f(u) = u^{-s}$ gives
$$ \sum_{n \le x} \frac{a_n}{n^s} = \frac{A(x)}{x^s} + s \int_1^x \frac{A(u)}{u^{s + 1}}\, du . $$
The first term is at most $2C x^{\theta - \sigma}$ and tends to 0. The integrand is at most $2C u^{\theta - \sigma - 1}$, so the integral converges absolutely.
:::

For $a_n = 1$ the formula says $\zeta(s) = s \int_1^\infty \lfloor x \rfloor x^{-s - 1}\, dx$ for $\sigma > 1$. For the alternating series $A(x)$ is only 1 or 0, and the integral converges absolutely for $\sigma > 0$, although the series does not for $\sigma \le 1$.

::: pitfall pit:ands-zero
The condition $\sigma > 0$ is necessary. Let $a_1 = 1$ and $a_n = 0$ for $n \ge 2$. Then $F(s) = 1$ for all $s$ and $\sigma_c = -\infty$. But $A(x) = 1$ for $x \ge 1$, and $\int_1^\infty x^{-s - 1}\, dx$ diverges for $\sigma \le 0$.
:::

What changes when the series converges at $0$? Then $A(x)$ has the limit $F(0)$, and in general this limit is not 0. We take the tail $R(x) = F(0) - A(x) = \sum_{n > x} a_n$ in place of $A(x)$. For every $\sigma > \sigma_c$, also for a negative one, we get
$$ F(s) = F(0) - s \int_1^\infty \frac{R(x)}{x^{s + 1}}\, dx . $$ {#eq:ands-tail-formula}
Put $A = F(0) - R$ in the last equation of the proof. The terms with $F(0)$ add to $F(0)$, and the others are $-\frac{R(x)}{x^s} - s \int_1^x \frac{R(u)}{u^{s + 1}}\, du$. Suppose $\sigma_c < 0$, and take $\theta$ with $\sigma_c < \theta < \min(0, \sigma)$. The first argument of the proof, for a sum over $n > x$, gives $R(x) = O(x^\theta)$. So the boundary term tends to 0 and the integral converges. If $\sigma_c = 0$, then $\sigma > 0$, and it is enough that $R(x)$ is bounded.

::: check chk:ands-convergence
1. A series converges at $2 + 3i$ and diverges at $1 - i$. What do you know about $\sigma_c$ and $\sigma_a$?
2. The coefficients satisfy $\lvert a_n \rvert \le 5 \sqrt n$. For which $s$ can you be sure that the series converges?
3. Use @eq:ands-integral-formula to show that $\big\lvert \sum (-1)^{n + 1} n^{-s} \big\rvert \le \frac{\lvert s \rvert}{\sigma}$ for $\sigma > 0$.
:::
