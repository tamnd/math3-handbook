---
title: Solutions
---

## Check yourself

::: answer chk:eo-even
1. $3x^2 - 5$ is even. $x^2 - x$ is not: $f(1) = 0$ and $f(-1) = 2$. $\frac{2}{x^4 + 1}$ is even. $\sqrt x$ is not, because its domain $[0, \infty)$ is not symmetric. $\sqrt{9 - x^2}$ has the symmetric domain $[-3, 3]$ and is even.
2. $f(-4) = f(4) = -7$ and $f(1) = f(-1) = 2$.
3. $(-3, 5)$ and $(2, 0)$.
4. On $\mathbb{R}$, yes: $f(-x) = 6 = f(x)$. On $[0, 1]$, no: the domain is not symmetric.
:::

::: answer chk:eo-odd
1. $5x^3 - x$ is odd. $x^3 + x^2$ is neither: $f(1) = 2$ and $f(-1) = 0$. $\frac{x}{x^2 - 4}$ is odd on the symmetric domain $x \ne \pm2$. $x^3 - 2$ is not odd, because $f(0) = -2 \ne 0$. $\frac1x$ is odd.
2. $f(-3) = -4$. If 0 is in the domain, $f(0) = 0$ by @prop:eo-odd-zero.
3. $(2, -5)$.
4. $f(-x) = (-x)|-x| = -x|x| = -f(x)$, so $f$ is odd.
:::

::: answer chk:eo-algebra
1. $x^7 - 3x$ is odd and $x^4 + x^2 - 1$ is even (@prop:eo-polynomial). $x^5 + 1$ is neither: $f(0) = 1$, and $f(1) = 2 \ne f(-1) = 0$. $\frac{x^2}{x^4 + 1}$ is even divided by even, so even. $\frac{x^3}{x^2 - 1}$ is odd divided by even, so odd, on the domain $x \ne \pm1$.
2. $f^2$ is odd times odd, so even. $g^2$ is even, and $f g^2$ is odd times even, so odd.
3. All exponents are even, so the function is even by @prop:eo-polynomial, and its graph is symmetric in the $y$-axis by @thm:eo-even-graph.
4. $f(-x) = -x^3 + ax^2 - x$ and $-f(x) = -x^3 - ax^2 - x$. They are equal for every $x$ exactly when $2ax^2 = 0$ for every $x$. With $x = 1$ this gives $a = 0$, and $a = 0$ works. So $a = 0$.
:::

::: answer chk:eo-split
1. $E(x) = 2x^4 - 3$ and $O(x) = -x^3 + 5x$.
2. $(x - 2)^2 = x^2 - 4x + 4$, so $E(x) = x^2 + 4$ and $O(x) = -4x$.
3. $E(3) = \frac{10 + 4}{2} = 7$, $O(3) = \frac{10 - 4}{2} = 3$, $E(-3) = E(3) = 7$ and $O(-3) = -O(3) = -3$.
4. $O(x) = \frac12\left(\frac{1}{x + 2} - \frac{1}{2 - x}\right) = \frac12 \cdot \frac{(2 - x) - (x + 2)}{4 - x^2} = \frac{-x}{4 - x^2}$.
:::

::: answer chk:eo-centres
1. $f(t - 3) = (t - 3)^2 + 6(t - 3) + 2 = t^2 - 7$, which is even. By @thm:eo-line with $m = -3$, the graph is symmetric in $x = -3$.
2. Here $p = 3$, so $m = -1$ and $f(-1) = -1 + 3 = 2$. The centre is $(-1, 2)$.
3. With $m = 1$ and $t = 4$: $f(-3) = f(5) = 7$.
4. $f(1 - t) + f(1 + t) = 4$. With $t = 3$: $f(-2) + f(4) = 4$, so $f(-2) = 4$. With $t = 0$: $2f(1) = 4$, so $f(1) = 2$.
:::

## Exercises

::: solution exr:eo-classify
(a) Even: all exponents are even. (b) Odd: all exponents are odd. (c) Neither: $f(1) = 2$ and $f(-1) = 0$, so $f(-1) \ne f(1)$ and $f(-1) \ne -f(1)$. (d) Even. (e) Odd, on the domain $x \ne 0$. (f) Neither: $f(0) = 1 \ne 0$, so it is not odd, and $f(1) = 2 \ne f(-1) = 0$, so it is not even.
:::

::: solution exr:eo-values
$f(-2) = 5$, $f(3) = -1$, $g(-2) = -5$, $g(3) = 1$ and $g(0) = 0$.
:::

::: solution exr:eo-complete
Even: the corners for $x \le 0$ are $(0, 0)$, $(-1, 2)$ and $(-3, -1)$. Odd: they are $(0, 0)$, $(-1, -2)$ and $(-3, 1)$.
:::

::: solution exr:eo-sets
(a) Symmetric. (b) Not: it contains 2 but not $-2$. (c) Not: it contains $-1$ but not 1. (d) Symmetric. (e) Symmetric.
:::

::: solution exr:eo-points
(a) $(-1, 4)$, $(3, 2)$ and $(-5, -1)$. (b) $(-1, -4)$, $(3, -2)$ and $(-5, 1)$.
:::

::: solution exr:eo-pair
$f(1) = 1 - 1 - 1 + 2 = 1$ and $f(-1) = -1 - 1 + 1 + 2 = 1$. But $f(2) = 4$ and $f(-2) = -8 - 4 + 2 + 2 = -8$. So $f$ is not even.
:::

::: solution exr:eo-fractions
(a) The domain $x \ne \pm3$ is symmetric, and $\frac{-x}{(-x)^2 - 9} = -\frac{x}{x^2 - 9}$. Odd.

(b) The domain is $\mathbb{R}$, and only even powers appear. Even.

(c) The domain is all $x \ne -1$. It contains 1 but not $-1$, so it is not symmetric. Neither.

(d) The domain is $\mathbb{R}$. $\frac{-x^3 + x}{x^2 + 4} = -\frac{x^3 - x}{x^2 + 4}$. Odd.
:::

::: solution exr:eo-roots
(a) Both need $4 - x^2 \ge 0$, that is, $-2 \le x \le 2$. The domain $[-2, 2]$ is symmetric.

(b) $f(-x) = \sqrt{4 - (-x)^2} = \sqrt{4 - x^2} = f(x)$, and $g(-x) = -x\sqrt{4 - x^2} = -g(x)$.

(c) A point $(x, y)$ of the graph of $f$ has $y \ge 0$ and $y^2 = 4 - x^2$, so $x^2 + y^2 = 4$. Its distance from the origin is 2. The graph is the upper half of the circle with the centre $(0, 0)$ and the radius 2. It is symmetric in the $y$-axis, as @thm:eo-even-graph says.
:::

::: solution exr:eo-split-ex
(a) $E(x) = x^4 - 5$ and $O(x) = -3x^3 + 2x$.

(b) $(x + 3)^2 = x^2 + 6x + 9$, so $E(x) = x^2 + 9$ and $O(x) = 6x$.

(c) $E(x) = \frac12\left(\frac{1}{3 + x} + \frac{1}{3 - x}\right) = \frac{3}{9 - x^2}$ and $O(x) = \frac12\left(\frac{1}{3 + x} - \frac{1}{3 - x}\right) = \frac{-x}{9 - x^2}$.

(d) $f(-x) = \frac{-x}{-x - 1} = \frac{x}{x + 1}$. So $E(x) = \frac12 \cdot \frac{x(x + 1) + x(x - 1)}{x^2 - 1} = \frac{x^2}{x^2 - 1}$ and $O(x) = \frac12 \cdot \frac{x(x + 1) - x(x - 1)}{x^2 - 1} = \frac{x}{x^2 - 1}$. Check: $\frac{x^2 + x}{x^2 - 1} = \frac{x(x + 1)}{(x - 1)(x + 1)} = \frac{x}{x - 1}$.
:::

::: solution exr:eo-axis-find
(a) $f(t + 5) = t^2 - 22$ is even, so the line is $x = 5$.

(b) $f(t - 2) = 2(t - 2)^2 + 8(t - 2) - 1 = 2t^2 - 9$ is even, so the line is $x = -2$.

(c) The roots are 1 and 7, with the midpoint 4. $f(t + 4) = (t + 3)(t - 3) = t^2 - 9$ is even, so the line is $x = 4$.

(d) $x^4 - 8x^3 + 24x^2 - 32x + 20 = (x - 2)^4 + 4$. So $f(t + 2) = t^4 + 4$ is even, and the line is $x = 2$.
:::

::: solution exr:eo-centre-find
(a) $p = -3$, so $m = 1$ and $f(1) = 0$. The centre is $(1, 0)$.

(b) $p = 6$, so $m = -2$ and $f(-2) = -8 + 24 - 18 = -2$. The centre is $(-2, -2)$.

(c) With $m = -1$ and $c = 2$, the function $g(t) = \frac5t$ is odd. The centre is $(-1, 2)$.

(d) $2x - 1 = 2(x - 3) + 5$, so $y = 2 + \frac{5}{x - 3}$. The centre is $(3, 2)$.
:::

::: solution exr:eo-signs
(a) odd (b) odd (c) even (d) even (e) odd, because $f^3 = f^2 \cdot f$ is even times odd (f) even (g) odd
:::

::: solution exr:eo-extremes
(a) For $x$ in $[-5, 0]$, $f(x) = f(-x)$ with $-x$ in $[0, 5]$. So $f$ takes on $[-5, 5]$ the same values as on $[0, 5]$. The largest value is 8, at $x = 3$ and $x = -3$. The smallest value is 1, at $x = 0$ only.

(b) On $[0, 5]$ the values lie in $[-2, 6]$. For $x$ in $[-5, 0]$, $g(x) = -g(-x)$, so the values there lie in $[-6, 2]$. The largest value on $[-5, 5]$ is 6, at $x = 4$. The smallest value is $-6$, at $x = -4$.
:::

::: solution exr:eo-of-square
(a) The domain $\mathbb{R}$ is symmetric, and $f(-x) = h\big((-x)^2\big) = h(x^2) = f(x)$.

(b) Use $h(u) = \sqrt{u + 1}$ and $h(u) = (u - 3)^3$.

(c) Put $f(x) = x^2(x + 2)^2$. Then $f(t - 1) = (t - 1)^2(t + 1)^2 = (t^2 - 1)^2$, which is even. By @thm:eo-line with $m = -1$, the graph is symmetric in $x = -1$.
:::

::: hint exr:eo-compose
(a) $f\big(g(-x)\big) = f\big(g(x)\big)$. (b) $f\big(g(-x)\big) = f\big(-g(x)\big) = -f\big(g(x)\big)$. (c) Even: $f\big(g(-x)\big) = f\big(-g(x)\big) = f\big(g(x)\big)$.
:::

::: hint exr:eo-two-symmetries
(a) The symmetry in $x = 1$ gives $f(1 + s) = f(1 - s)$. So $f(x + 2) = f\big(1 + (x + 1)\big) = f\big(1 - (x + 1)\big) = f(-x) = f(x)$. (b) Now $f(1 + s) = -f(1 - s)$, and $f$ is odd. So $f(x + 2) = -f(-x) = f(x)$.
:::

::: hint exr:eo-general-cubic
Let $F(x) = x^3 + \frac ba x^2 + \frac ca x + \frac da$, so that the function is $aF$. By @prop:eo-cubic-centre, $F(m - t) + F(m + t) = 2F(m)$ with $m = -\frac{b}{3a}$. Multiply by $a$, and use @thm:eo-centre.
:::

::: hint exr:eo-parabola-no-centre
Suppose that $(m, k)$ is a centre. Then $g(t) = f(t + m) - k = at^2 + (2am + b)t + \big(f(m) - k\big)$ is odd, so $g(t) + g(-t) = 2at^2 + 2\big(f(m) - k\big) = 0$ for every $t$. The case $t = 0$ gives $f(m) = k$. Then $t = 1$ gives $2a = 0$, which is false.
:::

::: hint exr:eo-poly-converse
Let $p$ be even. Its odd part $\frac{p(x) - p(-x)}{2}$ is 0 at every $x$. Compute it: it is the polynomial made of the terms of $p$ with odd exponents. By the fact, all their coefficients are 0.
:::

::: hint exr:eo-euler
(a) $f(x) + 2f(-x) = (E + O) + 2(E - O) = 3E - O$. The even part of $x^2 + x$ is $x^2$ and the odd part is $x$. By the uniqueness in @thm:eo-split, $3E = x^2$ and $-O = x$. So $f(x) = \frac{x^2}{3} - x$. Check: $\frac{x^2}{3} - x + 2\left(\frac{x^2}{3} + x\right) = x^2 + x$. (b) The equation becomes $(1 + a)E + (1 - a)O = h_E + h_O$, where $h_E$ and $h_O$ are the parts of $h$. So $E = \frac{h_E}{1 + a}$ and $O = \frac{h_O}{1 - a}$, and this pair works. (c) The left side $2E$ is even. If $h$ is even, then $f = \frac h2 + O$ is a solution for every odd $O$, such as $x$, $x^3$ or $5x$.
:::
