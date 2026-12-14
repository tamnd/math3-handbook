---
title: Solutions
---

## Check yourself

::: answer chk:int-ivt
1. Let $f(x) = x^3 + 2x - 5$. Then $f(1) = -2 < 0 < 7 = f(2)$, and $f$ is continuous, so @thm:intermediate-value gives a root in $[1, 2]$. Next $f(1.5) = 1.375 > 0$ gives $[1, 1.5]$, and $f(1.25) = -0.546875 < 0$ gives $[1.25, 1.5]$.
2. We need $4/2^n \le 10^{-3}$, that is $2^n \ge 4000$. Since $2^{11} = 2048$ and $2^{12} = 4096$, the answer is $n = 12$.
3. No. The domain $[-1, 1] \setminus \{0\}$ is not an interval, and $1/x$ is not continuous on $[-1, 1]$; it is not even defined at 0.
:::

::: answer chk:int-roots-fixed-points
1. The coefficients other than the leading one are $0, 4, -2$, so $S = 6$ and $M = 12$. Then $p(12) = 1774 > 0$ and $p(-12) = -1778 < 0$.
2. The map sends $[0, 1]$ into $[0, 1]$ and is continuous, so @prop:fixed-point-interval applies. With $g(x) = 1 - x^3 - x$: $g(0.5) = 0.375 > 0$ and $g(0.75) = -0.171875 < 0$, so the fixed point lies in $[0.5, 0.75]$.
3. The map does not send $[0, 1]$ into $[0, 1]$: $f(1) = 2$. The proposition gives a sufficient condition; a map that fails it may still have a fixed point.
:::

::: answer chk:int-evt
1. The values $x^2$ for $x \in (-1, 2]$ lie in $[0, 4]$; the maximum 4 is at $x = 2$, and the minimum 0 at $x = 0$. Both exist, although the theorem does not apply, because the interval is not closed.
2. $f(x) = \min(1, |4x - 2|)$ has the minimum 0 at $\tfrac12$ and the maximum 1 at each $x \ge \tfrac34$. The function $f(x) = x$ has neither.
3. In the step $f(x_{n_k}) \to f(c)$, by @cor:cont-sequential. For the function of @fig:int-evt-failures (c) the points $x_n$ tend to $c = 1$, but $f(x_n) \to 1 \ne 0 = f(1)$.
:::

::: answer chk:int-uniform
1. For $x, y \in [-1, 1]$, $|x^3 - y^3| = |x - y|\,|x^2 + xy + y^2| \le 3|x - y|$. So $\delta = 0.03/3 = 0.01$ works.
2. Take $x_n = n + 1/n$ and $y_n = n$. Then $x_n - y_n \to 0$, and $x_n^3 - y_n^3 = 3n + 3/n + 1/n^3 \ge 3$.
3. Yes, by @thm:heine-cantor. Directly: $|1/x - 1/y| = |x - y|/(xy) \le 10^4 |x - y|$ for $x, y \in [0.01, 1]$, so $\delta = 10^{-4}$ works for $\varepsilon = 1$.
:::

::: answer chk:int-inverse
1. For $x < y$, $x^3 < y^3$ and $x < y$, so $f(x) < f(y)$. The image is an interval by @cor:int-image-interval. It is not bounded above, since $f(n) \ge n$, and not bounded below, since $f(-n) \le -n$, so it is $\mathbb{R}$. The inverse is continuous by @thm:continuous-inverse.
2. $f(1) = 2$ and $f(2) = 10$, so $f^{-1}(2) = 1$ and $f^{-1}(10) = 2$.
3. $f(x) = x$ for $x < \tfrac12$ and $f(x) = x + 1$ for $x \ge \tfrac12$. Its image $[0, \tfrac12) \cup [\tfrac32, 2]$ is not an interval.
:::

## Exercises

::: solution exr:int-roots-intervals
1. $f(x) = x^3 + x - 1$ has $f(0) = -1$ and $f(1) = 1$. Then $f(0.5) = -0.375$ and $f(0.75) = 0.171875$, so a root lies in $[0.5, 0.75]$.
2. $g(x) = x^4 - x - 1$ has $g(1) = -1$ and $g(2) = 13$.
3. $h(x) = x^2 - \sqrt{x + 1}$ is continuous on $[1, 2]$ by @thm:composition-continuous, with $h(1) = 1 - \sqrt2 < 0$ and $h(2) = 4 - \sqrt3 > 0$.

In each case @thm:intermediate-value gives the solution.
:::

::: solution exr:int-bisection-steps
1. We need $2^{-n} \le 10^{-6}$, that is $2^n \ge 10^6$. Since $2^{19} = 524288$ and $2^{20} = 1048576$, the answer is 20. For $10^{-12}$ the answer is 40, since $2^{39} \approx 5.5 \times 10^{11}$ and $2^{40} \approx 1.1 \times 10^{12}$.
2. $1.5^2 = 2.25 < 3$ gives $[1.5, 2]$; $1.75^2 = 3.0625 > 3$ gives $[1.5, 1.75]$; $1.625^2 = 2.640625 < 3$ gives $[1.625, 1.75]$; $1.6875^2 = 2.84765625 < 3$ gives $[1.6875, 1.75]$. The intervals approach $\sqrt3 = 1.7320\dots$.
:::

::: solution exr:int-fixed-check
1. For $0 \le x \le 1$ the values lie in $[\tfrac14, \tfrac34]$, so the proposition applies. The equation $x^2/2 - x + \tfrac14 = 0$ has the roots $1 \pm 1/\sqrt2$, and only $1 - 1/\sqrt2 \approx 0.293$ lies in $[0, 1]$.
2. It applies. The only fixed point is $\tfrac12$.
3. It does not apply, since $f(1) = \tfrac32$. There is no fixed point: $x^2 - x + \tfrac12 = (x - \tfrac12)^2 + \tfrac14 > 0$.
4. It applies. The fixed points are 0 and 1, the solutions of $\sqrt x = x$.
:::

::: solution exr:int-evt-which
1. The maximum 1 is at 0, and the minimum $-1$ is at $-2$. The theorem applies.
2. Since $1 + x^2 \ge 2x$, the values are at most $\tfrac12$, which is the value at 1: the maximum. The values are at least 0, which is the value at 0: the minimum. Both exist, although the interval is not bounded.
3. The minimum 0 is at 0, 1 and 2. The values approach 1 from below near 1 and near 2, and they never reach 1, so there is no maximum. The function is not continuous at 1 and at 2.
4. The maximum 1 is at 1. The values $1/x$ are positive and approach 0, so there is no minimum. The interval is not bounded.
:::

::: solution exr:int-odd-degree-bound
Divide by 2: $x^3 - 3.5x + 15$. Then $S = 0 + 3.5 + 15 = 18.5$ and $M = 37$. We get $p(37) = 101077 > 0$ and $p(-37) = -101017 < 0$. Since $p(-3) = -3$ and $p(-2) = 28$, a root lies in $(-3, -2)$. For $x^2 + 1$ the bound gives $x^2(1 + r(x)) > 0$ for $|x| \ge M$ on both sides, because $(-M)^2 > 0$. There is no change of sign.
:::

::: solution exr:int-onto-coincidence
Since $g$ is onto, there are $s, t \in [0, 1]$ with $g(s) = 0$ and $g(t) = 1$. Let $h = f - g$, which is continuous. Then $h(s) = f(s) \ge 0$ and $h(t) = f(t) - 1 \le 0$. @thm:intermediate-value on the interval between $s$ and $t$ gives a $c$ with $h(c) = 0$. Without onto it fails: $f(x) = 0$ and $g(x) = \tfrac12$ never agree.
:::

::: solution exr:int-sqrt-uniform
1. Let $x \ge y \ge 0$. Squaring shows that $\sqrt y + \sqrt{x - y} \ge \sqrt x$: the square of the left side is $y + 2\sqrt{y(x - y)} + x - y \ge x$. So $\sqrt x - \sqrt y \le \sqrt{x - y}$, and $\sqrt x - \sqrt y \ge 0$.
2. If $|x - y| < \varepsilon^2$, then $|\sqrt x - \sqrt y| \le \sqrt{|x - y|} < \varepsilon$.
3. Take $y = 0$ and $x = 1/n^2$. Then $|\sqrt x - \sqrt y| = 1/n$ and $K|x - y| = K/n^2$. The inequality $1/n \le K/n^2$ fails for $n > K$.
:::

::: solution exr:int-bisection-cubic
1. We need $2^{-n} \le 10^{-10}$. Since $2^{33} \approx 8.6 \times 10^9$ and $2^{34} \approx 1.7 \times 10^{10}$, the prediction is 34 steps, and `FindRoot` reports 34.
2. The final interval is $[1.324717957235\dots, 1.324717957293\dots]$, of length $2^{-34} \approx 5.8 \times 10^{-11}$. The midpoint $1.3247179572645$ is within $2^{-35} \approx 2.9 \times 10^{-11}$ of a root. The root is $1.3247179572447\dots$.
3. For $0 \le x < 1$, $x^3 \le x$, so $f(x) \le -1$. For $-1 \le x < 0$, $x^3 - x = |x|(1 - x^2) < 1$, since both factors are at most 1 and they are not both 1. For $x < -1$, $x^3 - x = x(x^2 - 1) < 0$. So $f(x) < 0$ for $x < 1$. For $1 \le y < x$, $f(x) - f(y) = (x - y)(x^2 + xy + y^2 - 1) > 0$, since $x^2 + xy + y^2 \ge 3$. So $f$ has at most one root in $[1, \infty)$ and none below 1.
4. The two ends must differ by at most $10^{-17}$, but two different `float64` numbers in $[1, 2]$ differ by at least $2^{-52}$. The program stops at two neighbouring numbers, with the second stopping rule.
:::

::: solution exr:int-uniform-sequences
1. Uniformly continuous: $|x^3 - y^3| = |x - y|\,|x^2 + xy + y^2| \le 12|x - y|$ on $[-2, 2]$, so $\delta = \varepsilon/12$.
2. Not uniformly continuous: $x_n = 1/n$ and $y_n = 1/(n + 1)$ give $|f(x_n) - f(y_n)| = 2n + 1 \ge 3$.
3. Uniformly continuous: $\left|\dfrac{x}{1 + x} - \dfrac{y}{1 + y}\right| = \dfrac{|x - y|}{(1 + x)(1 + y)} \le |x - y|$, so $\delta = \varepsilon$.
4. Uniformly continuous: the difference is $\dfrac{|x - y|\,|x + y|}{(1 + x^2)(1 + y^2)}$, and $|x| \le \tfrac12(1 + x^2)$ gives $|x + y| \le (1 + x^2)(1 + y^2)$. So $\delta = \varepsilon$ works.
:::

::: solution exr:int-images
1. $f(x) = \min(1, |4x - 1|)$ is continuous on $(0, 1)$, with $f(\tfrac14) = 0$ and $f(x) = 1$ for $x \ge \tfrac12$; its values lie in $[0, 1]$, so by @cor:int-image-interval the image is $[0, 1]$. The function $4x(1 - x)$ has values in $(0, 1]$, the value 1 at $\tfrac12$, and values near 0 for $x$ near 0; by @cor:int-image-interval the image is $(0, 1]$.
2. $f(x) = \dfrac{2x - 1}{x(1 - x)}$. It is continuous on $(0, 1)$. It tends to $-\infty$ as $x \to 0^+$ and to $\infty$ as $x \to 1^-$, so the image is an interval that is not bounded on either side, that is $\mathbb{R}$.
3. By @cor:int-image-closed the image of $[0, 1]$ is a closed bounded interval $[m, M]$. Neither $(0, 1)$ nor $\mathbb{R}$ is of this form.
:::

::: solution exr:int-uniform-pieces
1. Let $\varepsilon > 0$, and let $\delta_1$ and $\delta_2$ work for $\varepsilon/2$ on $[a, b]$ and on $[b, c]$. Put $\delta = \min(\delta_1, \delta_2)$, and let $|x - y| < \delta$ with $x < y$. If both points lie in one piece, the bound is clear. If $x \le b \le y$, then $|x - b| < \delta$ and $|b - y| < \delta$, so $|f(x) - f(y)| \le |f(x) - f(b)| + |f(b) - f(y)| < \varepsilon$.
2. By @thm:heine-cantor, $f$ is uniformly continuous on $[0, 1]$. The argument of part 1 works for $[0, 1]$ and $[1, \infty)$ in the same way.
3. $\sqrt x$ is continuous on $[0, \infty)$. On $[1, \infty)$, $|\sqrt x - \sqrt y| = |x - y|/(\sqrt x + \sqrt y) \le \tfrac12|x - y|$, so it is uniformly continuous there. Part 2 gives the result.
:::

::: hint exr:int-injective-path
For part 1, the two arguments of $f$ are points of $I$, as $I$ is an interval, and their difference is $(1 - t)(x' - x) + t(y' - y) > 0$. So they differ, and injectivity gives $g(t) \ne 0$. For part 2, if $g(0)$ and $g(1)$ had opposite signs, @thm:intermediate-value would give a zero of $g$. For part 3, fix one pair $x < x'$; then all pairs have the same sign of $f(y') - f(y)$.
:::

::: hint exr:int-exactly-twice
Suppose $f$ takes each value exactly twice. Take $a < b$ with $f(a) = f(b) = y$. Then $f(x) \ne y$ on $(a, b)$, so $f - y$ has one sign there; replacing $f$ by $-f$ keeps the assumption, so say $f > y$. By @thm:extreme-value $f$ has a maximum $M > y$ on $[a, b]$. If $M$ is taken twice in $(a, b)$, at $c_1 < c_2$, the values a little below $M$ are taken in $(a, c_1)$, $(c_1, c_2)$ and $(c_2, b)$. If $M$ is taken once in $[a, b]$, at $c$, it is taken once more at a point $d$ outside $[a, b]$, say $d > b$. Then the values a little below $M$ are taken in $(a, c)$, $(c, b)$ and $(b, d)$. Both cases give a value taken three times. For three times, a zigzag works: a continuous function that is linear on each $[k, k + 1]$, with suitable values at the integers.
:::

::: hint exr:int-periodic
Each value of $f$ is a value on $[0, 1]$, since $f(x) = f(x - \lfloor x \rfloor)$. Apply @thm:extreme-value on $[0, 1]$. For uniform continuity, use @thm:heine-cantor on $[0, 2]$ with a $\delta \le 1$. If $|x - y| < \delta$, shift both points by the same integer so that the smaller one lies in $[0, 1]$; then both lie in $[0, 2]$.
:::

::: hint exr:int-monotone-ivp
By @prop:cont-monotone-one-sided, $f$ has one-sided limits at each point $c$, with $f(c^-) \le f(c) \le f(c^+)$. If $f(c^-) < f(c^+)$, then no value of $f$ lies in the open intervals $(f(c^-), f(c))$ and $(f(c), f(c^+))$, but one of them is nonempty and lies between two values of $f$. At an end of $I$ use one side only. For the second part, $f^{-1}$ is increasing, and its image is the interval $I$.
:::

::: hint exr:int-uc-extension
For part 1, take the $\delta$ of $\varepsilon$; since $(x_n)$ is a Cauchy sequence, $|x_m - x_n| < \delta$ for large $m, n$. For part 2, merge two sequences into one by alternating their terms; the merged sequence tends to $a$, so its values converge, and the two limits agree. Then use @thm:sequential-criterion. For part 3, one direction is part 2 at both ends, and the other is @thm:heine-cantor on $[a, b]$. The function $1/x$ has no finite limit at $0^+$.
:::

::: hint exr:int-universal-chord
For part 1, let $g(x) = f(x + \tfrac1n) - f(x)$ on $[0, 1 - \tfrac1n]$. The sum $g(0) + g(\tfrac1n) + \dots + g(\tfrac{n-1}{n})$ telescopes to $f(1) - f(0) = 0$. So either one term is 0, or two terms have opposite signs, and @thm:intermediate-value applies between them. For part 2, $\sin^2$ has period $\pi$, so $\sin^2(\pi(x + h)/h) = \sin^2(\pi x/h)$, and $f(x + h) - f(x) = -h \sin^2(\pi/h)$. This is not 0, since $1/h$ is not an integer. The result is due to Paul Lévy [@levy1934]; see also [@boas1996].
:::
