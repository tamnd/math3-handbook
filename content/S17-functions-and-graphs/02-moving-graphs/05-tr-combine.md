---
title: "Several moves together"
---

The graph of $y = -2(x + 1)^2 + 3$ is a parabola. We can find its vertex by S15, but we can also see the whole graph at once. It is the parabola $y = x^2$ after four moves: a shift, a stretch, a mirror and a second shift. In this section we prove one theorem that covers all such combinations, and we learn the order of the moves.

## One theorem for all moves

All the moves of this chapter change a point $(p, q)$ by a rule of the form $x \mapsto$ (number) $\cdot\, x +$ (number) on each coordinate. The next theorem puts them together.

::: theorem thm:tr-combined (Combined moves)
Let $f$ be a function, let $a \ne 0$, $b \ne 0$, $h$ and $k$ be numbers, and let
$$ g(x) = a f\big(b(x - h)\big) + k $$
for every $x$ with $b(x - h)$ in the domain of $f$. Then a point $(p, q)$ lies on the graph of $f$ exactly when the point
$$ \left(\frac{p}{b} + h, \ aq + k\right) $$
lies on the graph of $g$.
:::

::: proof
Let $(p, q)$ be on the graph of $f$, so $p$ is in the domain of $f$ and $q = f(p)$. Put $x = \frac{p}{b} + h$. Then $b(x - h) = b \cdot \frac{p}{b} = p$, which is in the domain of $f$. So $x$ is in the domain of $g$, and $g(x) = a f(p) + k = aq + k$.

Now let $(c, r)$ be on the graph of $g$. Put $p = b(c - h)$. Then $p$ is in the domain of $f$. Put $q = f(p)$. Then $r = g(c) = a f(p) + k = aq + k$, and $\frac{p}{b} + h = (c - h) + h = c$. So $(c, r)$ is the point $\left(\frac{p}{b} + h, aq + k\right)$ for a point $(p, q)$ of the graph of $f$.
:::

The four earlier theorems are special cases. The vertical shift has $a = b = 1$ and $h = 0$. The horizontal shift has $a = b = 1$ and $k = 0$. The stretches have $h = k = 0$, and the mirrors have $a = -1$ or $b = -1$.

## The order of the moves

The theorem also gives the order. The new first coordinate $\frac{p}{b} + h$ comes from $p$ in two steps: first divide by $b$, then add $h$. The new second coordinate $aq + k$ comes from $q$ in two steps: first multiply by $a$, then add $k$. So in each direction the stretch, with its mirror when the factor is negative, comes before the shift. The horizontal moves and the vertical moves act on different coordinates, so they do not disturb each other.

::: example ex:tr-parabola-steps
Draw $y = -2(x + 1)^2 + 3$. Here $f(x) = x^2$, $a = -2$, $b = 1$, $h = -1$ and $k = 3$. The point $(p, q)$ goes to $(p - 1, -2q + 3)$. @fig:tr-steps shows the steps.

(a) Move the parabola 1 to the left: $y = (x + 1)^2$. The vertex goes to $(-1, 0)$.

(b) Pull it to twice the height: $y = 2(x + 1)^2$.

(c) Reflect it in the $x$-axis: $y = -2(x + 1)^2$.

(d) Move it 3 up: $y = -2(x + 1)^2 + 3$. The vertex is $(-1, 3)$.

The points $(0, 0)$, $(1, 1)$ and $(-1, 1)$ go to $(-1, 3)$, $(0, 1)$ and $(-2, 1)$. The parabola opens downwards, and its range is $(-\infty, 3]$.
:::

::: figure fig:tr-steps {fig=s17-tr-steps width=1}
From $y = x^2$ to $y = -2(x + 1)^2 + 3$ in four steps. In each panel the dashed curve is the result of the step. (a) 1 to the left. (b) Stretch by 2. (c) Mirror in the $x$-axis. (d) 3 up.
:::

## The input must have the form b(x - h)

To read $h$ from a formula, write the input of $f$ as $b(x - h)$. Take out the factor $b$ first.

::: example ex:tr-root-steps
Draw $y = \sqrt{4 - 2x}$, and find its domain. Write $4 - 2x = -2(x - 2)$. So $f(x) = \sqrt x$, $a = 1$, $b = -2$, $h = 2$ and $k = 0$. The point $(p, q)$ goes to $\left(-\frac{p}{2} + 2, q\right)$. @fig:tr-root shows the steps.

(a) Squeeze the graph of $\sqrt x$ to half its width: $y = \sqrt{2x}$.

(b) Reflect it in the $y$-axis: $y = \sqrt{-2x}$.

(c) Move it 2 to the right: $y = \sqrt{-2(x - 2)} = \sqrt{4 - 2x}$.

The end point $(0, 0)$ goes to $(2, 0)$. The point $(4, 2)$ goes to $(0, 2)$, and indeed $\sqrt{4 - 0} = 2$. The domain of $\sqrt x$ is $p \ge 0$, so the domain of $g$ is the set of the numbers $2 - \frac{p}{2}$ with $p \ge 0$, that is, $(-\infty, 2]$. This agrees with the condition $4 - 2x \ge 0$. The range is $[0, \infty)$.
:::

::: figure fig:tr-root {fig=s17-tr-root width=1}
From $y = \sqrt x$ to $y = \sqrt{4 - 2x}$ in three steps. In each panel the dashed curve is the result of the step. (a) Squeeze to half the width. (b) Mirror in the $y$-axis. (c) 2 to the right. The end point moves from $(0, 0)$ to $(2, 0)$.
:::

::: pitfall pit:tr-factor-first (Take out the factor first)
The graph of $f(2x - 6)$ is not the graph of $f(2x)$ moved 6 to the right. Write $2x - 6 = 2(x - 3)$. So $h = 3$, and the graph is the graph of $f(2x)$ moved 3 to the right. For $f(x) = x^2$, the vertex of $(2x - 6)^2$ is at $x = 3$, where $2x - 6 = 0$.
:::

::: pitfall pit:tr-order (Moves of the input in the wrong order)
Moves of the input do not always give the same result in another order. Mirror the graph of $\sqrt x$ in the $y$-axis, and then move it 2 to the right. The mirror replaces $x$ by $-x$ and gives $\sqrt{-x}$. The shift replaces $x$ by $x - 2$ and gives $\sqrt{-(x - 2)} = \sqrt{2 - x}$, with the domain $(-\infty, 2]$. In the other order we get $\sqrt{x - 2}$ and then $\sqrt{-x - 2}$, with the domain $(-\infty, -2]$. Each move replaces $x$ in the current formula, and it does not change the other parts.
:::

## Every parabola is one parabola

The theorem shows that all parabolas have one shape, at different scales.

::: proposition prop:tr-all-parabolas (One shape for all parabolas)
Let $a \ne 0$. The graph of $y = ax^2 + bx + c$ is the image of the graph of $y = x^2$ under a vertical stretch by the factor $|a|$, a mirror in the $x$-axis when $a < 0$, and two shifts.
:::

::: proof
By the completion of the square in S15, $ax^2 + bx + c = a(x - h)^2 + k$ with $h = -\frac{b}{2a}$ and $k = c - \frac{b^2}{4a}$. Apply @thm:tr-combined with $f(x) = x^2$, the factor $a$, the factor 1 on the input, and the shifts $h$ and $k$. A factor $a < 0$ is the stretch by $|a|$ and the mirror in the $x$-axis.
:::

::: example ex:tr-fraction-moved
In @ex:dom-range-fraction we found that $\frac{x + 1}{x - 2}$ never takes the value 1. Now we see why. Write $x + 1 = (x - 2) + 3$. Then
$$ \frac{x + 1}{x - 2} = 1 + \frac{3}{x - 2}. $$
This is $a f(x - h) + k$ for $f(x) = \frac1x$, $a = 3$, $h = 2$ and $k = 1$. The function $\frac1x$ never takes the value 0, so $\frac{3}{x - 2}$ never takes 0, and the sum never takes 1. The graph is the graph of $\frac1x$ pulled to three times its height, moved 2 to the right and moved 1 up.
:::

::: check chk:tr-combine
1. The point $(2, 4)$ lies on the graph of $f$. Which point lies on the graph of $y = 3f(x - 1) - 2$, and which on the graph of $y = -f(2x) + 1$?
2. Describe the graph of $y = \frac12 (x - 4)^2 - 1$ as moves of the graph of $y = x^2$. Give the vertex and the range.
3. Find $h$ for the graph of $y = \sqrt{3x + 6}$, written as $\sqrt{3(x - h)}$. Find the domain.
4. The graph of $y = x^2$ is moved 2 to the left, then reflected in the $y$-axis. Write the formula. Is it the same as the formula for the other order?
:::
