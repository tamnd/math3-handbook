---
title: "Shrinking the step"
---

An average speed belongs to an interval of time. A speedometer shows a speed at one moment. To get from the first to the second, we make the interval shorter and shorter, and watch the average rates. In the picture, the second point of the secant slides along the curve towards the first.

## Tables from both sides

Take $f(x) = x^2$ and the point $(1, 1)$ again. By @ex:sec-square, the secant to the point at $1 + h$ has the slope $2 + h$. Here are the slopes for steps to the right and to the left.

| $h$ | 1 | 0.1 | 0.01 | 0.001 |
|---|---|---|---|---|
| slope for the step $h$ | 3 | 2.1 | 2.01 | 2.001 |
| slope for the step $-h$ | 1 | 1.9 | 1.99 | 1.999 |

From the right the slopes come down towards 2, and from the left they climb up towards 2. In @fig:sec-shrinking the secants turn about the point $(1, 1)$, and they close in on one line through it, of slope 2. That line touches the parabola at $(1, 1)$.

::: figure fig:sec-shrinking {fig=s24-sec-shrinking width=0.8}
Secants of $y = x^2$ through $(1, 1)$, to the points at $x = 2$, $1.5$ and $1.25$ on the right and at $x = 0$ and $0.5$ on the left. As the second point slides towards $(1, 1)$, the secants turn towards the dashed line of slope 2, the tangent at $(1, 1)$.
:::

We cannot take $h = 0$. The secant then has two equal points, which do not fix a line, and the quotient $\frac{f(1) - f(1)}{0}$ is $\frac{0}{0}$, which has no value. The formula $2 + h$ comes from the quotient after we divide by $h \ne 0$. Its value at $h = 0$ is the number that the slopes approach, but we must say what "approach" means.

## The slope at a point

Chapter 8 gave a meaning to "approach" for sequences. So we let the step run through a sequence. With $h = \frac1n$ the secant slopes are $2 + \frac1n$, and with $h = -\frac1n$ they are $2 - \frac1n$. Since $\frac1n \to 0$, both sequences tend to 2 by @thm:sql-rules. The same holds for every sequence of steps that tends to 0. @fig:sec-table-picture draws the slopes against the steps.

::: figure fig:sec-table-picture {fig=s24-sec-table-picture width=0.8}
The secant slopes $m(h) = 2 + h$ of $y = x^2$ at $(1, 1)$, plotted against the step $h$, for $h = \pm\frac1n$ with $n = 1, 2, \dots, 10$. The dots lie on the line $m = 2 + h$ and close in on the height 2 from both sides. At $h = 0$ there is no secant, so the circle there is hollow.
:::

::: definition def:sec-slope (The slope of a curve at a point)
Let $f$ be defined on an open interval that contains $a$. Suppose that there is a number $m$ with this property: for every sequence $h_n$ of nonzero numbers with $h_n \to 0$ and $a + h_n$ in the interval,
$$ \frac{f(a + h_n) - f(a)}{h_n} \to m. $$
Then the graph of $f$ has the slope $m$ at the point $(a, f(a))$, and the line through this point with the slope $m$ is the tangent line of the graph there.
:::

This number is the **slope of a curve** at a point. In words: as the step $h$ comes close to 0, from either side, the secant slopes come close to $m$. By @prop:sql-unique a sequence has at most one limit, so a curve has at most one slope at a point. N1 Calculus defines the limit of a function directly, and proves that it agrees with this definition.

::: proposition prop:sec-square-slope (The slope of the square)
The graph of $y = x^2$ has the slope $2a$ at the point $(a, a^2)$. The tangent line there is $y = 2ax - a^2$.
:::

::: proof
For $h \ne 0$, the secant slope is
$$ \frac{(a + h)^2 - a^2}{h} = \frac{2ah + h^2}{h} = 2a + h. $$
Let $h_n \ne 0$ and $h_n \to 0$. By @thm:sql-rules, $2a + h_n \to 2a + 0 = 2a$. The tangent is $y = a^2 + 2a(x - a) = 2ax - a^2$.
:::

This is the tangent of @prop:sys-tangent-slope in S15, where it was the one line of that slope that meets the parabola at one point. The new definition does not need the special shape of a parabola, so it works for every curve.

The idea is the same as for the velocity in @sec:pmc-speed, where the time step shrank. For the falling stone of @sec:sec-average-rate, the average speed between $1$ and $1 + h$ seconds is $10 + 5h$, which tends to 10 for every sequence of steps $h_n \to 0$. So at the moment $t = 1$ the stone falls at 10 metres per second. This is what a speedometer would show, if a stone had one.

::: pitfall pit:sec-zero (Do not put h = 0 into the quotient)
The quotient $\frac{(1 + h)^2 - 1}{h}$ at $h = 0$ is $\frac00$, which has no value. It does not mean 0, 1 or "anything". Simplify first, divide by $h \ne 0$, and only then let $h$ approach 0.
:::

## A corner has no slope

Not every curve has a slope at every point. The graph of $|x|$ has a corner at the origin (@fig:sec-corner).

::: proposition prop:sec-corner (No slope at the corner)
The graph of $y = |x|$ has no slope at $(0, 0)$.
:::

::: proof
The secant slope for the step $h \ne 0$ is $\frac{|h| - 0}{h}$. It is 1 for $h > 0$ and $-1$ for $h < 0$. Take $h_n = \frac{(-1)^n}{n}$, which tends to 0. The secant slopes are $-1, 1, -1, 1, \dots$, that is, $(-1)^n$, and this sequence has no limit. So no number $m$ has the property of @def:sec-slope.
:::

::: figure fig:sec-corner {fig=s24-sec-corner width=0.7}
(a) The graph of $y = |x|$. Every secant from the origin to a point on the right has the slope 1, and every secant to a point on the left has the slope $-1$. (b) The secant slopes against the step $h$. However small the step, the two sides disagree, and the graph has no slope at the corner.
:::

At every other point, $|x|$ has a slope. For $a > 0$ and $|h| < a$, the point $a + h$ is positive, so $|a + h| - |a| = h$ and every secant slope is 1. For $a < 0$ every slope is $-1$.

::: pitfall pit:sec-one-side (A table from one side is not enough)
For $|x|$ at 0, the steps $h = 1, 0.1, 0.01, 0.001$ give the slopes $1, 1, 1, 1$. A table with only these steps suggests the slope 1. The steps on the left give $-1$ each time. Always make the table from both sides.
:::

::: check chk:sec-shrinking
1. Make a table of secant slopes of $y = x^2$ at $(3, 9)$ for $h = \pm 0.1$ and $\pm 0.01$. Which slope do they suggest? Prove it with the formula $2a + h$.
2. A stone falls $d(t) = 5t^2$ metres in $t$ seconds. How fast does it fall at $t = 2$?
3. Find the tangent line of $y = x^2$ at $(-2, 4)$.
4. Does the graph of $y = |x - 2|$ have a slope at $(2, 0)$? At $(5, 3)$?
:::
