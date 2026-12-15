---
title: "Sketching a polynomial"
---

We now put the facts of the first three sections together. A sketch is not an exact drawing. It shows the right roots, the right behaviour at each root, the right signs and the right ends. With a few computed values it is a faithful picture of the function.

## A method in six steps

To sketch the graph of a polynomial $p$:

1. Factor $p$ as far as you can: use common factors, the factor theorem and the rational root theorem (@thm:rrt-rational-root).
2. List the real roots with their multiplicities.
3. Compute the $y$-intercept $p(0)$.
4. Find the end behaviour from the leading term (@thm:pgr-ends).
5. Make a sign chart (@thm:pgr-sign-between).
6. Compute a few more values, for example one in each interval between roots. Then draw a smooth curve through the points that agrees with the signs, crosses at the roots of odd multiplicity and touches at those of even multiplicity.

A polynomial graph has no jumps and no corners. It is one smooth curve from the left end to the right end. These facts come from N1. We use them for the drawing, but all the statements we prove come from the algebra.

::: example ex:pgr-sketch-cubic (A cubic with a double root)
Sketch the graph of $p(x) = x^3 - 3x + 2$.

1. The candidates for rational roots are $\pm 1$ and $\pm 2$. Here $p(1) = 0$. Synthetic division gives $p(x) = (x - 1)(x^2 + x - 2) = (x - 1)^2 (x + 2)$.
2. The roots are 1, double, and $-2$, simple.
3. $p(0) = 2$.
4. The leading term is $x^3$: down at the left, up at the right.
5. Signs: $+$ on $(1, \infty)$, $+$ on $(-2, 1)$, $-$ on $(-\infty, -2)$.
6. $p(-1) = -1 + 3 + 2 = 4$, $p(2) = 4$ and $p(-3) = -16$.

The graph comes up from the bottom left, crosses the axis at $-2$, rises to a top, falls to touch the axis at 1, and rises again. @fig:pgr-cubic shows it.
:::

::: figure fig:pgr-cubic {fig=s17-pgr-cubic width=0.6}
The graph of $y = x^3 - 3x + 2 = (x - 1)^2 (x + 2)$. It crosses the $x$-axis at $-2$, touches it at 1, and has a top at $(-1, 4)$. The dotted line $y = 4$ touches the graph at $(-1, 4)$ and meets it again at $(2, 4)$.
:::

## Tops and bottoms from double roots

Where exactly is the top of the cubic in @ex:pgr-sketch-cubic? The value at $-1$ is 4. Look at the horizontal line $y = 4$:
$$ p(x) - 4 = x^3 - 3x - 2 = (x + 1)^2 (x - 2). $$
The number $-1$ is a double root of $p(x) - 4$. For $x < 2$ the factor $x - 2$ is negative and $(x + 1)^2 \ge 0$, so $p(x) - 4 \le 0$. So $p(x) \le 4$ for all $x < 2$, with equality only at $x = -1$. The point $(-1, 4)$ is the highest point of the graph on the left of $x = 2$. The line $y = 4$ touches the graph there, as in @fig:pgr-cubic.

::: proposition prop:pgr-level-touch (A double root of p minus c)
Let $c$ be a number, and let $a$ be a root of $p(x) - c$ of even multiplicity. Then near $a$ the graph of $p$ lies on one side of the line $y = c$ and touches it at $(a, c)$. If the multiplicity is odd, the graph crosses the line $y = c$ at $(a, c)$.
:::

::: proof
Apply @thm:pgr-cross-touch to the polynomial $p(x) - c$. Its values are positive where the graph of $p$ is above the line $y = c$, and negative where it is below.
:::

So a top or a bottom shows up as a double root of $p(x) - c$, where $c$ is the value at the top or the bottom. To find $c$ in general we need the derivative of N1. But when a good guess for $c$ comes from the graph, the algebra can confirm it, as above.

## Even and odd polynomials

Symmetry halves the work. An even polynomial has a graph symmetric about the $y$-axis, and an odd polynomial has a graph symmetric about the origin (@prop:eo-polynomial).

::: example ex:pgr-sketch-quartic (An even quartic)
Sketch the graph of $p(x) = x^4 - 5x^2 + 4$.

The polynomial is even. Put $u = x^2$: $u^2 - 5u + 4 = (u - 1)(u - 4)$. So
$$ p(x) = (x^2 - 1)(x^2 - 4) = (x + 2)(x + 1)(x - 1)(x - 2). $$
There are four simple roots, $\pm 1$ and $\pm 2$. The intercept is $p(0) = 4$. The leading term $x^4$ sends both ends up. Signs from the right: $+$ on $(2, \infty)$, $-$ on $(1, 2)$, $+$ on $(-1, 1)$, $-$ on $(-2, -1)$, $+$ on $(-\infty, -2)$.

For the bottoms, complete the square in $u$: $p = \left(x^2 - \frac52\right)^2 - \frac94$. So $p(x) \ge -\frac94$, with equality exactly when $x^2 = \frac52$, that is, $x = \pm \sqrt{2.5} \approx \pm 1.58$. The graph in @fig:pgr-quartic has the shape of a W.
:::

::: figure fig:pgr-quartic {fig=s17-pgr-quartic width=0.6}
The graph of $y = x^4 - 5x^2 + 4$, symmetric about the $y$-axis. It crosses the $x$-axis at $\pm 1$ and $\pm 2$, has the intercept $(0, 4)$, and has its lowest points at $x = \pm\sqrt{2.5}$, where $y = -\frac94$.
:::

::: example ex:pgr-sketch-negative (A negative leading coefficient)
Sketch the graph of $p(x) = -x^3 + 3x^2 - 4$.

The candidates are $\pm 1$, $\pm 2$ and $\pm 4$. Here $p(-1) = 1 + 3 - 4 = 0$. Division by $x + 1$ gives $p(x) = (x + 1)(-x^2 + 4x - 4) = -(x + 1)(x - 2)^2$. The roots are $-1$, simple, and 2, double. The intercept is $-4$. The leading term $-x^3$ gives: up at the left, down at the right. Signs: $-$ on $(2, \infty)$, $-$ on $(-1, 2)$, $+$ on $(-\infty, -1)$. The graph crosses at $-1$, goes down below the axis, comes back up to touch the axis at 2 from below, and goes down again. Since 2 is a double root of $p(x) - 0$, the point $(2, 0)$ is a top by @prop:pgr-level-touch.
:::

## How many turns?

A horizontal line meets the graph of a polynomial of degree $n$ at most $n$ times (@cor:rft-horizontal). This limits the wiggles. A cubic cannot look like a W: a W crosses some horizontal line four times. In N1 the derivative shows that the graph of degree $n$ has at most $n - 1$ turns. For a sketch, the bound on the meeting points is enough to rule out most wrong pictures.

::: pitfall pit:pgr-midpoint (The top is not halfway)
It is tempting to put a top or a bottom halfway between two roots. For $x^3 - 3x + 2$ the roots are $-2$ and 1, and the halfway point is $-0.5$. But $p(-0.5) = 3.375$, while the top is $p(-1) = 4$. Use computed values, or the method of double roots, not the halfway point. For a quadratic the halfway point is correct, because of the symmetry of the parabola. For higher degrees it is usually wrong.
:::

::: check chk:pgr-sketch
1. Sketch the graph of $x^3 - x^2 - 4x + 4$. Factor it first.
2. Sketch the graph of $x^2 (x - 3)$, and show that $(2, -4)$ is the lowest point of the graph for $x > 0$. Hint: factor $x^2 (x - 3) + 4$.
3. Explain why the graph of a polynomial of degree 4 cannot cross the $x$-axis exactly three times and have a fourth root where it touches the axis.
:::
