---
title: One point and the slope
---

A ramp for wheelchairs starts at a door step. On a plan with the unit 1 m, the top of the ramp is at the point $(2, 1)$, and the ramp falls with the slope $-\tfrac{1}{12}$ toward the street. A builder wants the equation of the line of the ramp, so that he can find its height at any place. He knows one point of the line and its slope, but he does not know where the line crosses the vertical axis. In this section we write the equation of a line from one point and the slope.

## The equation from the test of Chapter 2

Take the line $L$ through the point $(2, 1)$ with the slope $\tfrac{3}{2}$. @fig:tpt-point-slope shows it. Which points $(x, y)$ are on $L$?

::: figure fig:tpt-point-slope {fig=s14-tpt-point-slope width=0.6}
The line through $(2, 1)$ with the slope $\tfrac{3}{2}$. From $(2, 1)$ to a point $(x, y)$ of the line, the run is $x - 2$ and the rise is $y - 1$. Their quotient is always $\tfrac{3}{2}$.
:::

Chapter 2 gave a test. A point $(x, y)$ with $x \neq 2$ is on $L$ exactly when the slope from $(2, 1)$ to $(x, y)$ is $\tfrac{3}{2}$:
$$\frac{y - 1}{x - 2} = \frac{3}{2}.$$
We multiply both sides by $x - 2$, which is not 0, and we get
$$y - 1 = \tfrac{3}{2}(x - 2).$$
The point $(2, 1)$ itself also satisfies this equation, because $1 - 1 = 0$ and $\tfrac{3}{2} \times (2 - 2) = 0$. So this one equation describes the whole line. The numbers in it are the slope $\tfrac{3}{2}$ and the two coordinates of the point $(2, 1)$. This gives the form of the next definition.

::: definition def:tpt-point-slope (Point-slope form) {lean="none: the school name for the equation y minus y1 equals m times x minus x1 of the line through one point with the slope m"}
Let $m$, $x_1$ and $y_1$ be numbers. An equation
$$y - y_1 = m(x - x_1)$$
is in **point-slope form**. It belongs to the point $(x_1, y_1)$ and the slope $m$.
:::

The small numbers 1 below $x$ and $y$ are part of the names. The letters $x_1$ and $y_1$ are two fixed numbers, the coordinates of one known point. The letters $x$ and $y$ without the small numbers stand for the coordinates of any point. Some examples of the form:

1. $y - 5 = 2(x - 3)$ belongs to the point $(3, 5)$ and the slope 2.
2. $y - 1 = -4(x - 6)$ belongs to the point $(6, 1)$ and the slope $-4$.
3. $y + 2 = \tfrac{1}{3}(x - 9)$ belongs to the point $(9, -2)$ and the slope $\tfrac{1}{3}$, because $y + 2 = y - (-2)$.
4. $y - 7 = 5(x + 1)$ belongs to the point $(-1, 7)$ and the slope 5, because $x + 1 = x - (-1)$.

## The theorem

We now prove that the point-slope form always gives the line, for any point and any slope.

::: theorem thm:tpt-point-slope (The line through a point with a given slope)
Let $L$ be the line through the point $P = (x_1, y_1)$ with the slope $m$. Then $L$ is the graph of the equation
$$y - y_1 = m(x - x_1).$$
In slope-intercept form, this is the line $y = mx + (y_1 - m x_1)$. So the $y$-intercept of $L$ is $y_1 - m x_1$.
:::

::: proof
We show that a point $C = (x, y)$ is on $L$ exactly when its coordinates satisfy the equation. There are two cases.

Case 1: $x \neq x_1$. By the test of Chapter 2, $C$ is on $L$ exactly when the slope from $P$ to $C$ is $m$, that is, when
$$\frac{y - y_1}{x - x_1} = m.$$
The number $x - x_1$ is not 0. So we can multiply both sides by it, and we can divide back again. So this condition says the same as $y - y_1 = m(x - x_1)$.

Case 2: $x = x_1$. Then the right side of the equation is $m \times 0 = 0$, so the equation says $y = y_1$, that is, $C = P$. And $P$ is the only point of $L$ with the first coordinate $x_1$. Indeed, if a second point of $L$ had this first coordinate, then $L$ would pass through two points one above the other, and $L$ would be vertical. But $L$ has a slope, so it is not vertical. So in this case too, $C$ is on $L$ exactly when $C$ satisfies the equation.

Last, we expand the equation: $y - y_1 = mx - m x_1$, so $y = mx + (y_1 - m x_1)$. This is the slope-intercept form, and its $y$-intercept is $y_1 - m x_1$.
:::

The last line gives a second way to find $b$. Put the known point in $y = mx + b$ and solve for $b$: $y_1 = m x_1 + b$, so $b = y_1 - m x_1$. Both ways give the same number, because both come from the same equation.

## Using the point-slope form

::: example ex:tpt-use (From a point and a slope to an equation)
Write the equation of the line through $(-3, 4)$ with the slope $-2$, in point-slope form and in slope-intercept form.

Step 1. Read the numbers: $x_1 = -3$, $y_1 = 4$ and $m = -2$.

Step 2. Put them in the form: $y - 4 = (-2)(x - (-3))$, that is, $y - 4 = -2(x + 3)$.

Step 3. Expand the bracket: $y - 4 = -2x - 6$.

Step 4. Add 4 to both sides: $y = -2x - 2$.

Step 5. Check with the point: $(-2) \times (-3) - 2 = 6 - 2 = 4$. The point $(-3, 4)$ is on the line.
:::

::: example ex:tpt-ramp (The ramp)
The ramp of the opening passes through $(2, 1)$ with the slope $-\tfrac{1}{12}$. Its equation is $y - 1 = -\tfrac{1}{12}(x - 2)$. At $x = 8$, that is, 6 m from the door step, the height is
$$y = 1 - \tfrac{1}{12} \times 6 = 1 - \tfrac{1}{2} = \tfrac{1}{2}.$$
So the ramp is $\tfrac{1}{2}$ m high there. It reaches the street, at the height 0, when $-\tfrac{1}{12}(x - 2) = -1$, that is, $x - 2 = 12$ and $x = 14$. The ramp is 12 m long on the plan.
:::

## One line, many equations

The line of @fig:tpt-point-slope passes through $(2, 1)$ and also through $(6, 7)$. So it has two equations in point-slope form:
$$y - 1 = \tfrac{3}{2}(x - 2) \quad \text{and} \quad y - 7 = \tfrac{3}{2}(x - 6).$$
They look different. But expand both. The first gives $y = \tfrac{3}{2}x - 3 + 1 = \tfrac{3}{2}x - 2$. The second gives $y = \tfrac{3}{2}x - 9 + 7 = \tfrac{3}{2}x - 2$. They are the same equation in slope-intercept form, and so they have the same line. This always happens. By the theorem of Chapter 3, a line that is not vertical has only one equation in slope-intercept form. So all the point-slope equations of one line, one for each of its points, become the same equation $y = mx + b$ when we expand them.

So a line has many equations in point-slope form, but only one in slope-intercept form. The point-slope form is quick to write. The slope-intercept form is the one to compare lines and to give an answer.

::: example ex:tpt-not-form (A non-example)
The equation $2(y - 1) = x - 4$ is not in point-slope form, because $y - 1$ has the factor 2 in front of it. It still describes a line. Divide both sides by 2: $y - 1 = \tfrac{1}{2}(x - 4)$. Now it is in point-slope form, with the point $(4, 1)$ and the slope $\tfrac{1}{2}$.

The equation $y - 3 = 2(x^{2} - 1)$ is not in point-slope form either, and it cannot be put in it. The bracket holds $x^{2}$, not $x$. Its graph is not a line: the slope from $(0, 1)$ to $(1, 3)$ is 2, and the slope from $(1, 3)$ to $(2, 9)$ is 6.
:::

## Vertical lines

The point-slope form needs a slope. A vertical line has no slope, so it has no equation in point-slope form. Its equation is $x = x_1$, where $x_1$ is the first coordinate of any of its points, as in Chapter 3. For example, the vertical line through $(5, -2)$ is $x = 5$.

::: pitfall pit:tpt-sign (The sign of the point)
Minh reads the point of $y - 4 = 2(x + 3)$ as $(3, 4)$. But the form has minus signs: $y - y_1$ and $x - x_1$. Since $x + 3 = x - (-3)$, the point is $(-3, 4)$. Check it: for $x = -3$ the right side is $2 \times 0 = 0$, so $y = 4$. For $x = 3$ the right side is 12, and $y = 16$, not 4. A quick check with the point catches this error.
:::

::: check chk:tpt-point-slope
1. Give the point and the slope of $y - 6 = 3(x - 2)$, $y + 1 = -\tfrac{1}{2}(x - 4)$ and $y = 5(x + 2)$.
2. Write the equation of the line through $(1, -5)$ with the slope 4, in point-slope form and in slope-intercept form.
3. Show that $y - 2 = -3(x - 1)$ and $y + 4 = -3(x - 3)$ describe the same line.
4. Can you write the line through $(-2, 7)$ and $(-2, 1)$ in point-slope form? Write its equation.
:::
