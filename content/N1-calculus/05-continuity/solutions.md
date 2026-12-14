---
title: Solutions
---

## Check yourself

::: answer chk:cont-function-limits
1. $|(5 - 3x) - (-7)| = 3|x - 4|$, so $\delta = \varepsilon/3$ works, and $\varepsilon = 0.03$ gives $\delta = 0.01$.
2. The limit from the left is $-1$, since $|x|/x = -1$ for $x < 0$. The limit from the right is $1$. They differ, so the limit does not exist (@prop:cont-two-sides).
3. $\left|\dfrac{x}{x + 3} - 1\right| = \dfrac{3}{x + 3}$ for $x > -3$. This is less than $0.01$ when $x + 3 > 300$, so $M = 297$ works.
:::

::: answer chk:cont-sequential
1. Along $x_n = 1/n$ the values are $1$, and along $y_n = -1/n$ they are $-1$. By @cor:cont-no-limit-test the limit does not exist.
2. The sequence $3 + (-1)^n/n$ tends to 3 and never equals 3, so $f(3 + (-1)^n/n) \to 9$.
3. The definition looks only at $x$ with $0 < |x - a|$, so the value $f(a)$ must not enter. Without $x_n \ne a$ the criterion would fail: for $f(x) = 0$ at $x \ne 0$ and $f(0) = 1$ the limit at 0 is 0, but the constant sequence $x_n = 0$ gives $f(x_n) = 1$. The proof uses $x_n \ne a$ to get $0 < |x_n - a|$.
:::

::: answer chk:cont-limit-algebra
1. For $x \ne -1$, $\dfrac{x^2 + 3x + 2}{x + 1} = x + 2$, so the limit is 1. The second has a bottom with the limit $2 \ne 0$, so the quotient rule gives $10/2 = 5$.
2. Divide by $x^3$: $\dfrac{2 - 1/x^2}{5 + 4/x} \to \dfrac25$. Divide by $x^2$: $\dfrac{1/x + 1/x^2}{1 + 1/x^2} \to 0$.
3. Let $f(x) = g(x) = 1$ for $x \ge 0$ and $-1$ for $x < 0$. Neither has a limit at 0, but $f(x) g(x) = 1$ for all $x$.
:::

::: answer chk:cont-continuity
1. $|x^2 - 9| = |x - 3|\,|x + 3|$, and $|x - 3| < 1$ gives $|x + 3| < 7$. So $\delta = \min(1, 0.1/7) = 1/70$ works.
2. At each $a$ with $a^2 \ne 4$, that is $a \ne \pm 2$, by @prop:polynomials-continuous, which uses the quotient part of @thm:continuity-algebra. At $\pm 2$ the function is not defined.
3. The sequence $x_n = -1/n$ tends to 0, and $H(x_n) = 0$ for all $n$, which does not tend to $H(0) = 1$.
:::

::: answer chk:cont-discontinuities
1. For $f$ the one-sided limits are $-1$ and $1$: a jump of 2. For $x \ne 0$, $g(x) = |x|$, so the limit at 0 is 0, but $g(0) = 1$: a removable discontinuity.
2. On $[0, 2]$ the function is discontinuous at $\tfrac12$, $1$ and $\tfrac32$, each with a jump of 1. At the end point 2 the limit from the left is 3 and the value is 4, so it is also discontinuous there.
3. No. If the limit at $a$ exists, then $f(a^-) = f(a^+)$, and $f(a)$ lies between them, so it equals the limit and $f$ is continuous at $a$.
:::

::: answer chk:cont-gallery
1. $T(0.75) = T(\tfrac34) = \tfrac14$. In lowest terms $\tfrac69 = \tfrac23$, so $T(\tfrac69) = \tfrac13$. $\sqrt2 - 1$ is irrational, so $T(\sqrt2 - 1) = 0$.
2. The values at least $\tfrac14$ occur at the fractions with $q \le 4$. Near $0.7071$ the closest of them are $\tfrac23 \approx 0.6667$ and $\tfrac34 = 0.75$, at the distances $0.0404$ and $0.0429$. So $\delta = 0.04$ works.
3. At 0, yes: $0 \le x^2 D(x) \le x^2$, and @prop:cont-squeeze gives the limit $0 = 0^2 D(0)$. At 1, no: rationals $x_n \to 1$ give the values $x_n^2 \to 1$, and irrationals give 0.
:::

## Exercises

::: solution exr:cont-linear-limits
$|(3x - 1) - 5| = 3|x - 2|$, so for $0 < |x - 2| < \delta = \varepsilon/3$ the distance is less than $\varepsilon$. For $\varepsilon = 0.01$, $\delta = 0.0033$ works. In the same way $|(4 - 2x) - 6| = 2|x + 1|$, and $\delta = \varepsilon/2$ works, which is $0.005$ for $\varepsilon = 0.01$.
:::

::: solution exr:cont-quadratic-limit
$|x^2 - 9| = |x - 3|\,|x + 3|$. If $|x - 3| < 1$, then $2 < x < 4$ and $|x + 3| < 7$. Given $\varepsilon > 0$, let $\delta = \min(1, \varepsilon/7)$. For $0 < |x - 3| < \delta$ we get $|x^2 - 9| < 7\delta \le \varepsilon$. For $\varepsilon = 0.1$, $\delta = 1/70 \approx 0.0143$. At $x = 3 + 1/70$, $x^2 - 9 = 6/70 + 1/4900 \approx 0.0859$, and at $x = 3 - 1/70$, $9 - x^2 = 6/70 - 1/4900 \approx 0.0855$. Both are less than $0.1$.
:::

::: solution exr:cont-rational-limit
$\left|\dfrac{1}{x + 1} - \dfrac12\right| = \dfrac{|x - 1|}{2|x + 1|}$. If $|x - 1| < 1$, then $x + 1 > 1$, and the expression is less than $|x - 1|/2$. So $\delta = \min(1, 2\varepsilon)$ works. For the second limit, $\dfrac{x^2 - 4}{x - 2} = x + 2$ for $x \ne 2$, and $|(x + 2) - 4| = |x - 2|$, so $\delta = \varepsilon$ works.
:::

::: solution exr:cont-one-sided-compute
1. $-1$ from the left and $1$ from the right; no limit.
2. At 2: $1$ from the left and $2$ from the right; no limit. At $2.5$ the function is the constant 2 on $(2, 3)$, so both one-sided limits are 2 and the limit is 2.
3. For $x > 0$ the function is $x + 1$, and for $x < 0$ it is $-(x + 1)$. The one-sided limits are $1$ and $-1$; no limit.
4. Only the limit from the right makes sense, and it is 0, because $\sqrt{x - 1} < \varepsilon$ for $1 \le x < 1 + \varepsilon^2$. Since the domain has no points left of 1, @def:function-limit also gives $\lim_{x \to 1} \sqrt{x - 1} = 0$.
:::

::: solution exr:cont-infinity-compute
For $x > 1$, $\left|\dfrac{3x + 2}{x - 1} - 3\right| = \dfrac{5}{x - 1}$, which is less than $\varepsilon$ when $x > 1 + 5/\varepsilon$. So $M = 1 + 5/\varepsilon$ works, and $\varepsilon = 0.01$ gives $M = 501$. Next, $\dfrac{x^2}{x^2 + 1} = \dfrac{1}{1 + 1/x^2} \to 1$. Last, $\dfrac{x^3 + 1}{2x^3 - x} = \dfrac{1 + 1/x^3}{2 - 1/x^2} \to \dfrac12$ as $x \to -\infty$.
:::

::: solution exr:cont-classify-ex
1. At each integer $n$ the limit from the left is 1 and the limit from the right is $0 = f(n)$: a jump of $-1$. It is continuous elsewhere.
2. For $x \ne 3$ the function is $x + 3$, with the limit 6 at 3, but $f(3) = 0$: a removable discontinuity.
3. At 1 the function is not bounded on either side, so no one-sided limit exists: an essential discontinuity.
4. Both pieces are polynomials, and at 1 both one-sided limits are 1, equal to $f(1) = 1$. So $f$ is continuous everywhere, with no discontinuity.
:::

::: solution exr:cont-one-point
At 0, $|f(x) - f(0)| = |f(x)| \le |x|$, so $\delta = \varepsilon$ works. Let $a \ne 0$. By @thm:reals-rationals-dense and @ex:cont-sequential-no-limit there are rationals $x_n \to a$ and irrationals $y_n \to a$. Then $f(x_n) = x_n \to a$ and $f(y_n) = 0$. Since $a \ne 0$, at most one of these limits equals $f(a)$, and @cor:cont-sequential shows that $f$ is not continuous at $a$. The function $(x - 1)(x - 2) D(x)$, with $D$ the Dirichlet function, is continuous exactly at 1 and 2, by the same argument.
:::

::: solution exr:cont-sequential-infinity
Suppose $\lim_{x \to \infty} f(x) = L$, and let $x_n \to \infty$. Given $\varepsilon$, take $M$ from the definition. Since $x_n \to \infty$ there is an $N$ with $x_n > M$ for $n \ge N$, and then $|f(x_n) - L| < \varepsilon$. Conversely, suppose that the limit is not $L$. Then for some $\varepsilon > 0$ no $M$ works, in particular not $M = n$. So for each $n$ there is a point $x_n > n$ in the domain with $|f(x_n) - L| \ge \varepsilon$. Then $x_n \to \infty$, but $f(x_n)$ does not tend to $L$. The points $x_n$ are chosen in this second direction, one for each $n$.
:::

::: solution exr:cont-max-min
For numbers $u$ and $v$, $\tfrac12(u + v + |u - v|)$ is the larger and $\tfrac12(u + v - |u - v|)$ the smaller. So $\max(f, g) = \tfrac12\big(f + g + |f - g|\big)$. The function $f - g$ is continuous at $a$ by @thm:continuity-algebra, $|f - g|$ by @thm:composition-continuous and @ex:cont-sqrt, and the sum by @thm:continuity-algebra again. The same works for $\min(f, g) = \tfrac12\big(f + g - |f - g|\big)$.
:::

::: solution exr:cont-cancellation
1. The first formula agrees with $\tfrac12$ to 6 digits for $k = 6$ to $11$; for smaller $k$ the exact value itself differs from $\tfrac12$ (it is $0.48809$ at $k = 1$). At $k = 12$ it gives $0.500044$, at $k = 15$ it gives $0.444$, and for $k \ge 16$ it gives 0.
2. The number $1 + 10^{-k}$ is rounded to the nearest `float64` number, with an error up to about $10^{-16}$. The difference $\sqrt{1 + x} - 1 \approx x/2$ is then known only to an absolute error of about $10^{-16}$, which is a relative error of about $10^{-16}/x$. For $x = 10^{-12}$ this is $10^{-4}$. For $x = 10^{-16}$ the sum $1 + x$ rounds to 1, and the difference is 0.
3. For $x \ne 0$ the two formulas are equal (@ex:cont-limit-algebra), and the second tends to $1/(1 + 1) = \tfrac12$, since $\sqrt{1 + x} \to 1$ by @ex:cont-sqrt and @thm:composition-continuous. The second formula adds two positive numbers and divides, so each step has a small relative error, and it gives $0.5$ to full precision for each $k$.
:::

::: solution exr:cont-lipschitz
Given $\varepsilon > 0$, let $\delta = \varepsilon/K$ (any $\delta$ if $K = 0$). For $|x - a| < \delta$, $|f(x) - f(a)| \le K|x - a| < \varepsilon$. The $\delta$ does not depend on $a$. For $|x|$, $K = 1$ by $\big||x| - |y|\big| \le |x - y|$. For $\sqrt{x^2 + 1}$,
$$ \left|\sqrt{x^2 + 1} - \sqrt{y^2 + 1}\right| = \frac{|x - y|\,|x + y|}{\sqrt{x^2 + 1} + \sqrt{y^2 + 1}} \le |x - y| , $$
because $|x + y| \le |x| + |y|$ is less than the bottom. So $K = 1$. For $1/x$ on $[1, \infty)$, $|1/x - 1/y| = |x - y|/(xy) \le |x - y|$, so $K = 1$.
:::

::: solution exr:cont-limit-composition
Let $\varepsilon > 0$. Continuity of $f$ at $b$ gives $\eta > 0$ with $|f(y) - f(b)| < \varepsilon$ for $|y - b| < \eta$. The limit of $g$ gives $\delta > 0$ with $|g(x) - b| < \eta$ for $0 < |x - a| < \delta$. For such $x$, $|f(g(x)) - f(b)| < \varepsilon$. This also covers the points with $g(x) = b$, because continuity at $b$ includes $y = b$. So $\lim_{x \to 0} \sqrt{4 + x^2} = \sqrt4 = 2$, and $\dfrac{9x + 1}{x + 2} \to 9$ gives the limit $\sqrt9 = 3$. In @pit:cont-limit-of-composition the outer function is not continuous at 0, so the result does not apply.
:::

::: hint exr:cont-monotone-jumps
For part 1, choose points $t_0 = a < c_1 < t_1 < c_2 < \dots < c_k < t_k = b$. By @prop:cont-monotone-one-sided, $j_i \le f(t_i) - f(t_{i-1})$, and the sum telescopes. For part 2, if more jumps were larger than $1/n$, part 1 would fail for them. For part 3, the discontinuities in $(a, b)$ are the union over $n$ of finite sets, so they can be listed. An open interval is a union of countably many closed intervals $[a_k, b_k]$.
:::

::: hint exr:cont-additive
For part 1, put $x = y = 0$, then $y = -x$, then use induction on $n$. For part 2, write $c = f(1) = f(q \cdot \tfrac1q) = q f(\tfrac1q)$. For part 3, take rationals $r_n \to x$. Then $f(r_n) = c r_n \to cx$, and by @cor:cont-sequential also $f(r_n) \to f(x)$.
:::

::: hint exr:cont-jumps-at-rationals
The partial sums of the series are at most $\sum 2^{-n} = 1$, so it converges by Chapter 4. For $x < y$, $f(y) - f(x)$ is the sum of $2^{-n}$ over the $n$ with $x \le r_n < y$. Fix $N$. Near a point $c$ there is an interval that contains none of $r_1, \dots, r_N$ except possibly $c$ itself. On it, the sum over the other $n$ is at most $\sum_{n > N} 2^{-n} = 2^{-N}$.
:::

::: hint exr:cont-doubling
Apply the equation $n$ times to get $f(x) = f(x/2^n)$, and let $n \to \infty$ with @cor:cont-sequential. Without continuity the result fails: let $f(x) = 1$ when $x = 2^k$ for an integer $k$, and $f(x) = 0$ otherwise.
:::

::: hint exr:cont-thomae-volterra
In part 3, each $G_n$ contains all rationals, and part 2 shows that it contains an open interval around each of them. Build $I_n$ inside $I_{n-1}$: the interior of $I_{n-1}$ contains a rational, so it contains an open interval inside $G_n$, and a closed interval inside that misses $r_n$. A point in all the $I_n$ is good for every $n$, so $f$ is continuous there, but it is none of the $r_n$, so it is irrational.
:::
