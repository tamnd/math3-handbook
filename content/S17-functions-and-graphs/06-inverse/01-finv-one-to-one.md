---
title: "One-to-one functions"
---

A machine can run backwards when each output comes from only one input. Then the output tells us the input. In this section we name this property, and we learn two ways to test it: by algebra and by the graph.

## Different inputs, different outputs

::: definition def:finv-one-to-one (One-to-one)
A function $f$ is one-to-one when different inputs give different outputs: for all $x_1$ and $x_2$ in the domain of $f$, if $x_1 \ne x_2$, then $f(x_1) \ne f(x_2)$.
:::

A **one-to-one function** never takes the same value twice. The condition in the definition has an equivalent form, which is often easier to use: if $f(x_1) = f(x_2)$, then $x_1 = x_2$. The two forms say the same thing. The second form is the contrapositive of the first, in the language of F1.

To prove that $f$ is one-to-one, we start from $f(x_1) = f(x_2)$ and show $x_1 = x_2$. To prove that $f$ is not one-to-one, one example is enough: two different inputs with the same output.

::: example ex:finv-test (Three tests by algebra)
(a) $f(x) = 2x + 3$ is one-to-one. Let $2x_1 + 3 = 2x_2 + 3$. Subtract 3 and divide by 2: $x_1 = x_2$.

(b) $g(x) = x^2$ is not one-to-one, since $g(-3) = 9 = g(3)$ and $-3 \ne 3$.

(c) $h(x) = \frac{1}{x - 1}$ with $x \ne 1$ is one-to-one. Let $\frac{1}{x_1 - 1} = \frac{1}{x_2 - 1}$. Both sides are not 0, so we can take reciprocals: $x_1 - 1 = x_2 - 1$, and $x_1 = x_2$.
:::

The cube function needs a factorization.

::: proposition prop:finv-cube (The cube is one-to-one)
The function $x \mapsto x^3$ with the domain $\mathbb{R}$ is one-to-one.
:::

::: proof
Let $x_1^3 = x_2^3$. Then $0 = x_1^3 - x_2^3 = (x_1 - x_2)(x_1^2 + x_1 x_2 + x_2^2)$. The second factor is
$$ x_1^2 + x_1 x_2 + x_2^2 = \left(x_1 + \frac{x_2}{2}\right)^2 + \frac34 x_2^2. $$
It is a sum of two squares, so it is 0 only when $x_2 = 0$ and $x_1 + \frac{x_2}{2} = 0$, that is, when $x_1 = x_2 = 0$. So either the first factor is 0, or $x_1 = x_2 = 0$. In both cases $x_1 = x_2$.
:::

## The horizontal line test

On the graph, an output $c$ is a height. The inputs with the output $c$ are the first coordinates of the points where the graph meets the horizontal line $y = c$. This gives a test with a ruler.

::: theorem thm:finv-horizontal-line (The horizontal line test)
A function $f$ is one-to-one exactly when every horizontal line meets the graph of $f$ at most once.
:::

::: proof
Let $f$ be one-to-one, and let the line $y = c$ meet the graph at the points $(x_1, c)$ and $(x_2, c)$. Then $f(x_1) = c = f(x_2)$, so $x_1 = x_2$, and the two points are the same.

Conversely, let every horizontal line meet the graph at most once, and let $f(x_1) = f(x_2) = c$. The points $(x_1, c)$ and $(x_2, c)$ lie on the graph and on the line $y = c$. So they are the same point, and $x_1 = x_2$.
:::

The vertical line test of @thm:dom-vertical-line decides whether a curve is the graph of a function. The horizontal line test decides whether a function is one-to-one. @fig:finv-hline shows both cases. Every horizontal line meets the graph of $y = x^3$ exactly once. The line $y = 4$ meets the parabola $y = x^2$ twice, at $x = -2$ and $x = 2$.

::: figure fig:finv-hline {fig=s17-finv-hline width=1}
(a) Each horizontal line meets the graph of $y = x^3$ once, so the cube is one-to-one. (b) The line $y = 4$ meets the graph of $y = x^2$ at $(-2, 4)$ and $(2, 4)$, so the square is not one-to-one.
:::

## Increasing and decreasing functions

A graph that rises all the time from left to right passes the horizontal line test: after it reaches a height, it climbs above that height and never comes back. We make this precise.

::: definition def:finv-monotone (Increasing and decreasing)
Let $I$ be a set of numbers in the domain of $f$. The function $f$ is increasing on $I$ when for all $x_1$ and $x_2$ in $I$, $x_1 < x_2$ implies $f(x_1) < f(x_2)$. It is decreasing on $I$ when $x_1 < x_2$ implies $f(x_1) > f(x_2)$.
:::

An **increasing function** is one that is increasing on its whole domain, and a **decreasing function** is one that is decreasing on its whole domain. For example, $2x + 3$ is increasing, and $-x + 5$ is decreasing. A linear function $mx + b$ is increasing when $m > 0$, decreasing when $m < 0$, and neither when $m = 0$.

::: proposition prop:finv-square-increasing (The square on each side of 0)
The function $x \mapsto x^2$ is increasing on $[0, \infty)$ and decreasing on $(-\infty, 0]$.
:::

::: proof
Let $0 \le x_1 < x_2$. Then $x_2^2 - x_1^2 = (x_2 - x_1)(x_2 + x_1)$. The first factor is positive, and the second is positive since $x_2 > 0$. So $x_1^2 < x_2^2$.

Let $x_1 < x_2 \le 0$. Then $-x_1 > -x_2 \ge 0$, and the first part gives $(-x_2)^2 < (-x_1)^2$, that is, $x_2^2 < x_1^2$.
:::

::: proposition prop:finv-monotone (Increasing functions are one-to-one)
A function that is increasing on its domain is one-to-one. A function that is decreasing on its domain is one-to-one.
:::

::: proof
Let $f$ be increasing, and let $x_1 \ne x_2$ be in its domain. One of them is smaller. If $x_1 < x_2$, then $f(x_1) < f(x_2)$. If $x_2 < x_1$, then $f(x_2) < f(x_1)$. In both cases $f(x_1) \ne f(x_2)$. The proof for decreasing functions is the same with the inequalities between the values reversed.
:::

::: example ex:finv-sum-increasing (A sum of increasing functions)
Show that $f(x) = x^3 + x$ is one-to-one.

Let $x_1 < x_2$. As in the proof of @prop:finv-cube, $x_2^3 - x_1^3 = (x_2 - x_1)(x_1^2 + x_1 x_2 + x_2^2)$. The first factor is positive. The second factor is positive too, since it is 0 only when $x_1 = x_2 = 0$. So $x_1^3 < x_2^3$, and the cube is increasing. Also $x_1 < x_2$. Add the two inequalities: $x_1^3 + x_1 < x_2^3 + x_2$. So $f$ is increasing, and by @prop:finv-monotone it is one-to-one.
:::

::: pitfall pit:finv-monotone-converse (One-to-one but not increasing)
The converse of @prop:finv-monotone is false. The function $h(x) = \frac1x$ with $x \ne 0$ is one-to-one, by the same argument as in @ex:finv-test. It is decreasing on $(-\infty, 0)$ and on $(0, \infty)$. But it is not decreasing on its whole domain: $-1 < 1$ and $h(-1) = -1 < 1 = h(1)$. It is not increasing either, since $1 < 2$ and $h(1) > h(2)$.
:::

::: check chk:finv-one-to-one
1. Which of these functions are one-to-one? Give a proof or two inputs with the same output: $5 - 3x$, $x^2 - 2x$, $\frac{2}{x + 4}$ and $|x - 1|$.
2. Use the horizontal line test to explain why a parabola $y = ax^2 + bx + c$ with $a \ne 0$ is never one-to-one on $\mathbb{R}$.
3. Show that $f(x) = (x - 2)^2$ is increasing on $[2, \infty)$.
:::
