---
title: Equations such as 2x + 3y = 6
---

A shop sells pens at 2 each and notebooks at 3 each. Mai spends exactly 12. How many pens and how many notebooks can she buy? Let $x$ be the number of pens and $y$ the number of notebooks. Then
$$2x + 3y = 12.$$
This equation has two unknowns. It has more than one answer: 6 pens and no notebook, 3 pens and 2 notebooks, or no pen and 4 notebooks. In the plane these answers are the points $(6, 0)$, $(3, 2)$ and $(0, 4)$. They lie on one line. In this section we see why.

## Linear equations in two variables

::: definition def:yeq-two-var (Linear equation in two variables) {lean="none: the school name for an equation p x + q y = r in the unknowns x and y, with the numbers p and q not both 0"}
Let $p$, $q$ and $r$ be numbers, where $p$ and $q$ are not both 0. The equation $px + qy = r$ in the unknowns $x$ and $y$ is a **linear equation in two variables**. A [[solution]] of it is a pair of numbers $(x, y)$ that makes it true.
:::

We use the letters $p$, $q$ and $r$ here, so that they do not clash with the slope $m$ and the $y$-intercept $b$. Other books write $ax + by = c$.

Some examples: $2x + 3y = 12$ with $p = 2$, $q = 3$, $r = 12$; $x - y = 0$ with $p = 1$, $q = -1$, $r = 0$; $y = 5$, which is $0x + 1y = 5$; and $x = -2$, which is $1x + 0y = -2$. The equation $y = mx + b$ is also of this kind, because it is the same as $-mx + y = b$.

The equations $xy = 6$ and $x^{2} + y = 3$ are not linear. In the first, $x$ multiplies $y$. In the second, $x$ is squared. Their graphs are curves, not lines.

A solution is a pair, and a pair is a point of the plane. So the solutions of an equation in two variables make a picture: the set of all the points $(x, y)$ that make the equation true. We call it the graph of the equation, as for a rule.

## The graph is a line

::: theorem thm:yeq-two-var-line (The graph of px + qy = r)
Let $px + qy = r$ be a linear equation in two variables.

1. If $q \neq 0$, its solutions are the points of the line $y = -\tfrac{p}{q}x + \tfrac{r}{q}$, with the slope $-\tfrac{p}{q}$ and the $y$-intercept $\tfrac{r}{q}$.
2. If $q = 0$, its solutions are the points of the vertical line $x = \tfrac{r}{p}$.
:::

::: proof
1. Let $q \neq 0$. We change the equation with the moves of S11, as when we [[change-the-subject|change the subject]] of a formula. Subtract $px$ from both sides: $qy = -px + r$. Divide every term by $q$, which is not 0: $y = -\tfrac{p}{q}x + \tfrac{r}{q}$. Each move can be undone, by a multiplication by $q$ and an addition of $px$. So a pair $(x, y)$ makes the first equation true exactly when it makes the last one true. The two equations have the same solutions. By Chapter 2, the solutions of the last equation are the points of a line with the slope $-\tfrac{p}{q}$.
2. Let $q = 0$. Then $p \neq 0$, and the equation is $px = r$. Its solutions are the pairs with $x = \tfrac{r}{p}$ and any $y$. These are the points of the vertical line through $(\tfrac{r}{p}, 0)$.
:::

So every linear equation in two variables has a line as its graph. The converse is also true. A vertical line $x = k$ is the graph of $1x + 0y = k$. A line that is not vertical is the graph of some $y = mx + b$, by @thm:yeq-unique, and that is the equation $-mx + 1y = b$. So the lines of the plane and the linear equations in two variables match.

Back to the shop. The equation $2x + 3y = 12$ gives $3y = -2x + 12$ and $y = -\tfrac{2}{3}x + 4$. Its graph is the line with the slope $-\tfrac{2}{3}$ and the $y$-intercept 4. Each pen more means $\tfrac{2}{3}$ of a notebook less. In the story only the whole numbers make sense, so Mai has the three choices $(0, 4)$, $(3, 2)$ and $(6, 0)$ on the line.

## Drawing with the two intercepts

For an equation $px + qy = r$, the intercepts are easy to find. Put $x = 0$ to find the $y$-intercept, and put $y = 0$ to find the $x$-intercept.

::: example ex:yeq-intercept-method (Drawing 2x + 3y = 6)
Draw the line $2x + 3y = 6$, as in @fig:yeq-two-intercepts.

Step 1. Put $x = 0$: $3y = 6$, so $y = 2$. The line passes through $(0, 2)$.

Step 2. Put $y = 0$: $2x = 6$, so $x = 3$. The line passes through $(3, 0)$.

Step 3. Draw the line through $(0, 2)$ and $(3, 0)$.

Step 4. Check with a third solution. For $x = 6$: $12 + 3y = 6$, so $3y = -6$ and $y = -2$. The point $(6, -2)$ is on the line in the drawing.
:::

::: figure fig:yeq-two-intercepts {fig=s14-yeq-two-intercepts width=0.55}
The line $2x + 3y = 6$ through its two intercepts, $(0, 2)$ and $(3, 0)$. A third solution, $(6, -2)$, is also on it. The slope is $-\tfrac{2}{3}$.
:::

This method is quick when the intercepts are whole numbers. It fails for a line through the origin, such as $x - y = 0$, because the two intercepts give the same point $(0, 0)$. Then we need a second point, such as $(1, 1)$.

## Horizontal and vertical lines

The two special cases have short equations.

- The horizontal line through $(a, k)$ is $y = k$. Every point on it has the second coordinate $k$, whatever its first coordinate is. Its slope is 0.
- The vertical line through $(k, a)$ is $x = k$. Every point on it has the first coordinate $k$. It has no slope, and it is not the graph of a function, but it is the graph of the equation $x = k$.

For example, the horizontal axis is the line $y = 0$, and the vertical axis is the line $x = 0$.

::: example ex:yeq-rewrite (Rewriting in slope-intercept form)
Write $4x - 2y = 10$ in slope-intercept form, and give the slope and the $y$-intercept.

Step 1. Subtract $4x$ from both sides: $-2y = -4x + 10$.

Step 2. Divide every term by $-2$: $y = 2x - 5$.

Step 3. The slope is 2, and the $y$-intercept is $-5$.

Step 4. Check with a point. For $x = 0$, $y = -5$, and $4 \times 0 - 2 \times (-5) = 10$. It agrees.
:::

::: pitfall pit:yeq-divide-all (Divide every term)
Leo solves $3y = -2x + 6$ for $y$ and writes $y = -2x + 2$. He divided the 6 by 3, but not the $-2x$. When we divide one side of an equation by 3, we must divide the whole side, so every term: $y = -\tfrac{2}{3}x + 2$. A check finds the error: Leo's line passes through $(1, 0)$, but $2 \times 1 + 3 \times 0 = 2$, not 6.
:::

::: check chk:yeq-two-var
1. Which of these are linear equations in two variables: $3x - y = 7$, $xy = 4$, $y = 9$, $x^{2} - y = 1$?
2. Write $x + 2y = 8$ in slope-intercept form. Give the slope and both intercepts.
3. Draw the line $3x - 4y = 12$ with its two intercepts.
4. Write the equations of the horizontal line and of the vertical line through $(-3, 5)$.
:::
