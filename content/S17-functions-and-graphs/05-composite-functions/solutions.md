---
title: Solutions
---

## Check yourself

::: answer chk:fcomp-row
1. $f(3) = 1$, so $(g \circ f)(3) = g(1) = 2$. $g(3) = 12$, so $(f \circ g)(3) = f(12) = 19$. $(g \circ f)(x) = (2x - 5)^2 + (2x - 5) = 4x^2 - 18x + 20$.
2. $f \circ f$: $1 \mapsto 3$, $2 \mapsto 3$, $3 \mapsto 3$, $4 \mapsto 2$. $g \circ g$: $1 \mapsto 4$, $2 \mapsto 4$, $3 \mapsto 1$, $4 \mapsto 4$.
3. $(g \circ f)(2) = g(3) = 1$ and $(f \circ g)(4) = f(2) = 3$.
4. $f(3x) - 1 = \big(s_{-1} \circ (f \circ m_3)\big)(x)$.
:::

::: answer chk:fcomp-order
1. $(f \circ g)(x) = 2(x - 3) = 2x - 6$ and $(g \circ f)(x) = 2x - 3$. They agree for no $x$, since $-6 \ne -3$.
2. Yes. $b(c - 1) = 3 \cdot (-3) = -9$ and $d(a - 1) = (-3) \cdot 3 = -9$. Both composites are $-8x - 9$.
3. $(h \circ g \circ f)(x) = \frac{1}{(x + 1)^2}$ for $x \ne -1$, and $(f \circ g \circ h)(x) = \frac{1}{x^2} + 1$ for $x \ne 0$.
:::

::: answer chk:fcomp-domain
1. $9 - x^2 \ge 0$ gives $[-3, 3]$. $x^2 - 9 \ne 0$ gives all $x$ except $\pm 3$.
2. The domain is $[1, \infty)$, and $(g \circ f)(x) = (x - 1) + 1 = x$ there. The graph is the half line of $y = x$ from the point $(1, 1)$ to the right.
3. The inner function $x^2 + 16$ has the range $[16, \infty)$, so the range is $[4, \infty)$. For $x^4 - 2x^2$, put $u = x^2 \ge 0$ and $g(u) = (u - 1)^2 - 1$. The vertex $u = 1$ is reached at $x = \pm 1$, so the range is $[-1, \infty)$.
:::

::: answer chk:fcomp-split
1. $f(x) = 3x - 2$ and $g(u) = \sqrt u$; $f(x) = x^2 + 1$ and $g(u) = u^3$; $f(x) = x + 5$ and $g(u) = \frac2u$.
2. $B(x) = x + 1$ and $A(u) = -2u + 3$.
3. $(u - 1)(u - 9) = 0$ gives $x = \pm 1$ and $x = \pm 3$. $(u + 2)(u - 1) = 0$ gives $u = 1$ only, since $u = x^2 \ge 0$, so $x = \pm 1$.
:::

::: answer chk:fcomp-iterate
1. $f^2(x) = 3 - (3 - x) = x$. So every even iterate is the identity, and $f^{100}(5) = 5$.
2. $x^2 - 6 = x$ gives $(x - 3)(x + 2) = 0$, so 3 and $-2$. $\frac x4 + 3 = x$ gives $x = 4$.
3. $p = \frac{2}{1 - 1/3} = 3$, and $f^n(0) = 3 + \frac{0 - 3}{3^n} = 3 - \frac{3}{3^n}$.
:::

## Exercises

::: solution exr:fcomp-values
(a) $g(5) = 26$ (b) $f(10) = 19$ (c) $f(5) = 9$ (d) $g(2) = 5$ (e) $f(5) = 9$ (f) $g(-1) = 2$
:::

::: solution exr:fcomp-formulas
$(g \circ f)(x) = (3x + 2)^2 - 1 = 9x^2 + 12x + 3$. $(f \circ g)(x) = 3(x^2 - 1) + 2 = 3x^2 - 1$. $(f \circ f)(x) = 3(3x + 2) + 2 = 9x + 8$. $(g \circ g)(x) = (x^2 - 1)^2 - 1 = x^4 - 2x^2$.
:::

::: solution exr:fcomp-table
(a) $g \circ f$: $1 \mapsto 3$, $2 \mapsto 2$, $3 \mapsto 1$, $4 \mapsto 4$. $f \circ g$: $1 \mapsto 1$, $2 \mapsto 2$, $3 \mapsto 4$, $4 \mapsto 3$. $f \circ f$: $1 \mapsto 4$, $2 \mapsto 3$, $3 \mapsto 2$, $4 \mapsto 1$.

(b) $f \circ f$ exchanges 1 with 4 and 2 with 3. So $f^4 = (f \circ f) \circ (f \circ f)$ takes each $x$ back to itself: $f^4(x) = x$ for $x = 1, 2, 3, 4$.
:::

::: solution exr:fcomp-graph-read
$(f \circ g)(0) = f(4) = 2$, $(f \circ g)(4) = f(2) = 3$, $(g \circ f)(2) = g(3) = 1$, $(f \circ f)(0) = f(1) = 2$ and $(g \circ g)(1) = g(2) = 0$.
:::

::: solution exr:fcomp-fixed
(a) $x^2 - 2x = x$ gives $x(x - 3) = 0$: 0 and 3. (b) $3x - 4 = x$ gives 2. (c) $\frac1x = x$ gives $x^2 = 1$: $-1$ and 1. (d) $x^3 = x$ gives $x(x - 1)(x + 1) = 0$: $-1$, 0 and 1.
:::

::: solution exr:fcomp-iterate-values
(a) $f(2) = 4$, $f^2(2) = f(4) = 10$ and $f^3(2) = f(10) = 28$.

(b) $f^2(x) = 3(3x - 2) - 2 = 9x - 8$ and $f^3(x) = 3(9x - 8) - 2 = 27x - 26$. But $\big(f(x)\big)^2 = 9x^2 - 12x + 4$, a different function: at $x = 0$ the first is $-8$ and the second is 4.
:::

::: solution exr:fcomp-domain
(a) $(g \circ f)(x) = \frac{1}{\sqrt x - 4}$. We need $x \ge 0$ and $\sqrt x \ne 4$, so the domain is $[0, 16) \cup (16, \infty)$. $(f \circ g)(x) = \sqrt{\frac{1}{x - 4}}$. We need $x \ne 4$ and $\frac{1}{x - 4} \ge 0$, so the domain is $(4, \infty)$.

(b) $(g \circ f)(x) = (\sqrt{x - 1})^2 = x - 1$ with the domain $[1, \infty)$. $(f \circ g)(x) = \sqrt{x^2 - 1}$ with the domain $|x| \ge 1$, that is, $(-\infty, -1] \cup [1, \infty)$.
:::

::: solution exr:fcomp-decompose
(a) $f(x) = x^2 - 3x$ and $g(u) = u^4$. (b) $f(x) = 5 - 2x$ and $g(u) = \sqrt u$. (c) $f(x) = x^2 + 1$ and $g(u) = \frac{1}{u^3}$. (d) $f(x) = x + 1$ and $g(u) = u^2 + 3u - 2$. (e) $f(x) = x - 2$, $g(u) = 1 + u^2$ and $h(v) = \sqrt v$, so the function is $h \circ g \circ f$. Other answers are possible.
:::

::: solution exr:fcomp-commute
(a) By @prop:fcomp-linear-commute with $a = 2$ and $b = 1$, the condition is $1 \cdot (c - 1) = d \cdot 1$, so $d = c - 1$. The functions are $g(x) = cx + c - 1$ for any $c$, for example $3x + 2$ and $-x - 2$.

(b) $g(-1) = -c + c - 1 = -1$. The reason: let $g$ commute with $f$. Then $f(g(-1)) = g(f(-1)) = g(-1)$, since $f(-1) = -1$. So $g(-1)$ is a fixed point of $f$. By @thm:fcomp-linear-iterate the only fixed point of $f$ is $-1$, so $g(-1) = -1$.
:::

::: solution exr:fcomp-range
(a) The inner function $x^2 + 9$ has the range $[9, \infty)$, so the range is $[3, \infty)$.

(b) The inner function $x^2 + 4$ has the range $[4, \infty)$. For $u \ge 4$, $0 < \frac1u \le \frac14$, and each $y$ in $\left(0, \frac14\right]$ is $\frac1u$ for $u = \frac1y \ge 4$. The range is $\left(0, \frac14\right]$.

(c) With $u = x^2 \ge 0$, the outer function is $u^2 - 4u + 1 = (u - 2)^2 - 3$. The vertex $u = 2$ is reached at $x = \pm\sqrt 2$, and every $u \ge 0$ occurs. So the range is $[-3, \infty)$.

(d) With $u = x^2 \ge 0$, the outer function is $(u + 2)^2 - 3$. For $u \ge 0$ it is at least $4 - 3 = 1$, and each $y \ge 1$ is reached at $u = \sqrt{y + 3} - 2 \ge 0$. The range is $[1, \infty)$.
:::

::: solution exr:fcomp-solve
(a) Put $u = x^2 + x$. Then $u^2 - 8u + 12 = (u - 2)(u - 6) = 0$. The equation $x^2 + x = 2$ gives $(x - 1)(x + 2) = 0$, and $x^2 + x = 6$ gives $(x - 2)(x + 3) = 0$. The solutions are $-3$, $-2$, 1 and 2.

(b) $(u - 9)(u + 2) = 0$ with $u = x^2$. The root $u = -2$ is out of reach, and $x^2 = 9$ gives $x = \pm 3$.

(c) The domain is $x \ge 0$. Put $u = \sqrt x$, so $x = u^2$ and $u^2 - 5u + 6 = (u - 2)(u - 3) = 0$. Then $\sqrt x = 2$ or $\sqrt x = 3$, so $x = 4$ or $x = 9$. Check: $4 - 10 + 6 = 0$ and $9 - 15 + 6 = 0$.
:::

::: solution exr:fcomp-parity
(a) For every $x$, $(g \circ f)(-x) = g(f(-x)) = g(-f(x)) = g(f(x)) = (g \circ f)(x)$. The second step uses that $f$ is odd, and the third that $g$ is even.

(b) $(g \circ f)(x) = |x^3| - 1 = |x|^3 - 1$, and $|-x|^3 - 1 = |x|^3 - 1$. So it is even.

(c) $(g \circ f)(x) = x^3 + 1$. Its value at $-1$ is 0. This differs from its value 2 at 1, and from $-2$. So it is neither even nor odd.
:::

::: solution exr:fcomp-linear-iterate
(a) $p = \frac{4}{1 - 1/3} = 6$.

(b) By @thm:fcomp-linear-iterate, $f^n(0) - 6 = \frac{0 - 6}{3^n}$, so $f^n(0) = 6 - \frac{6}{3^n}$.

(c) We need $\frac{6}{3^n} < 0.01$, that is, $3^n > 600$. Since $3^5 = 243$ and $3^6 = 729$, the smallest $n$ is 6.
:::

::: solution exr:fcomp-tank
(a) $f(w) = 0.9w + 50$. The fixed point is $p = \frac{50}{1 - 0.9} = 500$.

(b) $f^n(300) - 500 = 0.9^n (300 - 500)$, so after $n$ weeks the pond contains $500 - 200 \cdot 0.9^n$ litres. For $n = 4$: $500 - 200 \cdot 0.6561 = 368.78$ litres.

(c) We need $200 \cdot 0.9^n < 50$, that is, $0.9^n < 0.25$. Now $0.9^{13} = 0.254\dots$ and $0.9^{14} = 0.228\dots$, so the answer is 14 weeks.
:::

::: hint exr:fcomp-inner
(a) $2f(x) + 3 = 4x^2 + 1$ gives $f(x) = 2x^2 - 1$. (b) Write the right side in terms of $u = 2x + 3$: $4x^2 + 12x + 10 = (2x + 3)^2 + 1$, so $f(u) = u^2 + 1$. (c) No. Compare $x = 2$ and $x = -2$: both give $f(4)$.
:::

::: hint exr:fcomp-involution
(a) Multiply the numerator and the denominator of $f(f(x))$ by $x - 1$. Also check that $f(x) \ne 1$ for every $x$, so that $f(f(x))$ is defined. (b) $f(f(x)) = a^2 x + ab + b$. You need $a^2 = 1$ and $b(a + 1) = 0$. The answers are $f(x) = x$ and $f(x) = -x + b$ for any $b$.
:::

::: hint exr:fcomp-cycle
(a) 2 and $-1$. (b) Expand both sides: each is $x^4 - 4x^2 - x + 2$. (c) The roots of $x^2 + x - 1$ are $\frac{-1 \pm \sqrt 5}{2}$. Use $x^2 = 1 - x$ for these roots to compute $f(x) = -1 - x$.
:::

::: hint exr:fcomp-heron
(a) Write $f(x) - \sqrt 2 = \frac{x^2 + 2 - 2\sqrt 2\, x}{2x}$. (b) The right side of (a) is at least 0. (c) All $x_n$ are greater than 1, so $x_{n + 1} - \sqrt 2 < \frac{(x_n - \sqrt 2)^2}{2}$. Start with $x_1 - \sqrt 2 < 0.09$.
:::

::: hint exr:fcomp-nested-abs
(a) Each step is a move or a fold of Chapter 2 and Chapter 4. The last graph has the zeros $\pm 2$ and 0 and the peaks $(\pm 1, 1)$. (b) Solve from the outside in: $\big||x| - 1\big| - 1 = \pm\frac12$, then $|x| - 1 = \pm\frac32$ or $\pm\frac12$. There are six solutions: $\pm\frac12$, $\pm\frac32$ and $\pm\frac52$.
:::

::: hint exr:fcomp-dedekind
(a) There are $N + 1$ entries and only $N$ elements. (b) Take $i < j$ from (a). If $i \ge 1$, injectivity applied to $f\big(f^{i - 1}(x)\big) = f\big(f^{j - 1}(x)\big)$ lowers both indices by 1. Repeat until $i = 0$, and put $k = j - i$. (c) For each $x$, choose $k_x$ from (b), and let $m$ be the product of all the $k_x$. (d) The function with $f(1) = f(2) = f(3) = 1$.
:::
