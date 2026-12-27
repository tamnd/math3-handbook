---
title: Solutions
---

## Check yourself

::: answer chk:fs-pointwise
1. At $x = 0$ every $f_n(0) = 0$. For $x > 0$, $f_n(x) = 1 - \dfrac{1}{1 + nx}$ and $1/(1 + nx) \le 1/(nx) \to 0$, so $f_n(x) \to 1$. The limit is 0 at 0 and 1 for $x > 0$. It is not continuous at 0.
2. At $x = 0$ the limit is 1. For $x \ne 0$, $0 < 1/(1 + nx^2) < 1/(nx^2) \to 0$, so the limit is 0.
3. Take the tents of @fig:fs-moving-bump with the height $2n^2$: $f_n$ is the tent on $[0, 1/n]$ with the peak $2n^2$ at $1/(2n)$, and $f_n = 0$ on $[1/n, 1]$. Then $f_n(0) = 0$, and for $x > 0$ we have $f_n(x) = 0$ once $1/n \le x$. The area of the triangle is $\tfrac12 \cdot \tfrac1n \cdot 2n^2 = n$.
:::

::: answer chk:fs-uniform
1. For $x \in [0, 1]$, $x - x^2 = \tfrac14 - (x - \tfrac12)^2 \in [0, \tfrac14]$, and the value $\tfrac14$ is taken at $x = \tfrac12$. So $\lVert x - x^2 \rVert_{[0, 1]} = \tfrac14$.
2. Yes. For $x \ge 0$, $0 \le \dfrac{x}{1 + nx} \le \dfrac{x}{nx} = \dfrac1n$ when $x > 0$, and the value is 0 at $x = 0$. So $\lVert f_n \rVert_{[0, \infty)} \le 1/n \to 0$.
3. On $\mathbb{R}$, no: $f_n(n) = 1$, so $\lVert f_n \rVert_{\mathbb{R}} \ge 1$ for every $n$. On $[-5, 5]$, yes: $\lVert f_n \rVert_{[-5, 5]} = 5/n \to 0$.
:::

::: answer chk:fs-continuity
1. No. The functions are continuous on $[0, 1]$, so a uniform limit is continuous by @thm:uniform-limit-continuous, and the step function is not continuous at $\tfrac12$.
2. No. The pointwise limit is 0 on $[0, 1)$ and $\tfrac12$ at 1. It is not continuous at 1, so by @cor:fs-jump-not-uniform the convergence is not uniform.
3. The functions $x/n$ and the limit 0 are continuous on $[0, 1]$, and $x/(n+1) \le x/n$ for $x \ge 0$, so the sequence decreases at each point. @prop:fs-dini gives uniform convergence. Directly, $\lVert f_n \rVert_{[0, 1]} = 1/n$, taken at $x = 1$.
:::

::: answer chk:fs-integrals-derivatives
1. For $x \in [0, \tfrac12]$,
$$ 0 \le x - \frac{x}{1 + x^n} = \frac{x^{n+1}}{1 + x^n} \le x^{n+1} \le 2^{-n-1} , $$
so the convergence is uniform. By @thm:uniform-limit-integral the integrals tend to $\int_0^{1/2} x\,dx = \tfrac18$.
2. Yes, $\lVert x^n/n \rVert_{[0, 1]} = 1/n \to 0$. The derivatives are $f_n'(x) = x^{n-1}$. They tend to 0 on $[0, 1)$ and to 1 at $x = 1$, so the limit is not continuous, and the convergence of $f_n'$ is not uniform (@cor:fs-jump-not-uniform).
3. We use it to define $f(c)$, the start of $f(x) = f(c) + \int_c^x g$. Without it the derivatives give no control of the heights. The constants $f_n = n$ have $f_n' = 0$, which tends to 0 uniformly, but $(f_n)$ has no limit at any point.
:::

::: answer chk:fs-m-test
1. For all $x \in \mathbb{R}$, $0 < \dfrac{1}{k^2 + x^2} \le \dfrac{1}{k^2}$, and $\sum 1/k^2$ converges by @prop:p-series. The M-test gives uniform convergence on $\mathbb{R}$. Each term is continuous, so the sum is continuous on each $[a, b]$ by @cor:fs-termwise, and so on $\mathbb{R}$.
2. With $M_k = 1/k^2$, @eq:fs-m-tail gives the bound $\sum_{k > 10} 1/k^2$. Since $\dfrac{1}{k^2} < \dfrac{1}{k - 1} - \dfrac1k$, the sum telescopes to less than $\tfrac{1}{10}$. So $|f(x) - s_{10}(x)| < 0.1$ for all $x \in [-1, 1]$.
3. On $[-\tfrac12, \tfrac12]$, yes: $|x^k/k| \le 2^{-k} = M_k$, and $\sum 2^{-k}$ converges. On $[-1, 1]$, no: the smallest possible $M_k$ is $\sup_{[-1, 1]} |x^k/k| = 1/k$, and $\sum 1/k$ diverges. The series even diverges at $x = 1$.
:::

::: answer chk:fs-nowhere-differentiable
1. $T(\tfrac18) = s(\tfrac18) + \tfrac12 s(\tfrac14) + \tfrac14 s(\tfrac12) = \tfrac18 + \tfrac18 + \tfrac18 = \tfrac38$; the other terms are 0, since $2^k/8$ is an integer for $k \ge 3$. Also $T(\tfrac34) = s(\tfrac34) + \tfrac12 s(\tfrac32) = \tfrac14 + \tfrac14 = \tfrac12$.
2. For $x = 0$ we get $u_n = 0$ and $v_n = 2^{-n}$. For $k < n$, $s$ has slope $+1$ on $[0, 2^{k-n}]$, so each sign is $+1$, and $D_1 = 1$, $D_2 = 2$, $D_3 = 3$. Directly: $T(\tfrac12) = \tfrac12$, $T(\tfrac14) = \tfrac12$ and $T(\tfrac18) = \tfrac38$ give $D_1 = \tfrac12 / \tfrac12 = 1$, $D_2 = \tfrac12 / \tfrac14 = 2$ and $D_3 = \tfrac38 / \tfrac18 = 3$.
3. Each term $2^{-k}\cos(3^k \pi x)$ is continuous, and $|2^{-k}\cos(3^k \pi x)| \le 2^{-k} = M_k$ with $\sum M_k = 2$. By @cor:fs-termwise the sum is continuous on each $[a, b]$, so on $\mathbb{R}$.
:::

::: answer chk:fs-approximation
1. For $n = 2$ the values $f(0), f(\tfrac12), f(1)$ are $\tfrac12, 0, \tfrac12$, and the weights at $x = \tfrac12$ are $\tfrac14, \tfrac12, \tfrac14$. So $B_2 f(\tfrac12) = \tfrac18 + 0 + \tfrac18 = \tfrac14$. For $n = 3$ the values are $\tfrac12, \tfrac16, \tfrac16, \tfrac12$, and the weights are $\tfrac18, \tfrac38, \tfrac38, \tfrac18$. So $B_3 f(\tfrac12) = \tfrac{1}{16} + \tfrac{1}{16} + \tfrac{1}{16} + \tfrac{1}{16} = \tfrac14$.
2. Round 1 gives $c = (\tfrac12 \cdot \tfrac12 + \tfrac12 \cdot 0, \tfrac12 \cdot 0 + \tfrac12 \cdot \tfrac12) = (\tfrac14, \tfrac14)$. Round 2 gives $\tfrac12 \cdot \tfrac14 + \tfrac12 \cdot \tfrac14 = \tfrac14$. This agrees with item 1.
3. $B_n f = 3 B_n 1 - 2 B_n x = 3 - 2x$, by the first two sums of @eq:fs-moments. Bernstein polynomials reproduce linear functions.
:::

## Exercises

::: solution exr:fs-decide
1. The limit is 0, and $\lVert x^2/n \rVert_{[0, 2]} = 4/n \to 0$, so the convergence is uniform.
2. On $[0, 1]$ the limit is 1 at $x = 0$ and 0 for $x > 0$, since $1/(1 + nx) \le 1/(nx)$. The limit is not continuous, so the convergence is not uniform (@cor:fs-jump-not-uniform); for example $f_n(1/n) = \tfrac12$. On $[1, 2]$ the limit is 0, and $0 < f_n(x) \le 1/(1 + n)$, so the convergence is uniform.
3. $f_n(x) = x^n(1 - x)$. At $x = 1$ it is 0, and for $0 \le x < 1$ it tends to 0 by @prop:geometric-sequence-limit. The derivative $f_n'(x) = x^{n-1}\big(n - (n+1)x\big)$ is positive before $x = n/(n+1)$ and negative after it, so
$$ \lVert f_n \rVert_{[0, 1]} = f_n\Big(\frac{n}{n+1}\Big) = \Big(\frac{n}{n+1}\Big)^n \frac{1}{n+1} \le \frac{1}{n+1} , $$
and the convergence is uniform.
4. The limit is 0 at each point, but $f_n(n) = 1$, so $\lVert f_n \rVert_{\mathbb{R}} \ge 1$, and the convergence is not uniform.
:::

::: solution exr:fs-norms
1. Let $g(x) = x - x^3$. Then $g'(x) = 1 - 3x^2$, which is positive on $[0, 1/\sqrt3)$ and negative on $(1/\sqrt3, 1]$, and $g \ge 0$ on $[0, 1]$. So the maximum is $g(1/\sqrt 3) = \dfrac{1}{\sqrt3} - \dfrac{1}{3\sqrt3} = \dfrac{2}{3\sqrt3} = \dfrac{2\sqrt3}{9} \approx 0.385$.
2. $0 < 1/(1 + x^2) \le 1$, with the value 1 at $x = 0$. The norm is 1.
3. For $x \in [-1, 1]$, $|x^2 - x| \le x^2 + |x| \le 2$, and the value at $x = -1$ is 2. The norm is 2.
:::

::: solution exr:fs-two-limits
1. For fixed $m$, $m/(m + n) \to 0$ as $n \to \infty$, so the first iterated limit is 0. For fixed $n$, $m/(m + n) = 1/(1 + n/m) \to 1$ as $m \to \infty$, so the second is 1.
2. Each $f_n$ is continuous at 0 with $f_n(0) = 0$, so $\lim_{x \to 0^+} f_n(x) = 0$, and the first iterated limit is 0. For $x > 0$ the limit in $n$ is 1 (@chk:fs-pointwise), so the second iterated limit is 1. The convergence on $(0, 1]$ is not uniform. If $\lVert f_n - 1 \rVert_{(0, 1]} < \tfrac12$ for some $n$, then $f_n(x) > \tfrac12$ for all $x \in (0, 1]$, and so $\lim_{x \to 0^+} f_n(x) \ge \tfrac12$, which is false. Directly, $f_n(1/n) = \tfrac12$.
:::

::: solution exr:fs-tent-heights
1. $G_n(0) = 0$. For $x > 0$, $G_n(x) = 0$ once $1/n \le x$. So $G_n \to 0$ at each point. The area of the triangle is $\int_0^1 G_n = \tfrac12 \cdot \tfrac1n \cdot c_n = \dfrac{c_n}{2n}$, and $\lVert G_n \rVert_{[0, 1]} = c_n$.
2. The integrals tend to 0 exactly when $c_n/n \to 0$. The convergence is uniform exactly when $c_n \to 0$. For $c_n = \sqrt n$ the integrals are $1/(2\sqrt n) \to 0$, while $\lVert G_n \rVert = \sqrt n \to \infty$. So the integrals of the limit can be the limit of the integrals without uniform convergence: @thm:uniform-limit-integral gives a sufficient condition, not a necessary one.
:::

::: solution exr:fs-m-test-apply
1. $|x^k/k^3| \le 1/k^3 = M_k$ on $[-1, 1]$, and $\sum 1/k^3$ converges (@prop:p-series). For $k \ge 2$,
$$ \frac12 \left( \frac{1}{(k-1)k} - \frac{1}{k(k+1)} \right) = \frac12 \cdot \frac{(k + 1) - (k - 1)}{(k-1)k(k+1)} = \frac{1}{k(k^2 - 1)} > \frac{1}{k^3} . $$
The sum over $k > n$ telescopes, so $\sum_{k > n} 1/k^3 < \dfrac{1}{2n(n+1)} < \dfrac{1}{2n^2}$, and @eq:fs-m-tail gives $|f(x) - s_n(x)| < 1/(2n^2)$ on $[-1, 1]$.
2. $|(x/2)^k| \le 2^{-k} = M_k$, and $\sum_{k > n} 2^{-k} = 2^{-n}$. The error is at most $2^{-n}$.
3. $\left| \dfrac{x^k}{k\,3^k} \right| \le \dfrac{2^k}{k\,3^k} \le \left(\tfrac23\right)^k = M_k$ on $[-2, 2]$, and $\sum_{k > n} (\tfrac23)^k = 2 (\tfrac23)^n$ by @prop:ser-geometric. The error is at most $2(\tfrac23)^n$.
:::

::: solution exr:fs-sum-product
1. For $x \in D$, $|(f_n + g_n)(x) - (f + g)(x)| \le |f_n(x) - f(x)| + |g_n(x) - g(x)|$, so @prop:fs-norm-rules gives $\lVert (f_n + g_n) - (f + g) \rVert_D \le \lVert f_n - f \rVert_D + \lVert g_n - g \rVert_D \to 0$.
2. $f_n \to x$ uniformly, since $\lVert f_n - x \rVert_{\mathbb{R}} = 1/n$. But $f_n(x)g_n(x) - x^2 = 2x/n + 1/n^2$, which is $2 + 1/n^2$ at $x = n$. So $\lVert f_n g_n - x^2 \rVert_{\mathbb{R}} \ge 2$ for all $n$.
3. Write $f_n g_n - fg = f_n(g_n - g) + (f_n - f) g$. There is an $N$ with $\lVert f_n - f \rVert_D \le 1$ for $n \ge N$, and then $|f_n(x)| \le \lVert f \rVert_D + 1$. So for $n \ge N$,
$$ \lVert f_n g_n - fg \rVert_D \le (\lVert f \rVert_D + 1)\,\lVert g_n - g \rVert_D + \lVert g \rVert_D\,\lVert f_n - f \rVert_D \to 0 . $$
:::

::: solution exr:fs-dini-apply
1. $f_n(x) = 1 - \dfrac{1}{1 + nx}$, and for $x \ge 0$, $1 + nx \le 1 + (n+1)x$ gives $f_n(x) \le f_{n+1}(x)$. On $[1, 2]$ the functions $f_n$ and the limit 1 are continuous, the interval is closed and bounded, and the sequence increases, so @prop:fs-dini gives uniform convergence.
2. $|f_n(x) - 1| = \dfrac{1}{1 + nx}$ is largest at $x = 1$, so $\lVert f_n - 1 \rVert_{[1, 2]} = \dfrac{1}{1 + n}$.
3. The limit on $[0, 1]$ is 0 at $x = 0$ and 1 for $x > 0$. It is not continuous, so the hypothesis "$f$ continuous" fails. The convergence on $[0, 1]$ is not uniform.
:::

::: solution exr:fs-sqrt-bound
1. From $p_2(x) = x - x^2/8$ we get $p_2(x)^2 = x^2 - x^3/4 + x^4/64$, and
$$ p_3(x) = p_2(x) + \tfrac12\big(x - p_2(x)^2\big) = \tfrac32 x - \tfrac58 x^2 + \tfrac18 x^3 - \tfrac{1}{128} x^4 . $$
So $p_3(1) = \tfrac{192 - 80 + 16 - 1}{128} = \tfrac{127}{128}$.
2. By @sec:fs-continuity, $0 \le p_n(x) \le \sqrt x$ and $\sqrt x - p_{n+1}(x) = (\sqrt x - p_n(x))\big(1 - \tfrac12(\sqrt x + p_n(x))\big)$. Since $p_n(x) \ge 0$, the second factor is at most $1 - \tfrac{\sqrt x}{2}$, and it is at least $1 - \sqrt x \ge 0$. So $\sqrt x - p_{n+1}(x) \le (\sqrt x - p_n(x))(1 - \tfrac{\sqrt x}2)$, and induction from $\sqrt x - p_0(x) = \sqrt x$ gives the bound.
3. Let $g(y) = y(1 - y/2)^n$. Then $g'(y) = (1 - y/2)^{n-1}\big(1 - \tfrac{(n+1)y}{2}\big)$, which is positive for $0 \le y < 2/(n+1)$ and negative for $2/(n+1) < y \le 1$. So $g(y) \le g\big(2/(n+1)\big) = \dfrac{2}{n+1}\Big(\dfrac{n}{n+1}\Big)^n \le \dfrac{2}{n+1}$ on $[0, 1]$. With $y = \sqrt x$, part 2 gives $0 \le \sqrt x - p_n(x) \le 2/(n+1)$.
4. For $t \in [-1, 1]$ put $x = t^2 \in [0, 1]$. Then $\sqrt x = |t|$, so $\big| |t| - p_n(t^2) \big| = \sqrt x - p_n(x) \le 2/(n+1)$.
:::

::: solution exr:fs-integral-limit
1. $f_n(0) = f_n(1) = 0$. For $0 < x < 1$ put $r = 1 - x^2 \in (0, 1)$. Then $f_n(x) = x \cdot n r^n \to 0$ by @prop:seq-power-over-exp.
2. The derivative of $F(x) = -\dfrac{n(1 - x^2)^{n+1}}{2(n+1)}$ is $-\dfrac{n(n+1)(1 - x^2)^n(-2x)}{2(n+1)} = nx(1 - x^2)^n$. So $\int_0^1 f_n = F(1) - F(0) = \dfrac{n}{2(n+1)} \to \dfrac12$, while the integral of the limit is 0.
3. The theorem needs uniform convergence, and here it fails: if it held, the integrals would tend to 0. Bernoulli's inequality with $h = -1/n^2$ gives $(1 - 1/n^2)^n \ge 1 - 1/n$, so $f_n(1/n) = (1 - 1/n^2)^n \ge 1 - 1/n \ge \tfrac12$ for $n \ge 2$, and $\lVert f_n \rVert_{[0, 1]} \ge \tfrac12$.
:::

::: solution exr:fs-termwise
1. Multiply by $x$: $\sum_{k \ge 1} k x^k = x/(1 - x)^2$ for $|x| < 1$. Fix $r < 1$ and work on $[-r, r]$. Put $u_k(x) = k x^k$, so $u_k'(x) = k^2 x^{k-1}$, with $|u_k| \le k r^k$ and $|u_k'| \le k^2 r^{k-1}$. Both $\sum k r^k$ and $\sum k^2 r^{k-1}$ converge by @thm:ratio-test, since the ratios tend to $r < 1$. By @cor:fs-termwise,
$$ \sum_{k \ge 1} k^2 x^{k-1} = \left( \frac{x}{(1 - x)^2} \right)' = \frac{(1 - x)^2 + 2x(1 - x)}{(1 - x)^4} = \frac{1 + x}{(1 - x)^3} $$
for $|x| \le r$. Each $x$ with $|x| < 1$ lies in such an interval.
2. At $x = \tfrac12$: $\sum k/2^k = \tfrac12 \sum k (\tfrac12)^{k-1} = \tfrac12 \cdot 4 = 2$, and $\sum k^2/2^k = \tfrac12 \cdot \dfrac{3/2}{1/8} = \tfrac12 \cdot 12 = 6$.
:::

::: solution exr:fs-takagi-values
1. $s(-y) = s(y)$ and $s(y + m) = s(y)$ for each integer $m$. So $s(2^k(1 - x)) = s(2^k - 2^k x) = s(-2^k x) = s(2^k x)$, term by term.
2. $T(x/2) = s(x/2) + \sum_{k \ge 1} \dfrac{s(2^{k-1}x)}{2^k} = s(x/2) + \dfrac12 \sum_{j \ge 0} \dfrac{s(2^j x)}{2^j} = s(x/2) + \tfrac12 T(x)$, and $s(x/2) = x/2$ for $x/2 \in [0, \tfrac12]$.
3. $T(\tfrac16) = \tfrac16 + \tfrac12 T(\tfrac13) = \tfrac16 + \tfrac13 = \tfrac12$. $T(\tfrac38) = \tfrac38 + \tfrac12 T(\tfrac34) = \tfrac38 + \tfrac14 = \tfrac58$. $T(\tfrac23) = T(\tfrac13) = \tfrac23$ by part 1.
:::

::: solution exr:fs-one-sided-chords
1. $\left| \dfrac{f(h) - f(0)}{h} \right| = |h \sin(1/h)| \le |h| \to 0$, so $f'(0) = 0$.
2. $\sin(1/u_n) = \sin(2\pi n + \pi/2) = 1$ and $\sin(1/v_n) = \sin(2\pi n - \pi/2) = -1$.
3. Put $a = 2\pi n$. Then $v_n - u_n = \dfrac{\pi}{a^2 - \pi^2/4}$ and $u_n^2 + v_n^2 = \dfrac{(a - \pi/2)^2 + (a + \pi/2)^2}{(a^2 - \pi^2/4)^2} = \dfrac{2a^2 + \pi^2/2}{(a^2 - \pi^2/4)^2}$. So
$$ \frac{f(v_n) - f(u_n)}{v_n - u_n} = -\frac{u_n^2 + v_n^2}{v_n - u_n} = -\frac{2a^2 + \pi^2/2}{\pi(a^2 - \pi^2/4)} \to -\frac{2}{\pi} . $$
There is no contradiction: $0 < u_n < v_n$, so the chords do not straddle 0, and @lem:fs-straddle does not apply.
:::

::: solution exr:fs-bernstein-errors
1. On a grid of 1001 points the largest errors are at $x = \tfrac12$:

| $n$ | error | $1/\sqrt{2\pi n}$ |
|---:|---:|---:|
| 10 | 0.1230469 | 0.1261566 |
| 40 | 0.0626853 | 0.0630783 |
| 160 | 0.0314899 | 0.0315392 |
| 640 | 0.0157634 | 0.0157696 |

The ratios of consecutive errors are 1.963, 1.991 and 1.998, so four times the degree halves the error.

2. The errors are $x(1 - x)/n$, with the largest value $1/(4n)$ at $x = \tfrac12$: $0.025$, $0.00625$, $0.0015625$ and $0.000390625$. Here four times the degree divides the error by 4.
3. With $\delta = 0.005$ we have $|f(x) - f(y)| \le |x - y| < 0.005 = \varepsilon/2$ whenever $|x - y| < \delta$. The bound asks for $n > M/(\varepsilon\delta^2) = 0.5/(0.01 \cdot 0.000025) = 2\,000\,000$. The computation shows that $n \ge 1592$ is enough: the error at $\tfrac12$ is $0.0100033$ for $n = 1590$ and $0.0099970$ for $n = 1592$. The bound is valid for all continuous $f$, so it is far from sharp for this one.
:::

::: hint exr:fs-integrable-limit
Let $\varepsilon > 0$, and choose $n$ with $\lVert f_n - f \rVert < \varepsilon/(3(b - a))$. On each piece of a partition $P$ the supremum and infimum of $f$ differ from those of $f_n$ by at most $\varepsilon/(3(b - a))$, so $U(f, P) - L(f, P) \le U(f_n, P) - L(f_n, P) + \tfrac23 \varepsilon$. Choose $P$ for $f_n$. The limit of the integrals then follows as in the proof of @thm:uniform-limit-integral.
:::

::: hint exr:fs-derivative-mvt
@thm:mean-value gives $|(f_n - f_m)(x) - (f_n - f_m)(y)| \le |x - y|\,\lVert f_n' - f_m' \rVert$. With $y = c$ this shows that $(f_n)$ is uniformly Cauchy, so @prop:uniform-cauchy applies. For part 2, the same inequality shows that the difference quotients are uniformly Cauchy in $y$. Then split $\left|\frac{f(y) - f(x)}{y - x} - g(x)\right|$ into three terms, as in the proof of @thm:uniform-limit-continuous.
:::

::: hint exr:fs-takagi-modulus
Split @eq:fs-takagi at $k = m$. Each term with $k < m$ changes by at most $|x - y|$, since $|s(2^k x) - s(2^k y)| \le 2^k|x - y|$. Each term with $k \ge m$ lies in $[0, 2^{-k-1}]$, so it changes by at most $2^{-k-1}$, and these add up to $2^{-m}$. For the last part use $T(2^{-n}) = n\,2^{-n}$, the computation of $D_n$ at $x = 0$.
:::

::: hint exr:fs-bernstein-lipschitz
As in the proof of @thm:weierstrass-approximation, $|f(x) - B_n f(x)| \le K \sum_k |x - k/n|\, b_{n,k}(x)$. For each $h > 0$, $|t| \le \frac12(t^2/h + h)$, since $(|t| - h)^2 \ge 0$. Use the third sum of @eq:fs-moments, $x(1 - x) \le \tfrac14$, and choose $h = 1/(2\sqrt n)$. For $|x - \tfrac12|$ the bound is $0.5/\sqrt n$, and the computed errors are close to $0.4/\sqrt n$.
:::

::: hint exr:fs-polynomials-on-r
By @prop:uniform-cauchy there is an $N$ with $\lVert p_n - p_N \rVert_{\mathbb{R}} \le 1$ for $n \ge N$. A polynomial that is bounded on $\mathbb{R}$ is constant, since its leading term dominates for large $|x|$. So $p_n = p_N + c_n$ with constants $c_n = p_n(0) - p_N(0)$, which converge. For $|x|$: a polynomial equal to $x$ for all $x > 0$ is the polynomial $x$.
:::

::: hint exr:fs-weierstrass-nowhere
Continuity follows from the M-test with $M_k = a^k$. For the derivative at $x$, fix $m$, let $\alpha_m$ be the integer with $b^m x - \alpha_m \in [-\tfrac12, \tfrac12)$, and compare $W$ at $x$ with $W$ at $y_m = (\alpha_m \pm 1)/b^m$. Split the sum at $k = m$. The terms with $k < m$ change by at most $\pi a^m b^m/(ab - 1)$ times $|y_m - x|$, by @thm:mean-value. For $k \ge m$, $b$ odd gives $\cos(b^k \pi y_m) = -(-1)^{\alpha_m}$, so all these terms have the same sign, and the first of them gives by itself at least $\tfrac23 a^m b^m$ times $|y_m - x|$. The condition $ab > 1 + \tfrac{3\pi}{2}$ makes the second part win, and the slopes on the two sides have opposite signs and grow without bound [@duboisreymond1875].
:::
