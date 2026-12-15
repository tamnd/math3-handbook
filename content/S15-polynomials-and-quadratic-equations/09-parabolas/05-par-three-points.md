---
title: A parabola through three points
---

Two points fix a line. How many points fix a parabola? A parabola $y = ax^2 + bx + c$ has three numbers $a$, $b$, $c$, so we expect three points. In this section we prove that three points fix it, and we find the equation of the fountain.

## Three equations

::: example ex:par-three-points
Find the parabola $y = ax^2 + bx + c$ through $(0, 3)$, $(1, 0)$ and $(2, -1)$ (@fig:par-three-points).

Put each point into the equation:
$$ c = 3, \qquad a + b + c = 0, \qquad 4a + 2b + c = -1. $$
With $c = 3$ the other two equations are $a + b = -3$ and $4a + 2b = -4$, that is, $2a + b = -2$. Subtract: $a = 1$. Then $b = -4$. So the parabola is $y = x^2 - 4x + 3$. Check: at $x = 2$ the value is $4 - 8 + 3 = -1$.
:::

::: figure fig:par-three-points {fig=s15-par-three-points width=1}
(a) The three points $(0, 3)$, $(1, 0)$, $(2, -1)$ and the parabola $y = x^2 - 4x + 3$ through them. (b) The same parabola as the line through the first two points plus a correction $a(x - 0)(x - 1)$, which is 0 at both of these points.
:::

The point $(0, 3)$ gave $c$ at once. When one of the points is on the $y$-axis, start with it.

## Exactly one parabola

Does every set of three points have a parabola through it? Not every set. Two points with the same $x$ are on a vertical line, and the graph of a function has only one point above each $x$. Three points on one line have the line through them, and no parabola. The next proposition says that these are the only obstacles.

::: proposition prop:par-three-points (Three points)
Let $(x_1, y_1)$, $(x_2, y_2)$, $(x_3, y_3)$ be three points with different $x$-coordinates.

1. There is exactly one function $f(x) = ax^2 + bx + c$, with $a$ possibly 0, whose graph goes through the three points.
2. For this function $a \ne 0$, exactly when the three points are not on one line.
:::

::: proof
*Existence.* Let $m = \frac{y_2 - y_1}{x_2 - x_1}$ be the slope of the line through the first two points. For a number $A$, let
$$ f(x) = y_1 + m(x - x_1) + A(x - x_1)(x - x_2). $$
Then $f(x_1) = y_1$, and $f(x_2) = y_1 + m(x_2 - x_1) = y_2$, for each $A$. We want $f(x_3) = y_3$, that is,
$$ A(x_3 - x_1)(x_3 - x_2) = y_3 - y_1 - m(x_3 - x_1). $$
The factor $(x_3 - x_1)(x_3 - x_2)$ is not 0, so there is one such $A$. When we expand $f$, the coefficient of $x^2$ is $A$.

*Uniqueness.* Suppose that $f$ and $g$ both have the form $ax^2 + bx + c$ and both graphs go through the three points. Let $d(x) = f(x) - g(x) = px^2 + qx + r$. Then $d$ has the three different roots $x_1$, $x_2$, $x_3$. If $p \ne 0$, this is not possible by @prop:zp-at-most-two. So $p = 0$. If $q \ne 0$, the linear equation $qx + r = 0$ has only one root, $-\frac{r}{q}$. So $q = 0$. Then $d(x) = r$, and $d(x_1) = 0$ gives $r = 0$. So $d$ is the zero polynomial, and $f = g$.

*Part 2.* In the existence proof $a = A$. Also $A = 0$ exactly when $y_3 = y_1 + m(x_3 - x_1)$, that is, when the third point is on the line through the first two.
:::

The formula in the proof is a recipe. It starts with the line through two points, and it adds a correction that does not move these two points. Panel (b) of @fig:par-three-points shows this for @ex:par-three-points: the line is $y = 3 - 3x$, and the correction is $x(x - 1)$. The sum is $3 - 3x + x^2 - x = x^2 - 4x + 3$.

::: pitfall pit:par-two-points
Two points do not fix a parabola. The parabolas $y = x^2$ and $y = 2x^2 - x$ both go through $(0, 0)$ and $(1, 1)$. You need a third point, or another fact such as the vertex.
:::

## The fountain

Now we return to the drop of water from the start of the chapter. We use three points of the table: $(0, 0.5)$, $(0.4, 1.3)$ and $(0.8, 0.5)$.

::: example ex:par-fountain
The heights at $t = 0$ and $t = 0.8$ are equal. By @prop:par-equal-values the axis is $t = 0.4$, so the vertex is $(0.4, 1.3)$. By @prop:par-vertex-form,
$$ h = a(t - 0.4)^2 + 1.3. $$
At $t = 0$: $0.16a + 1.3 = 0.5$, so $a = -5$. Thus $h = -5(t - 0.4)^2 + 1.3$. Expand: $h = -5t^2 + 4t - 0.8 + 1.3 = 0.5 + 4t - 5t^2$. This is the curve of the chapter opening, and it goes through all nine points of the table.

The drop reaches the pool when $h = 0$:
$$ 5(t - 0.4)^2 = 1.3, \qquad (t - 0.4)^2 = 0.26, \qquad t = 0.4 \pm \sqrt{0.26}. $$
The time must be positive, so $t = 0.4 + \sqrt{0.26} = \frac{4 + \sqrt{26}}{10} \approx 0.91$ s.
:::

The number $-5$ is not an accident. It is half of the acceleration $9.8\ \text{m}/\text{s}^2$ of a falling body, rounded. A body that moves up or down, with no force on it except its weight, has a height of the form $h = h_0 + vt - 4.9t^2$. Galileo found the parabola as the path of a thrown body [@galilei1914]. The notes tell more.

::: pitfall pit:par-negative-time
The equation $h = 0$ also has the root $t = 0.4 - \sqrt{0.26} \approx -0.11$. This root is not a time of the motion: the drop leaves the nozzle at $t = 0$. A model is true only for the times where it describes the motion.
:::

::: check chk:par-three-points
1. Find the parabola $y = ax^2 + bx + c$ through $(0, 1)$, $(1, 2)$ and $(-1, 6)$.
2. Is there a parabola through $(0, 1)$, $(1, 3)$ and $(2, 5)$? Why?
3. A parabola has its vertex at $(2, 5)$ and goes through $(0, 1)$. Find its equation.
4. A ball is thrown up. Its height is $h = 1.5 + 10t - 5t^2$ metres. Find the largest height and the time when the ball reaches the ground.
:::
