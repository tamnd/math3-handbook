---
title: Solutions
---

## Check yourself

::: answer chk:finv-one-to-one
1. $5 - 3x$ is one-to-one: $5 - 3x_1 = 5 - 3x_2$ gives $x_1 = x_2$. $x^2 - 2x$ is not: 0 and 2 both give 0. $\frac{2}{x + 4}$ is one-to-one: equal fractions with the same numerator 2 have equal denominators, so $x_1 + 4 = x_2 + 4$. $|x - 1|$ is not: 0 and 2 both give 1.
2. Write the parabola in vertex form $y = a(x - p)^2 + q$. The inputs $p - 1$ and $p + 1$ both give $a + q$. So the horizontal line $y = a + q$ meets the graph twice.
3. Let $2 \le x_1 < x_2$. Then $0 \le x_1 - 2 < x_2 - 2$. By @prop:finv-square-increasing, $(x_1 - 2)^2 < (x_2 - 2)^2$.
:::

::: answer chk:finv-inverse
1. Solve $y = \frac{x - 4}{3}$: $x = 3y + 4$. So $f^{-1}(x) = 3x + 4$. Check: $f^{-1}(f(x)) = 3 \cdot \frac{x - 4}{3} + 4 = x$ and $f(f^{-1}(x)) = \frac{3x + 4 - 4}{3} = x$.
2. From $y(x + 2) = 3x$ we get $x(3 - y) = 2y$. For $y = 3$ this says $0 = 6$, so 3 is not an output. For $y \ne 3$, $x = \frac{2y}{3 - y}$. The range of $f$ is all $y \ne 3$, and $f^{-1}(x) = \frac{2x}{3 - x}$ for $x \ne 3$.
3. $f^{-1}(7) = 2$, $f^{-1}(-1) = 5$ and $f\big(f^{-1}(7)\big) = f(2) = 7$.
:::

::: answer chk:finv-mirror
1. $(2, 0)$, $(3, 1)$ and $(11, 3)$.
2. $f(x) = 4x - 2$. The graph of $f^{-1}$ has the slope $\frac14$ and goes through $(-2, 0)$. Solve $y = 4x - 2$: $f^{-1}(x) = \frac{x + 2}{4}$.
3. $f$ is increasing, as in @ex:finv-sum-increasing. By @prop:finv-meet the graphs meet only where $f(a) = a$, that is, $a^3 - 8 = 0$. So $a = 2$, and the point is $(2, 2)$.
:::

::: answer chk:finv-restrict
1. Solve $y = (x + 1)^2$ with $x \ge -1$: $x + 1 = \sqrt y$. So $f^{-1}(x) = \sqrt x - 1$ for $x \ge 0$.
2. $f(x) = (x + 3)^2 - 4$. For $x \le -3$, $x + 3 = -\sqrt{y + 4}$. So $f^{-1}(x) = -3 - \sqrt{x + 4}$ for $x \ge -4$.
3. The interval $(-\infty, 0]$. There $|x| = -x$, the range is $[0, \infty)$, and $y = -x$ gives $x = -y$.
:::

::: answer chk:finv-rules
1. $f = s_7 \circ m_{1/4}$: divide by 4, then add 7. The reversed row is $m_4 \circ s_{-7}$: subtract 7, then multiply by 4. So $f^{-1}(x) = 4(x - 7) = 4x - 28$.
2. $(g \circ f)(x) = 2x^3 - 1$, and $(g \circ f)^{-1} = f^{-1} \circ g^{-1}$ gives $\sqrt[3]{\frac{x + 1}{2}}$. $(f \circ g)(x) = (2x - 1)^3$, and $(f \circ g)^{-1} = g^{-1} \circ f^{-1}$ gives $\frac{\sqrt[3]{x} + 1}{2}$.
3. $f(f(x)) = 6 - (6 - x) = x$. The graph meets $y = x$ where $6 - x = x$, at the point $(3, 3)$.
:::

## Exercises

::: solution exr:finv-test
(a) One-to-one: $4 - 7x_1 = 4 - 7x_2$ gives $x_1 = x_2$.

(b) Not one-to-one: $f(1) = f(-1) = 2$.

(c) Not one-to-one: $f(0) = f(1) = 0$.

(d) One-to-one: $\frac{1}{x_1 + 2} = \frac{1}{x_2 + 2}$ gives $x_1 + 2 = x_2 + 2$.

(e) Not one-to-one: $|1| = |-1|$.

(f) One-to-one: $\sqrt{x_1} = \sqrt{x_2}$ gives $x_1 = x_2$ when we square both sides.
:::

::: solution exr:finv-formula
(a) $y = 5x - 2$ gives $f^{-1}(x) = \frac{x + 2}{5}$ for all real $x$.

(b) $f^{-1}(x) = 3x - 4$ for all real $x$.

(c) $x^3 = y + 8$ gives $f^{-1}(x) = \sqrt[3]{x + 8}$ for all real $x$.

(d) $y - 2 = \frac1x$. Since $\frac1x \ne 0$, the output 2 does not occur. For $y \ne 2$, $x = \frac{1}{y - 2}$. So $f^{-1}(x) = \frac{1}{x - 2}$ for $x \ne 2$.
:::

::: solution exr:finv-table
(a) Read the table of $f$ from the bottom row to the top row.

| $x$ | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| $f^{-1}(x)$ | 3 | 5 | 4 | 1 | 2 |

So $f^{-1}\big(f^{-1}(1)\big) = f^{-1}(3) = 4$.

(b) $g(1) = g(3) = 2$, so $g$ is not one-to-one. The output 2 has two inputs, and $g^{-1}(2)$ cannot be defined. Also 4 is not an output of $g$.
:::

::: solution exr:finv-values
The function $f$ is increasing, since the cube is increasing. So each value has one input. $2x^3 + 1 = 17$ gives $x^3 = 8$, so $f^{-1}(17) = 2$. In the same way $f^{-1}(1) = 0$, $f^{-1}(-15) = -2$ and $f^{-1}(-53) = -3$.
:::

::: solution exr:finv-graph-points
(a) Swap the coordinates: $(-3, -2)$, $(1, 0)$, $(4, 1)$ and $(5, 3)$. Since $f(1) = 4$, $f^{-1}(4) = 1$.

(b) Each point of $f^{-1}$ is the mirror image of a point of $f$ in the line $y = x$, by @thm:finv-mirror.
:::

::: solution exr:finv-kelvin
(a) $C = K - 273.15$. The inverse function is $K \mapsto K - 273.15$.

(b) $100 + 273.15 = 373.15$ kelvin. And 0 kelvin is $0 - 273.15 = -273.15$ degrees Celsius.
:::

::: solution exr:finv-fraction
From $y(x + 3) = 2x - 1$ we get $x(y - 2) = -1 - 3y$. For $y = 2$ this says $0 = -7$, so 2 is not an output. For $y \ne 2$,
$$ x = \frac{3y + 1}{2 - y}. $$
So $f^{-1}(x) = \frac{3x + 1}{2 - x}$ for $x \ne 2$. The range of $f$ is all $y \ne 2$. The range of $f^{-1}$ is the domain of $f$, all $x \ne -3$. Check: $f(0) = -\frac13$ and $f^{-1}\big(-\frac13\big) = \frac{-1 + 1}{2 + 1/3} = 0$.
:::

::: solution exr:finv-restrict
(a) $x^2 + 6x = (x + 3)^2 - 9$.

(b) The range of each restriction is $[-9, \infty)$. From $(x + 3)^2 = y + 9$: on $[-3, \infty)$, $x + 3 = \sqrt{y + 9}$, so $f^{-1}(x) = -3 + \sqrt{x + 9}$. On $(-\infty, -3]$, $x + 3 = -\sqrt{y + 9}$, so $f^{-1}(x) = -3 - \sqrt{x + 9}$. Both inverses have the domain $[-9, \infty)$.

(c) $f^{-1}(16) = -3 + \sqrt{25} = 2$. Check: $f(2) = 4 + 12 = 16$, and $2 \ge -3$.
:::

::: solution exr:finv-increasing
(a) The cube is increasing, as in @ex:finv-sum-increasing, and so is $3x$. Let $x_1 < x_2$. Then $x_1^3 < x_2^3$ and $3x_1 < 3x_2$. Add: $f(x_1) < f(x_2)$.

(b) $f(1) = 4$, $f(2) = 14$ and $f(-3) = -36$. So $f^{-1}(4) = 1$, $f^{-1}(14) = 2$ and $f^{-1}(-36) = -3$.

(c) By @prop:finv-meet the graphs meet only where $f(a) = a$: $a^3 + 2a = 0$, that is, $a(a^2 + 2) = 0$. Since $a^2 + 2 > 0$, $a = 0$. The only common point is $(0, 0)$.
:::

::: solution exr:finv-compose
(a) $(g \circ f)(x) = (2x + 1)^3$. Solve $y = (2x + 1)^3$: $2x + 1 = \sqrt[3]{y}$, so $(g \circ f)^{-1}(x) = \frac{\sqrt[3]{x} - 1}{2}$. With @thm:finv-composite: $f^{-1}(x) = \frac{x - 1}{2}$ and $g^{-1}(x) = \sqrt[3]{x}$, so $f^{-1}\big(g^{-1}(x)\big) = \frac{\sqrt[3]{x} - 1}{2}$. The two answers agree.

(b) $(f \circ g)(x) = 2x^3 + 1$, and $(f \circ g)^{-1}(x) = g^{-1}\big(f^{-1}(x)\big) = \sqrt[3]{\frac{x - 1}{2}}$.
:::

::: solution exr:finv-self
(a) For $x \ne 3$,
$$ 3f(x) + 4 = \frac{3(3x + 4) + 4(x - 3)}{x - 3} = \frac{13x}{x - 3}, \qquad f(x) - 3 = \frac{(3x + 4) - 3(x - 3)}{x - 3} = \frac{13}{x - 3}. $$
The second fraction is never 0, so $f(x) \ne 3$ and $f(f(x))$ is defined. Divide: $f(f(x)) = x$. By @prop:finv-self, $f^{-1} = f$.

(b) If $g$ is its own inverse, then $g(g(0)) = 0$. Here $g(0) = -\frac12$ and $g\big(-\frac12\big) = \frac{1 - k/2}{-5/2} = \frac{k - 2}{5}$. So $k = 2$. For $k = 2$ the computation of (a) gives $2g(x) + 1 = \frac{5x}{x - 2}$ and $g(x) - 2 = \frac{5}{x - 2}$, so $g(g(x)) = x$.
:::

::: solution exr:finv-meet
(a) The function $x^2$ is increasing on $[0, \infty)$, so @prop:finv-meet applies. $x^2 = x$ gives $x = 0$ or $x = 1$. The common points are $(0, 0)$ and $(1, 1)$.

(b) The function is increasing on $[0, \infty)$. The equation $x^2 + 1 = x$ has the discriminant $1 - 4 < 0$, so it has no solution. By @prop:finv-meet the two graphs do not meet. In the picture the graph of $f$ lies above the line $y = x$, and the graph of $f^{-1}$ lies below it.
:::

::: solution exr:finv-moved
(a) $y - 1 = (x - 2)^3$ gives $x = 2 + \sqrt[3]{y - 1}$. So $g^{-1}(x) = \sqrt[3]{x - 1} + 2$.

(b) Here $f(x) = x^3$, $h = 2$ and $k = 1$. @ex:finv-moved gives $g^{-1}(x) = f^{-1}(x - 1) + 2 = \sqrt[3]{x - 1} + 2$, the same answer.

(c) The graph of $y = \sqrt[3]{x}$ moved 1 to the right and 2 up.
:::

::: solution exr:finv-disc
(a) A radius is never negative. On $[0, \infty)$ the area is increasing, so $A$ is one-to-one there. From $A = \pi r^2$ with $r \ge 0$ we get $r = \sqrt{A / \pi}$ for $A \ge 0$.

(b) $r = \sqrt{50/\pi} \approx 3.99$ cm.
:::

::: solution exr:finv-mobius
Hint. (a) Solve $y(cx + d) = ax + b$ for $x$, and show that $y = \frac ac$ is not an output. (b) The equation $f^{-1} = f$ means $(dx - b)(cx + d) = (ax + b)(-cx + a)$ for all allowed $x$. Expand and compare the coefficients of $x^2$: $c(a + d) = 0$. (c) Here $\frac{2x + 4}{x + 2} = 2$ for every $x \ne -2$. The function is constant and has no inverse.
:::

::: solution exr:finv-root-sum
Hint. (a) Both $x$ and $\sqrt x$ are increasing. Every $y \ge 0$ is an output, by (c). (b) $f(4) = 6$ and $f(9) = 12$. (c) With $u = \sqrt x \ge 0$, solve $u^2 + u = y$. The root with $u \ge 0$ is $u = \frac{-1 + \sqrt{1 + 4y}}{2}$, so $f^{-1}(x) = \left(\frac{-1 + \sqrt{1 + 4x}}{2}\right)^2$.
:::

::: solution exr:finv-pieces
Hint. (a) Check three cases: both inputs at most 1, both above 1, and $x_1 \le 1 < x_2$. In the last case $f(x_1) \le 2 < f(x_2)$. (b) The first piece has the range $(-\infty, 2]$ and the second piece has the range $(2, \infty)$. So $f^{-1}(x) = \frac x2$ for $x \le 2$ and $f^{-1}(x) = x - 1$ for $x > 2$.
:::

::: solution exr:finv-one-sided
Hint. (a) $(\sqrt x)^2 = x$ for $x \ge 0$. (b) $f(g(-1)) = \sqrt{1} = 1$. (c) @prop:finv-check needs the domain of $g$ to be the range of $f$, which is $[0, \infty)$. The inverse is the restriction of $g$ to $[0, \infty)$. (d) Apply $g$ to $f(x_1) = f(x_2)$, as in the proof of @prop:finv-check.
:::

::: solution exr:finv-cubic
Hint. (a) $(x + 1)^3 = x^3 + 3x^2 + 3x + 1$, so $f(x) = (x + 1)^3 + 4$. (b) $f$ is the cube moved, and $f^{-1}(x) = \sqrt[3]{x - 4} - 1$. (c) $f^{-1}(12) = 1$ and $f^{-1}(4) = -1$.
:::

::: solution exr:finv-herschel
Hint. (a) Use induction on $n$. By @thm:finv-composite, $(f^{n + 1})^{-1} = (f \circ f^n)^{-1} = (f^n)^{-1} \circ f^{-1}$, and the associative law gives $(f^{-1})^n \circ f^{-1} = (f^{-1})^{n + 1}$. (b) Cancel one pair $f \circ f^{-1} = \mathrm{id}$ at a time. (c) Here $f^{-1}(x) = \frac{x - 1}{2}$, so $f(x) + 1 = 2(x + 1)$ and $f^{-1}(x) + 1 = \frac{x + 1}{2}$. Use induction in each direction, or apply @thm:fcomp-linear-iterate to $f$ and to $f^{-1}$, both with the fixed point $-1$. (d) $f(\frac{1}{f(2)}) = f(\frac14) = \frac12 \ne 2$. The rule $f \circ f^{-1} = f^0 = \mathrm{id}$ breaks.
:::
