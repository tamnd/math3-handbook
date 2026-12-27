---
title: Local extrema and Fermat's rule
---

Cut a square of side $x$ from each corner of a square card of side 12 centimetres, and fold up the four flaps. The open box has the volume $V(x) = x(12 - 2x)^2$ for $0 \le x \le 6$. By the extreme value theorem (@thm:extreme-value) the continuous function $V$ has a largest value on $[0, 6]$. This section shows how the derivative finds it: at the top of a smooth hill the tangent line is horizontal.

::: definition def:local-maximum (Local maximum)
Let $f : D \to \mathbb{R}$ and $c \in D$. The function $f$ has a **local maximum** at $c$ when there is a $\delta > 0$ with $f(x) \le f(c)$ for all $x \in D$ with $|x - c| < \delta$.
:::

::: lean def:local-maximum
:::

::: definition def:local-minimum (Local minimum)
Let $f : D \to \mathbb{R}$ and $c \in D$. The function $f$ has a **local minimum** at $c$ when there is a $\delta > 0$ with $f(x) \ge f(c)$ for all $x \in D$ with $|x - c| < \delta$.
:::

::: lean def:local-minimum
:::

A local extremum is a local maximum or a local minimum. A maximum in the sense of @def:int-extremum is a local maximum with any $\delta$; we also call it a global maximum. A local maximum need not be global, as @fig:mvt-fermat-rule shows.

::: figure fig:mvt-fermat-rule {fig=n1-fermat-rule width=0.8}
The graph of $f(x) = x^3 - \tfrac92 x^2 + 6x$ on $[0, 3]$. It has a local maximum at 1 and a local minimum at 2, where the tangent lines, drawn in colour, are horizontal. The global minimum is at the end point 0 and the global maximum at the end point 3, where the tangent lines are not horizontal.
:::

::: theorem thm:fermat-extremum (Fermat's rule)
Let $f$ be defined on an open interval that contains $c$. If $f$ has a local extremum at $c$ and $f$ is differentiable at $c$, then $f'(c) = 0$.
:::

::: proof
Let $f$ have a local maximum at $c$, with the number $\delta$ of @def:local-maximum. We may take $\delta$ so small that $(c - \delta, c + \delta)$ lies in the open interval. For $0 < h < \delta$ we have $f(c + h) - f(c) \le 0$ and $h > 0$, so
$$ \frac{f(c + h) - f(c)}{h} \le 0 . $$
As $h \to 0^+$ the quotient tends to $f'(c)$, and limits keep weak inequalities, so $f'(c) \le 0$. For $-\delta < h < 0$ the numerator is again $\le 0$ but $h < 0$, so the quotient is $\ge 0$. As $h \to 0^-$ this gives $f'(c) \ge 0$. Together, $f'(c) = 0$. At a local minimum of $f$, the function $-f$ has a local maximum, so $-f'(c) = 0$.
:::

::: lean thm:fermat-extremum
:::

The proof uses points on both sides of $c$, and this is why $c$ must be an inner point. In @fig:mvt-fermat-rule the end point 3 is a maximum with $f'(3) = 6$. A point $c$ with $f'(c) = 0$ is a **critical point** of $f$. Fermat's rule says that the local extrema of a differentiable function on an open interval are among its critical points. This gives a method for a continuous function $f$ on $[a, b]$ that is differentiable on $(a, b)$. The maximum and the minimum exist by @thm:extreme-value. Each of them is at an end point or at an inner point, and at an inner point it is a local extremum, so there $f' = 0$. So we compute $f$ at $a$, at $b$ and at the critical points in $(a, b)$, and compare the values.

::: example ex:mvt-box (The largest box)
For the box above, $V(x) = 4x^3 - 48x^2 + 144x$ and
$$ V'(x) = 12x^2 - 96x + 144 = 12(x - 2)(x - 6) . $$
The only critical point in $(0, 6)$ is 2. The values are $V(0) = 0$, $V(6) = 0$ and $V(2) = 2 \cdot 8^2 = 128$. So the largest box has the volume 128 cubic centimetres, for $x = 2$.
:::

::: example ex:mvt-closed-interval (Extreme values on a closed interval)
Let $f(x) = x^3 - \tfrac92 x^2 + 6x$ on $[0, 3]$, the function of @fig:mvt-fermat-rule. Then $f'(x) = 3x^2 - 9x + 6 = 3(x - 1)(x - 2)$, with the critical points 1 and 2. The values are $f(0) = 0$, $f(1) = 2.5$, $f(2) = 2$ and $f(3) = 4.5$. The largest is 4.5 and the smallest is 0, both at end points. The critical points give a local maximum and a local minimum, since $f$ rises on $[0, 1]$, falls on $[1, 2]$ and rises on $[2, 3]$; @sec:mvt-consequences proves this from the sign of $f'$.
:::

::: pitfall pit:mvt-critical-point
A critical point need not be a local extremum, and a local extremum need not be a critical point. The function $x^3$ has $f'(0) = 0$, but $x^3 < 0$ for $x < 0$ and $x^3 > 0$ for $x > 0$, so 0 is neither a local maximum nor a local minimum. The function $|x|$ has a minimum at 0, but no derivative there. And at an end point of an interval, an extremum can have any slope. Always check the end points and the points where $f'$ does not exist.
:::

::: check chk:mvt-fermat
1. Find the largest and the smallest value of $x^3 - 3x$ on $[0, 2]$.
2. Find the local extrema of $x^4 - 2x^2$ on $\mathbb{R}$. Hint: $x^4 - 2x^2 + 1 = (x^2 - 1)^2$.
3. The function $f(x) = x$ on $[0, 1]$ has a maximum at 1, but $f'(1) = 1$. Why does this not contradict Fermat's rule?
:::
