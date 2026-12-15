---
title: "Substitution"
---

In S14 you solved systems such as $y = 2x + 1$ and $x + y = 7$. Each equation was linear, and its graph was a line. Now we keep one linear equation and let the other equation be quadratic.

## Systems with one quadratic equation

::: definition def:sys-linear-quadratic (Linear-quadratic system)
A **linear-quadratic system** is a system of two equations in the unknowns $x$ and $y$, where one equation is linear and the other is quadratic. A solution of the system is a pair $(x, y)$ that satisfies both equations.
:::

Here a linear equation has the form $px + qy = r$ with $p$ and $q$ not both 0. A quadratic equation in $x$ and $y$ contains terms such as $x^2$, $xy$ or $y^2$, and no terms of a higher degree. Examples are $y = x^2 - 3$, $xy = 8$ and $x^2 + y^2 = 13$.

Each solution $(x, y)$ is a point of the plane. A point is a solution exactly when it is on both graphs. So a system $y = mx + n$, $y = ax^2 + bx + c$ asks for the common points of a line and a parabola.

## The method

The method is the method of substitution of S14, Chapter 7.

1. From the linear equation, write one unknown with the other, for example $y = mx + n$.
2. Put this expression into the quadratic equation. The result is an equation in one unknown, of degree at most 2.
3. Solve this equation.
4. For each root, compute the other unknown from the linear equation of step 1.
5. Check each pair in both equations of the system.

Step 2 is correct in both directions. Suppose that $(x, y)$ satisfies the system. Then $y = mx + n$, so the equation of step 2 holds for $x$. Conversely, suppose that $x$ satisfies the equation of step 2, and let $y = mx + n$. Then the pair $(x, y)$ satisfies the linear equation, and the quadratic equation holds because it is the equation of step 2. So the solutions of the system are exactly the pairs of step 4. The check of step 5 finds errors of calculation; it does not remove solutions.

::: example ex:sys-first
Solve the system $y = x^2$, $y = x + 2$.

Put $y = x + 2$ into the first equation: $x + 2 = x^2$, that is, $x^2 - x - 2 = 0$. This factors as $(x - 2)(x + 1) = 0$, so $x = 2$ or $x = -1$. From $y = x + 2$ we get $y = 4$ and $y = 1$. The solutions are $(2, 4)$ and $(-1, 1)$.

Check: $4 = 2^2$ and $4 = 2 + 2$; $1 = (-1)^2$ and $1 = -1 + 2$. @fig:sys-substitution shows the two common points of the line and the parabola.
:::

::: figure fig:sys-substitution {fig=s15-sys-substitution width=0.8}
The parabola $y = x^2$ and the line $y = x + 2$ meet at $(-1, 1)$ and $(2, 4)$. The roots $-1$ and $2$ of $x^2 - x - 2 = 0$ are the $x$-coordinates of the common points.
:::

The roots of the equation in step 3 are the $x$-coordinates of the common points. The expression $x^2 - x - 2$ is the difference $x^2 - (x + 2)$, the height of the parabola above the line. It is positive where the parabola is above the line, negative where it is below, and 0 at the common points.

::: example ex:sys-circle
Solve the system $x - y = 1$, $x^2 + y^2 = 13$.

From the first equation, $y = x - 1$. Then
$$ x^2 + (x - 1)^2 = 13, \qquad 2x^2 - 2x + 1 = 13, \qquad x^2 - x - 6 = 0. $$
So $(x - 3)(x + 2) = 0$, and $x = 3$ or $x = -2$. Then $y = x - 1$ gives $y = 2$ and $y = -3$. The solutions are $(3, 2)$ and $(-2, -3)$. Check: $9 + 4 = 13$ and $4 + 9 = 13$.
:::

The graph of $x^2 + y^2 = 13$ is not a parabola. By the theorem of Pythagoras (S12, Chapter 9), the distance from the origin to the point $(x, y)$ is $\sqrt{x^2 + y^2}$. So the equation says that this distance is $\sqrt{13}$, and its graph is the circle with the centre $(0, 0)$ and the radius $\sqrt{13}$. Section 4 meets such circles again.

::: example ex:sys-product
Solve the system $x + 2y = 11$, $xy = 15$.

Here it is easier to write $x$ with $y$: $x = 11 - 2y$. Then $(11 - 2y)y = 15$, that is, $2y^2 - 11y + 15 = 0$. The discriminant is $121 - 120 = 1$, so $y = \frac{11 \pm 1}{4}$, that is, $y = 3$ or $y = \frac52$. Then $x = 11 - 2y$ gives $x = 5$ and $x = 6$. The solutions are $(5, 3)$ and $\left(6, \frac52\right)$. Check: $5 \cdot 3 = 15$ and $6 \cdot \frac52 = 15$.
:::

::: pitfall pit:sys-wrong-equation (The other unknown from the wrong equation)
In @ex:sys-circle, a student finds $x = 3$ and then computes $y$ from $x^2 + y^2 = 13$. This gives $y^2 = 4$, so $y = 2$ or $y = -2$. But $(3, -2)$ is not a solution, because $3 - (-2) = 5 \ne 1$. Always compute the other unknown from the linear equation. Then each root gives exactly one pair.
:::

## A problem with a condition

In a problem from life, the equations often come with conditions such as $x \ge 0$. Then a solution of the system can be a wrong answer to the problem.

::: example ex:sys-ball
In the opening of the chapter, the ball flies along $y = 2 + x - 0.1x^2$, and the ramp is $y = 0.4x + 0.4$ with $x \ge 0$. Substitution gives $x^2 - 6x - 16 = 0$, with the roots $8$ and $-2$. The system has the two solutions $(8, 3.6)$ and $(-2, -0.4)$. Only the first satisfies the condition $x \ge 0$. So the ball hits the ramp at the point $(8, 3.6)$.
:::

::: example ex:sys-two-unknowns
The sum of two numbers is 3, and their product is $-10$. Find the numbers.

Let the numbers be $x$ and $y$. Then $x + y = 3$ and $xy = -10$. From the first equation, $y = 3 - x$. Then $x(3 - x) = -10$, that is, $x^2 - 3x - 10 = 0$, so $(x - 5)(x + 2) = 0$. For $x = 5$ we get $y = -2$, and for $x = -2$ we get $y = 5$. The system has two solutions, $(5, -2)$ and $(-2, 5)$, but the problem has one answer: the numbers are 5 and $-2$.
:::

This system does not change when $x$ and $y$ are exchanged. Section 4 solves such systems faster with Vieta's formulas.

::: check chk:sys-substitution
1. Solve the system $y = x^2 - 2x$, $y = x + 4$, and check the solutions.
2. Solve the system $x + y = 3$, $x^2 + y^2 = 29$.
3. Solve the system $y - 2x = 1$, $xy = 3$.
4. A student solves $y = x + 1$, $x^2 + y^2 = 25$ and finds the roots $x = 3$ and $x = -4$. Then the student writes four solutions $(3, \pm 4)$ and $(-4, \pm 3)$. Find the error.
:::
