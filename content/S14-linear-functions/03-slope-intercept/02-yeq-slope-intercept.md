---
title: The slope-intercept form
---

The equation $y = -\tfrac{1}{2}x + 2$ tells us two facts about its line at once. The line crosses the vertical axis at 2, and it falls $\tfrac{1}{2}$ unit for each unit to the right. With these two facts we can draw the line without a table. And when we see a line on a grid, we can read the two facts and write its equation. This section shows that the two facts always fit together in this way.

## The form y = mx + b

::: definition def:yeq-form (Slope-intercept form) {lean="none: the school name for writing a line as the graph of x to m times x plus b, with the slope m and the y-intercept b"}
An equation $y = mx + b$, where $m$ and $b$ are numbers, is in **slope-intercept form**. Its line has the slope $m$ and the $y$-intercept $b$.
:::

The name tells what the two numbers are. The number in front of $x$ is the slope, and the number added at the end is the $y$-intercept. Here are some equations in slope-intercept form, with their two numbers.

1. $y = 4x - 1$: the slope is 4 and the $y$-intercept is $-1$.
2. $y = -x + 7$: the slope is $-1$ and the $y$-intercept is 7.
3. $y = \tfrac{2}{3}x$: the slope is $\tfrac{2}{3}$ and the $y$-intercept is 0.
4. $y = 5$: the slope is 0 and the $y$-intercept is 5. We can read it as $y = 0x + 5$.

The equation $y = 3 - 2x$ is not written in slope-intercept form, but we can put it in that form: $y = -2x + 3$. The equation $x = 4$ cannot be put in that form. Its line is vertical, and Section 3 treats it.

## Every line that is not vertical has one such equation

Chapter 2 showed that every equation $y = mx + b$ gives a line. Now we go the other way, from a line to an equation.

::: theorem thm:yeq-unique (The equation of a line)
Let $L$ be a line that is not vertical. Let $m$ be its slope, and let $b$ be its $y$-intercept. Then $L$ is the graph of $y = mx + b$. No other equation in slope-intercept form has the graph $L$.
:::

::: proof
The line $L$ is not vertical, so it meets the vertical axis at exactly one point $A = (0, b)$. So the $y$-intercept $b$ exists. The line $L$ also has a slope $m$, by Chapter 2.

Let $B = (1, m + b)$. The slope from $A$ to $B$ is $\frac{(m + b) - b}{1 - 0} = m$. By the test for a point on a line in Chapter 2, $B$ is on $L$. So $L$ is the line through $A$ and $B$. By the main theorem of Chapter 2, the graph of $y = mx + b$ is also the line through $A$ and $B$. Through two different points there is only one line. So $L$ is the graph of $y = mx + b$.

Now suppose that $L$ is also the graph of $y = m'x + b'$. By @prop:yeq-y-intercept the $y$-intercept of this graph is $b'$, and by Chapter 2 its slope is $m'$. But the line $L$ has one $y$-intercept and one slope. So $b' = b$ and $m' = m$, and the two equations are the same.
:::

So each line that is not vertical has a "name" $y = mx + b$, and two different names give two different lines. This is the reason why we can speak of "the equation" of a line.

## From an equation to a line

To draw $y = mx + b$, start at the $y$-intercept and walk with the slope, as in Chapter 2.

::: example ex:yeq-draw (Drawing a line from its equation)
Draw the line $y = \tfrac{3}{4}x - 2$, as in @fig:yeq-draw.

Step 1. Read the two numbers. The $y$-intercept is $-2$, and the slope is $\tfrac{3}{4}$.

Step 2. Mark the point $(0, -2)$ on the vertical axis.

Step 3. The slope $\tfrac{3}{4}$ means a run of 4 with a rise of 3. Walk 4 to the right and 3 up, to $(4, 1)$. Walk again, to $(8, 4)$.

Step 4. Draw the line through the points. Check one point in the equation: $\tfrac{3}{4} \times 4 - 2 = 3 - 2 = 1$.
:::

::: figure fig:yeq-draw {fig=s14-yeq-draw width=0.6}
The line $y = \tfrac{3}{4}x - 2$. Start at the $y$-intercept $-2$, then walk 4 to the right and 3 up, twice.
:::

## From a line to an equation

To write the equation of a line from its graph, read the $y$-intercept, and find the slope from two points of the line that sit on corners of the grid.

::: example ex:yeq-read (Reading an equation from a graph)
@fig:yeq-read shows a line. Write its equation.

Step 1. The line crosses the vertical axis at $(0, 3)$. So $b = 3$.

Step 2. Find a second point of the line on a corner of the grid. The line passes through $(2, -2)$.

Step 3. The slope from $(0, 3)$ to $(2, -2)$ is $\frac{(-2) - 3}{2 - 0} = -\tfrac{5}{2}$.

Step 4. The equation is $y = -\tfrac{5}{2}x + 3$.

Step 5. Check with a third point. The line passes through $(4, -7)$, and $-\tfrac{5}{2} \times 4 + 3 = -10 + 3 = -7$.
:::

::: figure fig:yeq-read {fig=s14-yeq-read width=0.5}
A line through $(0, 3)$, $(2, -2)$ and $(4, -7)$. Its $y$-intercept is 3, and its slope is $-\tfrac{5}{2}$.
:::

When the line does not cross the vertical axis at a corner of the grid, we cannot read $b$ well from the picture. Then we use two points on corners to find the slope, and we compute $b$. Chapter 4 does this in general.

::: example ex:yeq-not-form (A non-example)
The equation $y = x^{2} + 1$ has the shape "something plus 1", but it is not in slope-intercept form. Its right side is not a number times $x$ plus a number. Its graph is not a line: the slope from $(0, 1)$ to $(1, 2)$ is 1, and the slope from $(0, 1)$ to $(2, 5)$ is 2. The equation $y = \tfrac{2}{x}$ is not in slope-intercept form either, because $x$ is in the denominator.
:::

::: pitfall pit:yeq-sign-of-b (The sign of b)
Mai reads the $y$-intercept of $y = 3x - 4$ as 4. But $3x - 4 = 3x + (-4)$, so $b = -4$, and the line crosses the vertical axis below the origin. The minus sign belongs to the number. In the same way, the slope of $y = -x + 2$ is $-1$, not 1 and not 0.
:::

::: check chk:yeq-form
1. Give the slope and the $y$-intercept of $y = -3x + 5$, $y = x - 8$, $y = 6 - \tfrac{1}{2}x$ and $y = -2$.
2. Draw the line $y = -\tfrac{2}{3}x + 1$ with the $y$-intercept and the slope.
3. A line passes through $(0, -1)$ and $(3, 5)$. Write its equation.
4. Write the equation of the line with the slope 0 through $(4, -6)$.
:::
