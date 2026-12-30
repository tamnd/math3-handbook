---
title: "Finding the range"
---

The domain asks which inputs a function accepts. The range asks which outputs it gives. The domain usually comes from the formula at once. The range takes more work, because we must decide for each number $y$ whether some input gives it. In this section we find ranges with algebra, and we prove that our answers are complete.

## The range as a set of solvable equations

By @def:dom-range, a number $y$ is in the range of $f$ when $f(x) = y$ for at least one $x$ in the domain. So the range is the set of the numbers $y$ for which the equation $f(x) = y$ has a solution in the domain.

This gives a method with two parts.

1. Show that every value $f(x)$ lies in a set $R$. This is a statement about all inputs.
2. Show that every $y$ in $R$ is a value: solve $f(x) = y$, and check that the solution lies in the domain.

Then the range is exactly $R$. Part 1 by itself gives only "the range is a part of $R$". Part 2 by itself gives only "$R$ is a part of the range". A complete answer needs both.

::: example ex:dom-range-interval
Find the range of $f(x) = 2x + 3$ with the domain $[0, 4]$.

Part 1. Let $0 \le x \le 4$. Then $0 \le 2x \le 8$ and $3 \le 2x + 3 \le 11$. So every value lies in $[3, 11]$.

Part 2. Let $3 \le y \le 11$. The equation $2x + 3 = y$ has the solution $x = \frac{y - 3}{2}$. From $0 \le y - 3 \le 8$ we get $0 \le x \le 4$, so $x$ is in the domain.

The range is $[3, 11]$.
:::

::: example ex:dom-range-square
Find the range of $f(x) = x^2$ on $\mathbb{R}$.

Part 1. A square is never negative, so every value lies in $[0, \infty)$. Part 2. Let $y \ge 0$. Then $x = \sqrt{y}$ is a real number, and $f(\sqrt{y}) = y$. So the range is $[0, \infty)$.
:::

## Ranges of quadratic functions

For a quadratic function, the vertex form of S15, Chapter 9 gives the range (@def:par-vertex-form).

::: proposition prop:dom-quadratic-range (The range of a quadratic function)
Let $f(x) = a(x - p)^2 + q$ with $a \ne 0$, on the domain $\mathbb{R}$. If $a > 0$, the range of $f$ is $[q, \infty)$. If $a < 0$, the range is $(-\infty, q]$.
:::

::: proof
Let $a > 0$. Part 1: $(x - p)^2 \ge 0$, so $a(x - p)^2 \ge 0$ and $f(x) \ge q$. Part 2: let $y \ge q$. Then $\frac{y - q}{a} \ge 0$, and $x = p + \sqrt{\frac{y - q}{a}}$ is a real number with
$$ f(x) = a \cdot \frac{y - q}{a} + q = y. $$
So the range is $[q, \infty)$. For $a < 0$ the same steps hold with the inequalities reversed: $a(x - p)^2 \le 0$, so $f(x) \le q$, and for $y \le q$ the number $\frac{y - q}{a}$ is again at least 0.
:::

::: example ex:dom-range-vertex
The function $f(x) = x^2 - 4x + 5$ on $\mathbb{R}$ has the vertex form $(x - 2)^2 + 1$. By @prop:dom-quadratic-range its range is $[1, \infty)$. The lowest value 1 occurs at $x = 2$.
:::

On a smaller domain the range can be smaller, and the vertex matters again.

::: example ex:dom-range-on-interval
Find the range of $f(x) = (x - 2)^2 + 1$ with the domain $[0, 5]$ (@fig:dom-range, panel (a)).

Part 1. For $0 \le x \le 5$ we have $-2 \le x - 2 \le 3$, so $0 \le (x - 2)^2 \le 9$. For the upper bound: if $x - 2 \ge 0$ then $(x - 2)^2 \le 3^2$, and if $x - 2 < 0$ then $(x - 2)^2 = (2 - x)^2 \le 2^2$. So $1 \le f(x) \le 10$.

Part 2. Let $1 \le y \le 10$. Then $x = 2 + \sqrt{y - 1}$ satisfies $f(x) = y$, and $2 \le x \le 2 + 3 = 5$. So $x$ is in the domain. The range is $[1, 10]$.
:::

::: figure fig:dom-range {fig=s17-dom-range width=1}
The range as the shadow of the graph on the $y$-axis. (a) $f(x) = (x - 2)^2 + 1$ on $[0, 5]$: the values at the ends are 5 and 10, but the range is $[1, 10]$, because of the vertex $(2, 1)$. (b) $f(x) = \frac{x}{x^2 + 1}$ on $\mathbb{R}$: the graph stays between the dashed lines $y = -\frac12$ and $y = \frac12$, and it touches them at $x = -1$ and $x = 1$.
:::

::: pitfall pit:dom-range-ends (The ends are not enough)
For a domain $[a, b]$, the range is not always the interval from $f(a)$ to $f(b)$. In @ex:dom-range-on-interval, $f(0) = 5$ and $f(5) = 10$, but the range $[1, 10]$ also contains the values from 1 to 5. Look inside the interval too: for a parabola, look at the vertex.
:::

## Solving for the input

For many rules, Part 2 is the main work. We solve $f(x) = y$ for $x$ and see for which $y$ a solution exists.

::: example ex:dom-range-fraction
Find the range of $f(x) = \frac{x + 1}{x - 2}$ on its natural domain, all real $x \ne 2$.

Let $y$ be a number, and solve $\frac{x + 1}{x - 2} = y$ for $x \ne 2$. Multiply by $x - 2$:
$$ x + 1 = yx - 2y, \qquad x - yx = -2y - 1, \qquad x(1 - y) = -(2y + 1). $$
If $y = 1$, the last equation reads $0 = -3$. It has no solution, so 1 is not in the range. If $y \ne 1$, then $x = \frac{2y + 1}{y - 1}$. Is this $x$ in the domain? Suppose $\frac{2y + 1}{y - 1} = 2$. Then $2y + 1 = 2y - 2$, so $1 = -2$, which is false. So $x \ne 2$, and $f(x) = y$. The range is the set of all real numbers except 1, that is, $(-\infty, 1) \cup (1, \infty)$.
:::

The value 1 that is missing has a meaning in the graph. For large $x$ the fraction $\frac{x + 1}{x - 2}$ comes close to 1, but it never equals 1. Chapter 11 calls the line $y = 1$ a horizontal asymptote.

The next example uses the discriminant of S15, Chapter 8 (@thm:qf-discriminant) to decide when the equation has a solution.

::: proposition prop:dom-range-discriminant (A range from the discriminant)
The range of $f(x) = \frac{x}{x^2 + 1}$ on $\mathbb{R}$ is $\left[-\frac12, \frac12\right]$. The value $\frac12$ occurs only at $x = 1$, and $-\frac12$ only at $x = -1$.
:::

::: proof
The denominator is never 0, so the domain is $\mathbb{R}$. Let $y$ be a number. The equation $\frac{x}{x^2 + 1} = y$ is the same as $x = y(x^2 + 1)$, that is,
$$ yx^2 - x + y = 0. $$
If $y = 0$, this gives $x = 0$, so 0 is in the range. If $y \ne 0$, it is a quadratic equation with the discriminant $D = 1 - 4y^2$. It has a real solution exactly when $D \ge 0$, that is, when $4y^2 - 1 \le 0$. Now $4y^2 - 1 = 4\left(y + \frac12\right)\left(y - \frac12\right)$, and @prop:dom-two-factors shows that this is at most 0 exactly when $-\frac12 \le y \le \frac12$. So the range is $\left[-\frac12, \frac12\right]$.

For $y = \frac12$ we have $D = 0$, and the equation $\frac12 x^2 - x + \frac12 = 0$, or $(x - 1)^2 = 0$, has the one solution $x = 1$. In the same way $y = -\frac12$ gives only $x = -1$.
:::

So $\frac12$ is the largest value of $\frac{x}{x^2 + 1}$, and $-\frac12$ is the smallest. Panel (b) of @fig:dom-range shows them. The method proves the largest value without a graph and without calculus.

::: example ex:dom-range-root
Find the range of $g(x) = \sqrt{3 - x}$ on its natural domain $(-\infty, 3]$.

Part 1. A square root is never negative, so $g(x) \ge 0$. Part 2. Let $y \ge 0$. Solve $\sqrt{3 - x} = y$: square both sides to get $3 - x = y^2$, so $x = 3 - y^2$. Then $x \le 3$, and $g(x) = \sqrt{y^2} = y$, because $y \ge 0$. The range is $[0, \infty)$.
:::

In Part 2 we squared an equation. Squaring can add false solutions (S15, Chapter 6), so we checked $g(x) = y$ at the end. The check used $y \ge 0$.

::: check chk:dom-range
1. Find the range of $f(x) = 5 - 3x$ with the domain $[-1, 2]$.
2. Find the range of $f(x) = -2(x + 1)^2 + 7$ on $\mathbb{R}$, and of $f(x) = x^2 + 6x$ on $\mathbb{R}$.
3. Find the range of $f(x) = x^2$ with the domain $[-1, 3]$.
4. Find the range of $f(x) = \frac{2x}{x + 3}$ on its natural domain.
:::
