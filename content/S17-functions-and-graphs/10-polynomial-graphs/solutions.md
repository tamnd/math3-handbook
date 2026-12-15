---
title: Solutions
---

## Check yourself

::: answer chk:pgr-ends
1. $x^4 - 3x + 5$: up at both ends. $7x - 2x^5$: the leading term is $-2x^5$, so up at the left and down at the right. $(2 - x)^3 (x + 1)$: the leading term is $(-x)^3 \cdot x = -x^4$, so down at both ends.
2. The ratios are $\left|\frac{-6}{2}\right| = 3$, $0$ and $\left|\frac42\right| = 2$, so $C = 3$ and $R = 2 \cdot 3 \cdot 3 = 18$. Since $|-7| < 18$, the lemma says nothing about $p(-7)$. A direct computation gives $p(-7) = -686 - 294 + 4 = -976 < 0$.
3. The degree cannot be 5: an odd degree sends the two ends opposite ways. It can have no real root: $x^2 + 1$ and $x^4 + 1$ go up at both ends and are always positive.
:::

::: answer chk:pgr-multiplicity
1. $x^3 (x - 2)^2$: 0 is a triple root and 2 a double root. $x^3 - 3x - 2 = (x - 2)(x + 1)^2$: 2 is simple and $-1$ is double. $x^4 - 8x^2 + 16 = (x^2 - 4)^2 = (x - 2)^2 (x + 2)^2$: $\pm 2$ are double roots.
2. At $-2$ (multiplicity 5) and at 3 (multiplicity 1). At 1 the multiplicity is 4, and the graph touches the axis.
3. $-2x^2 (x - 1)^3$.
:::

::: answer chk:pgr-signs
1. $x(x + 1)^2 (2 - x) = -x(x + 1)^2 (x - 2)$ with the leading term $-x^4$. The signs: $-$ on $(2, \infty)$, $+$ on $(0, 2)$, $-$ on $(-1, 0)$, and $-$ on $(-\infty, -1)$, since $-1$ is a double root.
2. The factor $x^2 + 4$ is always positive. So the product is negative exactly when $(x - 1)(x + 5) < 0$, that is, for $-5 < x < 1$.
3. $p(0) = -1 < 0$ and $p(1) = 1 > 0$, so by @thm:pgr-ivt there is a root between 0 and 1. The fifth power is increasing, as the cube is, and so is $x$. So $p$ is increasing, hence one-to-one (@prop:finv-monotone), and it takes the value 0 only once.
:::

::: answer chk:pgr-sketch
1. $x^3 - x^2 - 4x + 4 = x^2 (x - 1) - 4(x - 1) = (x - 1)(x - 2)(x + 2)$. Simple roots $-2$, 1 and 2; $p(0) = 4$; down at the left, up at the right. Signs: $-$ on $(-\infty, -2)$, $+$ on $(-2, 1)$, $-$ on $(1, 2)$, $+$ on $(2, \infty)$.
2. The root 0 is double (touch) and 3 is simple (cross); $p(0) = 0$; down at the left, up at the right. $x^2 (x - 3) + 4 = x^3 - 3x^2 + 4 = (x - 2)^2 (x + 1)$. For $x > -1$ this is at least 0, so $x^2 (x - 3) \ge -4$, with equality only at $x = 2$. So $(2, -4)$ is the lowest point for $x > 0$.
3. Each crossing needs an odd multiplicity, at least 1, and a touch needs an even multiplicity, at least 2. The sum would be at least $1 + 1 + 1 + 2 = 5 > 4$, against @thm:pgr-count.
:::

::: answer chk:pgr-from-graph
1. $p(x) = c(x - 3)^2 (x + 1)$ and $p(0) = 9c = -9$, so $p(x) = -(x - 3)^2 (x + 1)$.
2. By the symmetry the graph also touches at $-2$. The multiplicities $2 + 2$ use up the degree, so $p(x) = c(x - 2)^2 (x + 2)^2 = c(x^2 - 4)^2$. From $p(0) = 16c = 8$ we get $p(x) = \frac12 (x^2 - 4)^2$.
3. $x(16 - 2x)(10 - 2x) = 144$ with $0 < x < 5$ gives $x^3 - 13x^2 + 40x - 36 = 0$, that is, $(x - 2)^2 (x - 9) = 0$. So $x = 2$ cm. Since 2 is a double root, the line $V = 144$ touches the graph at $x = 2$: for $0 < x < 5$ we have $V(x) - 144 = 4(x - 2)^2 (x - 9) \le 0$. So 144 cm³ is the largest volume.
:::

## Exercises

::: solution exr:pgr-ends
(a) Up at both ends. (b) The leading term is $-x^3$: up at the left, down at the right. (c) The leading term is $-x^6$: down at both ends. (d) The leading term is $x \cdot (-x) \cdot x = -x^3$: up at the left, down at the right. (e) The leading term is $(-2x)^3 x^2 = -8x^5$: up at the left, down at the right.
:::

::: solution exr:pgr-leading
(a) Degree 4, leading term $x^4$. (b) $x \cdot x^2 \cdot 2x = 2x^4$, degree 4. (c) $x^2 \cdot (-x^2) \cdot x = -x^5$, degree 5.
:::

::: solution exr:pgr-mult
(a) 2 is double (touch), $-1$ is simple (cross). (b) 0 is triple (cross, flat), 4 is simple (cross). (c) $-3$ has multiplicity 4 (touch), 1 is triple (cross, flat). (d) $(x^2 - 9)^2 = (x - 3)^2 (x + 3)^2$: both 3 and $-3$ are double roots, and the graph touches the axis at both.
:::

::: solution exr:pgr-chart
(a) Simple roots $-3$, 1 and 4, leading coefficient 1. Signs: $-$ on $(-\infty, -3)$, $+$ on $(-3, 1)$, $-$ on $(1, 4)$, $+$ on $(4, \infty)$.

(b) 0 is double and 2 is simple. Signs: $-$ on $(-\infty, 0)$, $-$ on $(0, 2)$, $+$ on $(2, \infty)$.

(c) The leading term is $-x^5$. $-1$ is triple and 2 is double. Signs: $-$ on $(2, \infty)$, $-$ on $(-1, 2)$, $+$ on $(-\infty, -1)$.
:::

::: solution exr:pgr-intercepts
$p(0) = (-2) \cdot 1 \cdot (-5) = 10$. The $x$-intercepts are $-1$, 2 and 5. The leading term $x^3$ gives: down at the left, up at the right. Signs: $-$ on $(-\infty, -1)$, $+$ on $(-1, 2)$, $-$ on $(2, 5)$, $+$ on $(5, \infty)$. The graph rises from the bottom left, crosses at $-1$, passes through $(0, 10)$, comes down across the axis at 2, turns below the axis, and crosses again at 5.
:::

::: solution exr:pgr-ivt-basic
$p(1) = -1 < 0$ and $p(2) = 7 > 0$, so there is a root between 1 and 2 (@thm:pgr-ivt). Next, $p(1.2) = -0.072 < 0$ and $p(1.25) \approx 0.203 > 0$, so the root lies between 1.2 and 1.25. To one decimal place it is 1.2. It is the only root, since $x^3 + x$ is increasing (@ex:finv-sum-increasing).
:::

::: solution exr:pgr-sketch-cubic
$p(x) = x^2 (x + 2) - (x + 2) = (x + 2)(x - 1)(x + 1)$. The simple roots are $-2$, $-1$ and 1, and $p(0) = -2$. Signs: $-$ on $(-\infty, -2)$, $+$ on $(-2, -1)$, $-$ on $(-1, 1)$, $+$ on $(1, \infty)$. So $p(x) \le 0$ exactly for $x \le -2$ and for $-1 \le x \le 1$.
:::

::: solution exr:pgr-sketch-quartic
(a) $p(x) = x^2 (x^2 - 4x + 4) = x^2 (x - 2)^2 = \big(x(x - 2)\big)^2 \ge 0$. The roots 0 and 2 are double roots, and the graph touches the axis at both.

(b) $(x - 1)^2 (x^2 - 2x - 1) = \big((x^2 - 2x) + 1\big)\big((x^2 - 2x) - 1\big) = (x^2 - 2x)^2 - 1 = p(x) - 1$. So 1 is a double root of $p(x) - 1$. Near $x = 1$ the factor $x^2 - 2x - 1$ is close to $-2$, so it is negative, and $p(x) - 1 \le 0$. By @prop:pgr-level-touch the line $y = 1$ touches the graph at $(1, 1)$ from above: this point is a top between the two bottoms.

(c) The graph is a W, symmetric about the line $x = 1$. It touches the axis at $(0, 0)$ and $(2, 0)$, has the top $(1, 1)$, and goes up at both ends.
:::

::: solution exr:pgr-division
$p(x) = x^2 (x^3 - 3x^2 + 3x - 1)$, and the second factor is $-1$ at 0. So 0 has multiplicity 2. Divide $x^3 - 3x^2 + 3x - 1$ by $x - 1$: the coefficients $1, -3, 3, -1$ give $1, -2, 1$ with the remainder 0. Divide $x^2 - 2x + 1$ by $x - 1$: $1, -1$ with the remainder 0. Divide $x - 1$ by $x - 1$: the quotient 1, remainder 0. The quotient 1 is not 0 at 1, so 1 has multiplicity 3, and $p(x) = x^2 (x - 1)^3$.
:::

::: solution exr:pgr-find
(a) $p(x) = c(x + 3) x (x - 2)$ and $p(1) = c \cdot 4 \cdot 1 \cdot (-1) = -4c = -8$. So $c = 2$ and $p(x) = 2x(x + 3)(x - 2)$.

(b) Two touches use up the degree 4: $p(x) = c(x - 1)^2 (x + 2)^2$, and $p(0) = 4c = 12$. So $p(x) = 3(x - 1)^2 (x + 2)^2$.

(c) $p(x) = c x^3 (x - 1)(x + 1)$, and $p(2) = c \cdot 8 \cdot 1 \cdot 3 = 24c = 6$. So $p(x) = \frac14 x^3 (x^2 - 1)$.
:::

::: solution exr:pgr-inequality
(a) The signs are $-$, $+$, $-$, $+$ on $(-\infty, 1)$, $(1, 2)$, $(2, 3)$, $(3, \infty)$. With the roots included: $1 \le x \le 2$ or $x \ge 3$.

(b) $x^3 - 4x = x(x - 2)(x + 2) < 0$. The signs are $-$, $+$, $-$, $+$ on $(-\infty, -2)$, $(-2, 0)$, $(0, 2)$, $(2, \infty)$. So $x < -2$ or $0 < x < 2$.

(c) $(x - 3)^2 > 0$ for $x \ne 3$, so the product is positive exactly when $x > -1$ and $x \ne 3$.
:::

::: solution exr:pgr-three-roots
(a) The values are $-1$, 3, 1, $-1$ and 3. The sign changes between $-2$ and $-1$, between 0 and 1, and between 1 and 2. By @thm:pgr-ivt there is a root in each of these three intervals.

(b) A cubic has at most 3 roots (@thm:rft-at-most-n). By @thm:rrt-rational-root the only rational candidates are $\pm 1$, and $p(1) = -1$ and $p(-1) = 3$. So no root is rational.
:::

::: solution exr:pgr-level
(a) $p(x) - 2 = x^3 - 3x - 2 = (x + 1)^2 (x - 2)$ and $p(x) + 2 = x^3 - 3x + 2 = (x - 1)^2 (x + 2)$.

(b) For $x \le 2$, $(x + 1)^2 \ge 0$ and $x - 2 \le 0$, so $p(x) - 2 \le 0$. For $x \ge -2$, $(x - 1)^2 \ge 0$ and $x + 2 \ge 0$, so $p(x) + 2 \ge 0$. The top is $(-1, 2)$ and the bottom is $(1, -2)$. They are not the highest and the lowest points of the whole graph, since $p(x) \to \pm\infty$ at the ends.

(c) The graph is odd. It crosses the axis at 0 and $\pm\sqrt3$, touches $y = 2$ at $(-1, 2)$ and meets it again at $(2, 2)$, and touches $y = -2$ at $(1, -2)$ and meets it again at $(-2, -2)$.
:::

::: solution exr:pgr-square-box
(a) The base is a square of side $12 - 2x$ and the height is $x$, so $V(x) = x(12 - 2x)^2$ with $0 < x < 6$.

(b) $V(x) = 4x(x - 6)^2$. The root 0 is simple (cross) and 6 is double (touch). The leading term $4x^3$ gives: down at the left, up at the right. Signs: $-$ on $(-\infty, 0)$, $+$ on $(0, 6)$ and on $(6, \infty)$.

(c) $4(x - 2)^2 (x - 8) = 4(x^3 - 12x^2 + 36x - 32) = 4x^3 - 48x^2 + 144x - 128 = V(x) - 128$. For $0 < x < 6$, $(x - 2)^2 \ge 0$ and $x - 8 < 0$, so $V(x) \le 128$, with equality only at $x = 2$. The largest volume is 128 cm³, for the cut $x = 2$ cm.
:::

::: solution exr:pgr-bound
Hint. If $C = 0$, then $p = a_n x^n$ and the only root is 0. Otherwise let $|x| \ge 1 + C$. Then $|a_{n - 1} x^{n - 1} + \dots + a_0| \le |a_n| C (|x|^{n - 1} + \dots + 1) = |a_n| C \frac{|x|^n - 1}{|x| - 1} < |a_n| \, |x|^n$, since $|x| - 1 \ge C$. So $p(x) \ne 0$. For $x^5 - 10x + 3$, $C = 10$, and every real root lies in $(-11, 11)$.
:::

::: solution exr:pgr-even-two
Hint. By @thm:pgr-ends, $p(x) \to \infty$ at both ends. Choose $b > 0$ with $p(b) > 0$ and $a < 0$ with $p(a) > 0$, and use @thm:pgr-ivt on $[0, b]$ and on $[a, 0]$. Example: $x^4 - 1 = (x - 1)(x + 1)(x^2 + 1)$.
:::

::: solution exr:pgr-shift
Hint. (a) $p(x) = (x - a)^k q(x)$ with $q(a) \ne 0$ is the same as $p(a + t) = t^k q(a + t)$, and the constant term of $q(a + t)$ is $q(a) = c_k$. (b) $x^4 - 4x^3 + 6x^2 - 4x + 1 = (x - 1)^4$, so $p(1 + t) = t^4$: multiplicity 4. $x^3 + 3x^2 + 3x + 1 = (x + 1)^3$: multiplicity 3.
:::

::: solution exr:pgr-count-solutions
Hint. (a) $p(x) + 1 = (x^2 - 1)^2$, so the lowest value is $-1$, at $x = \pm 1$. (b) Put $u = x^2 \ge 0$ and solve $u^2 - 2u = k$: $u = 1 \pm \sqrt{1 + k}$. Count the values $u \ge 0$ and their square roots. No solution for $k < -1$, two for $k = -1$, four for $-1 < k < 0$, three for $k = 0$, two for $k > 0$.
:::

::: solution exr:pgr-odd-cubic
Hint. (a) $p(-x) = -p(x)$. For $b < 0$ the roots are 0 and $\pm\sqrt{-b}$; for $b \ge 0$ only 0, since $x^2 + b > 0$ for $x \ne 0$. (b) Put $s = \sqrt{-b/3}$, so $b = -3s^2$. Then $p(x) - 2s^3 = (x + s)^2 (x - 2s)$, which is at most 0 for $x \le 2s$.
:::

::: solution exr:pgr-parity
Hint. (a) In the product, each quadratic factor has degree 2 and no real roots. So the degree $n$ equals the number of real roots counted with multiplicity plus an even number. (b) If $n$ is odd, the count of real roots is odd, so it is at least 1. (c) The multiplicities $k_1$ and $k_2$ have an odd sum at most 5, and the rest is one quadratic factor or none. Examples: $(x - 1)(x - 2)^2 (x^2 + 1)$ and $(x - 1)^2 (x - 2)^3$.
:::
