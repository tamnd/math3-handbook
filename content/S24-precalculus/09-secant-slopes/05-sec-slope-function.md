---
title: "The slope function"
---

The graph of $y = x^2$ has the slope $2a$ at the point where $x = a$. The point was fixed in each computation, but the answer is a formula in $a$. At $x = 1$ the slope is 2, at $x = 3$ it is 6, and at $x = -2$ it is $-4$. So the slopes of one function make a new function.

## Slopes make a function

::: definition def:sec-slope-function (The slope function)
Let $f$ be defined on an open interval, and suppose that its graph has a slope at each point of the interval. The function that sends each $x$ of the interval to the slope of the graph at $(x, f(x))$ is the **slope function** of $f$.
:::

The results of @sec:sec-powers and @sec:sec-exp-sin give a table.

| function | $x^n$ | $\frac1x$ | $\sqrt x$ | $e^x$ | $b^x$ | $\sin x$ | $\cos x$ |
|---|---|---|---|---|---|---|---|
| slope function | $n x^{n-1}$ | $-\frac{1}{x^2}$ | $\frac{1}{2\sqrt x}$ | $e^x$ | $(\ln b)\, b^x$ | $\cos x$ | $-\sin x$ |

Here $n \ge 1$ is a whole number and $b > 0$. The reciprocal needs $x \ne 0$, and the root needs $x > 0$. By @prop:sec-sum-rule, the slope function of a sum is the sum of the slope functions, and a constant factor stays in front. So the slope function of $5x^3 - 2\sin x + 7$ is $15x^2 - 2\cos x$.

Two lines of the table stand out. The function $e^x$ is its own slope function. The function $2^x$ has the slope function $(\ln 2)\, 2^x \approx 0.693 \cdot 2^x$, a fixed multiple of itself.

::: example ex:sec-growth-rate (The growth rate of the bacteria)
In @ex:sec-population there were $P(t) = 1000 \cdot 2^t$ cells after $t$ hours. By @cor:sec-base and the rule for multiples, the slope of $P$ at the time $t$ is
$$ 1000 \cdot (\ln 2)\, 2^t = (\ln 2)\, P(t) \approx 0.693\, P(t) $$
cells per hour. At the start the culture grows at about 693 cells per hour, and when it has 8000 cells, at about 5545 cells per hour. The rate of growth is proportional to the size, which is why it doubles every hour, like the size.
:::

## Sketching a slope function

We can sketch a slope function from a graph without a formula. Read the graph from left to right.

1. Where the tangent is level, the slope function is 0.
2. Where the graph rises, the slope function is positive, and where it falls, the slope function is negative.
3. Where the graph is steeper, the slope function is further from 0.
4. At a corner, the slope function has a gap.

::: example ex:sec-sketch (The slope function of a cubic)
@fig:sec-slope-function shows the graph of $f(x) = x^3 - 3x$ above and its slope function below. The graph rises up to $x = -1$, falls from $-1$ to $1$, and rises again after 1. So the slope function is positive, then negative, then positive, with zeros at $\pm 1$. The graph falls most steeply at $x = 0$, where the slope function has its lowest value. The formula of @ex:sec-cubic confirms the sketch: the slope function is $3x^2 - 3$, a parabola with zeros at $\pm 1$ and the lowest value $-3$ at 0.
:::

::: figure fig:sec-slope-function {fig=s24-sec-slope-function width=0.85}
Above, the graph of $f(x) = x^3 - 3x$, with level tangents at the peak $(-1, 2)$ and at the valley $(1, -2)$. Below, at the same scale of $x$, its slope function $3x^2 - 3$. It is positive where $f$ rises, negative where $f$ falls, and 0 below the peak and the valley.
:::

## Peaks, valleys and flat points

A function $f$ has a peak at $a$ if $f(x) \le f(a)$ for all $x$ in an open interval around $a$. It has a valley at $a$ if $f(x) \ge f(a)$ for all such $x$. At the top of a smooth hill the path is level for an instant. The next theorem says this with slopes.

::: theorem thm:sec-peak (The slope at a peak or a valley)
If $f$ has a peak or a valley at $a$, and its graph has a slope at $(a, f(a))$, then this slope is 0.
:::

::: proof
Let $f$ have a peak at $a$, and let $m$ be the slope. For the steps $h_n = \frac1n$, from some index on $a + h_n$ lies in the interval, so $f(a + h_n) - f(a) \le 0$ and the secant slopes are $\le 0$. A limit of numbers $\le 0$ is $\le 0$, by @exr:sql-sign, so $m \le 0$. For $h_n = -\frac1n$ the top is $\le 0$ and the bottom is negative, so the secant slopes are $\ge 0$, and $m \ge 0$. Hence $m = 0$. If $f$ has a valley at $a$, then $-f$ has a peak there, with the slope $-m$ by @prop:sec-sum-rule. So $-m = 0$.
:::

The converse is false. The graph of $y = x^3$ has the slope $3 \cdot 0^2 = 0$ at the origin, but it rises on both sides: $x^3 < 0$ for $x < 0$ and $x^3 > 0$ for $x > 0$. The origin is a flat point, neither a peak nor a valley. @fig:sec-peaks shows the three cases.

::: figure fig:sec-peaks {fig=s24-sec-peaks width=0.9}
(a) A peak and a valley of $y = x^3 - 3x$, with level tangents. (b) A flat point of $y = x^3$ at the origin: the tangent is level, the $x$-axis, but the graph rises on both sides and crosses it.
:::

::: example ex:sec-box (The largest box again)
In @ex:ieq-box a sheet of side 12 became an open box with the volume $V(x) = x(12 - 2x)^2 = 4x^3 - 48x^2 + 144x$, for $0 < x < 6$. Its slope function is
$$ 12x^2 - 96x + 144 = 12(x - 2)(x - 6). $$
In the interval $0 < x < 6$ it is 0 only at $x = 2$. The volume is small near both ends, and N1 proves that it has a largest value inside. By @thm:sec-peak, this value sits where the slope is 0, so at $x = 2$, with $V(2) = 128$. The mean inequality of Chapter 3 gave the same box.
:::

::: pitfall pit:sec-flat (A zero slope is not always a peak)
A zero of the slope function marks a candidate, not a peak. The point may be a valley or a flat point, as for $x^3$ at 0. And a peak need not have a slope at all: $-|x|$ has a peak at 0 and no slope there. Check each candidate with the signs of the slope on both sides, and check the corners and the ends of the interval too.
:::

::: check chk:sec-slope-function
1. Write the slope functions of $4x^5 - x^2$, $3e^x + \cos x$ and $10^x$.
2. Sketch a graph that rises, has a level tangent at $x = 2$, and then falls. Sketch its slope function below it.
3. Find the peaks and the valleys of $x^3 - 12x$, and say which is which.
4. The slope of $f(x) = x^4$ at 0 is 0. Is the origin a peak, a valley or a flat point?
:::
