---
title: "Sketching a graph from its pieces"
---

A graphing program shows one window of a curve, and it cannot tell us why the curve has its shape. A sketch by hand collects a few facts that we can prove, and joins them with a table. In this section we sketch $y = x^2 e^{-x}$ and the ellipse $\frac{x^2}{9} + \frac{y^2}{4} = 1$.

## A plan for a sketch

To sketch $y = f(x)$ for a function built from the twelve basic functions of Chapter 1, ask five questions.

1. *Domain.* Where is $f$ defined? Use the three conditions of @sec:nfo-domain-hunt: no zero denominator, no negative number under an even root, no logarithm of a number that is not positive.
2. *Zeros and sign.* Where is $f(x) = 0$, and where is $f$ positive or negative? A [[sign-chart|sign chart]] of the factors answers this.
3. *Symmetry.* Is $f$ even or odd? Then half of the work is enough.
4. *Ends.* What happens far to the left and right, and near the points missing from the domain? The ladder of growth of Chapter 8 decides which factor wins.
5. *Table.* Compute values, more of them where the first four answers leave doubt, and join the points by a smooth curve.

The first four questions give the frame of the graph, and the table fills it in.

## The ends and the ladder of growth

The ladder of Chapter 8 says that $\frac{n^k}{b^n} \to 0$ for every whole $k \ge 1$ and every $b > 1$. For a sketch we need this for every large real $x$. We say that $f(x)$ *tends to $L$ as $x$ grows* if for every tolerance $\varepsilon > 0$ there is a number $X$ with $|f(x) - L| < \varepsilon$ for every $x > X$. This is the definition of @sec:sql-tends with a real $x$ in place of the index $n$, and N1 studies it in full.

::: proposition prop:rfc-ends (Powers lose against e to the x)
For every whole number $k \ge 1$, $x^k e^{-x}$ tends to 0 as $x$ grows.
:::

::: proof
Let $x \ge 1$, and let $n$ be the whole number with $n \le x < n + 1$. Then $x^k < (n + 1)^k$ and $e^{-x} \le e^{-n}$, so
$$ 0 < x^k e^{-x} < (n + 1)^k e^{-n} = e \cdot \frac{(n + 1)^k}{e^{n+1}}. $$
By @prop:sql-ladder with $b = e$, the sequence $\frac{m^k}{e^m}$ tends to 0. So for a given $\varepsilon$ there is an $N$ with $e \cdot \frac{m^k}{e^m} < \varepsilon$ for every $m \ge N$. Every $x > N$ has $n + 1 > N$, and then $x^k e^{-x} < \varepsilon$.
:::

On the left, for $x \le -1$, we have $x^2 e^{-x} \ge e^{|x|}$, which passes every level, by @thm:gsq-size.

## Two inequalities from the tangent of e to the x

Calculus finds the highest point of a hump with slopes. We find it here with one inequality. In S18, @fig:enum-above showed that the graph of $e^x$ lies above its tangent line $y = 1 + x$ at $(0, 1)$, and @prop:enum-above proved this at the points $\pm\frac1k$. We prove it for every $x$.

::: lemma lem:rfc-exp-line (The graph above its tangent)
For every real number $x$, $e^x \ge 1 + x$, with equality only at $x = 0$.
:::

::: proof
For $x \le -1$, the right side is at most 0 and the left side is positive. Let $x > -1$. For every whole $n \ge 1$, the number $r = \frac{x}{n}$ is more than $-1$, so the inequality of Bernoulli @prop:dbl-bernoulli gives
$$ \left(1 + \frac{x}{n}\right)^n \ge 1 + n \cdot \frac{x}{n} = 1 + x. $$
As $n$ grows, the left side tends to $e^x$, the continuous compounding of @def:enum-continuous with the rate $x$. S18 proved this for $x > 0$, and N1 proves it for every $x$. A limit of numbers that are all at least $1 + x$ is itself at least $1 + x$, so $e^x \ge 1 + x$. For $x \ne 0$ with $x > -2$, apply this to $\frac{x}{2}$, where both sides are positive, and square: $e^x \ge \left(1 + \frac{x}{2}\right)^2 = 1 + x + \frac{x^2}{4} > 1 + x$. For $x \le -2$ the inequality is strict by the first line.
:::

::: lemma lem:rfc-log-bounds (Bounds for the logarithm)
For every $x > -1$,
$$ \frac{x}{1 + x} \le \ln(1 + x) \le x, $$
with equality only at $x = 0$.
:::

::: proof
Put $y = \ln(1 + x)$, so $e^y = 1 + x$. @lem:rfc-exp-line gives $1 + x \ge 1 + y$, which is the right inequality. With $-y$ in place of $x$ it gives $\frac{1}{1 + x} = e^{-y} \ge 1 - y$, so $y \ge 1 - \frac{1}{1 + x} = \frac{x}{1 + x}$. Equality in either step needs $y = 0$, that is, $x = 0$.
:::

## The graph of x squared times e to the minus x

::: example ex:rfc-milestone (The milestone sketch)
Sketch $f(x) = x^2 e^{-x}$.

*Domain.* The whole line.

*Zeros and sign.* Since $e^{-x} > 0$, $f(0) = 0$ and $f(x) > 0$ for every $x \ne 0$. The graph touches the $x$-axis at the origin and lies above it elsewhere.

*Symmetry.* $f(-1) = e$ and $f(1) = \frac1e$, so $f$ is neither even nor odd.

*Ends.* By @prop:rfc-ends, the $x$-axis is a horizontal asymptote on the right. On the left, $f(x)$ passes every level.

*Table.* On the right the graph starts at 0, rises, and comes back down towards 0, so it has a highest point. The table finds it near $x = 2$.

| $x$ | $-1$ | $-0.5$ | 0 | 0.5 | 1 | 1.5 | 2 | 2.5 | 3 | 4 | 6 | 8 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $f(x)$ | 2.718 | 0.412 | 0 | 0.152 | 0.368 | 0.502 | 0.541 | 0.513 | 0.448 | 0.293 | 0.089 | 0.021 |

@fig:rfc-pieces shows the frame and the finished sketch.
:::

::: figure fig:rfc-pieces {fig=s24-rfc-pieces width=1}
(a) The frame of the sketch of $y = x^2 e^{-x}$: a zero at the origin, no points below the axis, a steep rise on the left and a slow fall towards the axis on the right. (b) The table of values, joined by a smooth curve, with the highest point on the right at $(2, 0.541)$.
:::

The table suggests a hump at $x = 2$, but a table cannot rule out a higher point at $x = 1.97$. The two lemmas settle it.

::: proposition prop:rfc-hump (Down, up, down)
The function $f(x) = x^2 e^{-x}$ decreases for $x \le 0$, increases for $0 \le x \le 2$ and decreases for $x \ge 2$. So for $x \ge 0$ its largest value is $f(2) = \frac{4}{e^2} = 0.541\ldots$
:::

::: proof
For $s < t \le 0$, both $t^2 < s^2$ and $e^{-t} < e^{-s}$, so $f(t) < f(s)$.

Now let $0 < s < t$, and compare $f(t)$ with $f(s)$ through
$$ \ln\frac{f(t)}{f(s)} = 2\ln\frac{t}{s} - (t - s). $$
Put $u = \frac{t - s}{s} > 0$, so that $\frac{t}{s} = 1 + u$ and $\frac{u}{1 + u} = \frac{t - s}{t}$. By @lem:rfc-log-bounds, with strict inequalities since $u \ne 0$,
$$ \frac{t - s}{t} < \ln\frac{t}{s} < \frac{t - s}{s}. $$
If $t \le 2$, the left inequality gives $2\ln\frac{t}{s} > \frac{2}{t}(t - s) \ge t - s$, so $f(t) > f(s)$. If $s \ge 2$, the right inequality gives $2\ln\frac{t}{s} < \frac{2}{s}(t - s) \le t - s$, so $f(t) < f(s)$. The case $s = 0$ holds because $f(0) = 0 < f(t)$.
:::

So the graph comes down from the upper left, touches the axis at its lowest point $(0, 0)$, climbs to $(2, 0.541)$ and sinks back towards the axis. N1 finds such points with slopes: at the top of a smooth hump the slope is 0.

## The ellipse

The ellipse of Chapter 4 is not the graph of a function, but the same questions work.

::: example ex:rfc-ellipse (The ellipse from its pieces)
Sketch $\frac{x^2}{9} + \frac{y^2}{4} = 1$.

*Where the curve can live.* Since $\frac{y^2}{4} \ge 0$, every point has $\frac{x^2}{9} \le 1$, so $|x| \le 3$. In the same way $|y| \le 2$.

*Zeros.* $y = 0$ gives $x = \pm 3$, and $x = 0$ gives $y = \pm 2$: the four vertices.

*Symmetry.* The equation does not change when $x$ is replaced by $-x$, or $y$ by $-y$. So the quarter with $x \ge 0$, $y \ge 0$ is enough.

*Table.* In that quarter, $y = \frac23\sqrt{9 - x^2}$:

| $x$ | 0 | 1 | 2 | 2.5 | 3 |
|---|---|---|---|---|---|
| $y$ | 2 | 1.886 | 1.491 | 1.106 | 0 |

The values fall slowly at first and fast near $x = 3$, where the curve turns vertical. The foci are at $(\pm c, 0)$ with $c^2 = 9 - 4 = 5$, so $c = \sqrt5 = 2.236$. @fig:rfc-ellipse shows the result.
:::

::: figure fig:rfc-ellipse {fig=s24-rfc-ellipse width=0.65}
The ellipse $\frac{x^2}{9} + \frac{y^2}{4} = 1$ in its box. The dark dots come from the table, the light dots are their mirror images in the axes, and the crosses mark the foci $(\pm\sqrt5, 0)$.
:::

::: pitfall pit:rfc-window (One window, or one table, can hide the shape)
In a window with $-10 \le x, y \le 10$, the graph of $x^2 e^{-x}$ is a wall near the $y$-axis and a flat line on the right: the hump is too low to see. A table at whole numbers can fail too: $\sin(\pi x)$ is 0 at every whole number, but 1 at $x = \frac12$. Find the frame first, and choose the window and the table from it.
:::

::: check chk:rfc-sketch
1. Find the domain, the zeros and the sign of $f(x) = x e^{-x}$, and say what happens at both ends.
2. Is $g(x) = x^2 e^{-x^2}$ even, odd or neither? What does that save in a sketch?
3. Which is larger at $x = 30$: $x^5$ or $e^x$? Which wins as $x$ grows?
4. Sketch $\frac{x^2}{16} + y^2 = 1$: give its box, its vertices and its foci.
:::
