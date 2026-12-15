---
title: The function e to the x
---

The number $e$ lies between 2 and 3, so it is a base like any other, and Chapter 3 gives a meaning to $e^x$ for every real number $x$. The result is the most important [[exp-function|exponential function]] of all.

::: definition def:enum-natural-exp (The natural exponential function)
The **natural exponential function** is the function $x \mapsto e^x$, with domain all real numbers. It is also written $\exp x$.
:::

Since $2 < e < 3$, the rule "larger base, larger power" (@prop:rexp-base-order) gives $2^x < e^x < 3^x$ for $x > 0$, and the reverse order for $x < 0$. So the graph of $y = e^x$ runs between the graphs of $y = 2^x$ and $y = 3^x$, and all three pass through $(0, 1)$ (@fig:enum-graphs).

::: figure fig:enum-graphs {fig=s18-enum-graphs width=1}
(a) The graphs of $y = 2^x$, $y = e^x$ and $y = 3^x$. All three pass through $(0, 1)$, and the graph of $e^x$ runs between the other two. (b) Near $(0, 1)$, each graph is close to a line through this point. The slopes of the lines are about 0.69 for $2^x$, exactly 1 for $e^x$, and about 1.10 for $3^x$.
:::

## The slope at (0, 1)

Look at part (b) of @fig:enum-graphs. Near the point $(0, 1)$, each graph looks almost straight. How steep is it there? We cannot take two points of the graph at the same place, so we take a second point $(h, b^h)$ close to $(0, 1)$, and we compute the slope of the chord between them:
$$ \text{slope of the chord} = \frac{b^h - 1}{h}. $$

| $h$ | 0.1 | 0.01 | 0.001 |
|---|---|---|---|
| $\frac{2^h - 1}{h}$ | 0.7177 | 0.6956 | 0.6934 |
| $\frac{e^h - 1}{h}$ | 1.0517 | 1.0050 | 1.0005 |
| $\frac{3^h - 1}{h}$ | 1.1612 | 1.1047 | 1.0992 |

For the base 2 the slopes settle near $0.693$, and for the base 3 near $1.099$. For the base $e$ they settle at 1. We now prove this for the base $e$, with no calculator.

::: proposition prop:enum-chord (The chords of e to the x at (0, 1))
Let $k \ge 2$ be a whole number, and let $h = \frac1k$. Then
$$ 1 + h < e^h < \frac{1}{1 - h}, \qquad \text{so} \qquad 1 < \frac{e^h - 1}{h} < \frac{1}{1 - h}. $$
:::

::: proof
For the left inequality, $a_k < e$ by @def:enum-e. Raise both sides to the power $\frac1k$ with @prop:rexp-base-order:
$$ e^{1/k} > a_k^{1/k} = \left(\left(1 + \tfrac1k\right)^k\right)^{1/k} = 1 + \tfrac1k = 1 + h. $$
For the right inequality, use the upper row with $k - 1$, which is a whole number at least 1: $e < b_{k-1} = \left(1 + \frac{1}{k-1}\right)^k$. Raise both sides to the power $\frac1k$:
$$ e^{1/k} < 1 + \frac{1}{k-1} = \frac{k}{k-1} = \frac{1}{1 - \frac1k} = \frac{1}{1 - h}. $$
For the slopes, subtract 1 and divide by $h > 0$. On the left, $\frac{(1 + h) - 1}{h} = 1$. On the right, $\frac{1}{1 - h} - 1 = \frac{h}{1 - h}$, and dividing by $h$ gives $\frac{1}{1 - h}$.
:::

For $h = \frac{1}{100}$ the slope of the chord lies between 1 and $\frac{100}{99} \approx 1.0101$. For $h = \frac{1}{1000}$ it lies between 1 and $\frac{1000}{999} \approx 1.001$. As the second point comes closer, the chords turn towards the line through $(0, 1)$ with the slope 1, the line $y = 1 + x$ (@fig:enum-chords). This line touches the graph at $(0, 1)$: it is the tangent of the graph there. N1 Calculus calls its slope the derivative of $e^x$ at 0.

::: figure fig:enum-chords {fig=s18-enum-chords width=0.8}
The chords of $y = e^x$ from $(0, 1)$ to the points at $h = 1$, $\frac12$ and $\frac14$, with the slopes $1.72$, $1.30$ and $1.14$. As $h$ gets smaller, the chords turn towards the dashed line $y = 1 + x$, the tangent at $(0, 1)$.
:::

The same steps work for chords to the left of $(0, 1)$ (@exr:enum-left-chords). For the bases 2 and 3 the slopes at $(0, 1)$ are not 1. Chapter 7 shows that they are the numbers $\ln 2 \approx 0.693$ and $\ln 3 \approx 1.099$.

## Why e is natural

Among all bases, $e$ is the one base whose graph crosses the $y$-axis at the slope 1. This fact has a strong consequence: at every point of the graph of $y = e^x$, the slope is equal to the height. Here is the reason. By the law of a product of powers, $e^{x + h} = e^x \cdot e^h$, so the chord from $(x, e^x)$ to $(x + h, e^{x+h})$ has the slope
$$ \frac{e^{x+h} - e^x}{h} = e^x \cdot \frac{e^h - 1}{h}. $$
The second factor is the slope of a chord at $(0, 1)$, which comes close to 1. So the slope at $(x, e^x)$ is $e^x$. A quantity that grows at a rate equal to its size is the simplest model of growth, and N1 Calculus builds on it.

The tangent at $(0, 1)$ also lies below the whole graph, as @fig:enum-above shows.

::: figure fig:enum-above {fig=s18-enum-above width=0.75}
The graph of $y = e^x$ and its tangent $y = 1 + x$ at $(0, 1)$. The graph lies above the line everywhere and touches it only at $(0, 1)$.
:::

::: proposition prop:enum-above (The graph above its tangent)
Let $k \ge 1$ be a whole number, and let $h = \frac1k$. Then $e^h > 1 + h$ and $e^{-h} > 1 - h$.
:::

::: proof
For $k = 1$, $e > a_1 = 2$ and $e^{-1} > 0$. For $k \ge 2$, the first inequality is the left part of @prop:enum-chord. The right part says $e^h < \frac{1}{1 - h}$. Both sides are positive, and taking the reciprocal of both sides turns the order, so $e^{-h} > 1 - h$.
:::

So the points of the graph at $x = \pm \frac1k$ lie above the tangent. N1 Calculus proves that $e^x \ge 1 + x$ for every real number $x$, with equality only at $x = 0$.

::: check chk:enum-natural-exp
1. Without a calculator, put $2^{0.5}$, $e^{0.5}$ and $3^{0.5}$ in order. Do the same for $2^{-1}$, $e^{-1}$ and $3^{-1}$.
2. Use @prop:enum-chord with $h = \frac15$ to give an interval for $e^{0.2}$.
3. Compute the slope of the chord of $y = e^x$ from $(0, 1)$ to $(1, e)$. Is it larger or smaller than 1?
4. Write the equation of the tangent of $y = e^x$ at $(0, 1)$, and check that the point $(1, e)$ lies above it.
:::
