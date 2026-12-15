---
title: Where a line crosses the axes
---

A taxi charges 3 when you get in, and 2 for each kilometre. The fare for a ride of $x$ km is $y = 2x + 3$. For a ride of 0 km the fare is 3. On the graph, this is the point $(0, 3)$, where the line crosses the vertical axis. The number 3 is the start value of the story. A line that is not vertical crosses the vertical axis at exactly one point, and that point gets a name.

## The two intercepts

::: definition def:yeq-intercepts (Intercepts) {lean="none: the school names for the second coordinate of the meeting point with the vertical axis and the first coordinate of the meeting point with the horizontal axis"}
Let $L$ be a line in the coordinate plane. If $L$ meets the vertical axis at exactly one point $(0, b)$, the number $b$ is the **y-intercept** of $L$. If $L$ meets the horizontal axis at exactly one point $(a, 0)$, the number $a$ is the **x-intercept** of $L$.
:::

An intercept is a number, not a point. The $y$-intercept 3 of the taxi line belongs to the point $(0, 3)$. On the vertical axis the first coordinate is always 0, so the one number 3 is enough to name the point. On the horizontal axis the second coordinate is always 0.

@fig:yeq-intercepts shows a line with both intercepts. Most lines have both. A horizontal line such as $y = 4$ never meets the horizontal axis, so it has no $x$-intercept. A vertical line such as $x = -2$ has no $y$-intercept. A line through the origin has the $x$-intercept 0 and the $y$-intercept 0.

::: figure fig:yeq-intercepts {fig=s14-yeq-intercepts width=0.55}
The line $y = -\tfrac{1}{2}x + 2$. It meets the vertical axis at $(0, 2)$, so its $y$-intercept is 2. It meets the horizontal axis at $(4, 0)$, so its $x$-intercept is 4.
:::

## The intercepts of y = mx + b

For a line given by an equation, we find the intercepts with a little algebra. The points on the vertical axis are the points with the first coordinate 0. The points on the horizontal axis are the points with the second coordinate 0.

::: proposition prop:yeq-y-intercept (The y-intercept of y = mx + b)
The $y$-intercept of the line $y = mx + b$ is $b$.
:::

::: proof
A point of the vertical axis has the first coordinate 0. The point of the line with the first coordinate 0 has the second coordinate $m \times 0 + b = b$. So the line meets the vertical axis at $(0, b)$ and at no other point, because each input of a linear function has one output. So the $y$-intercept is $b$.
:::

So $b$ is the output for the input 0, the start value of Chapter 1. For the taxi it is the fixed charge 3, and for the candle it is the start height 20.

::: proposition prop:yeq-x-intercept (The x-intercept of y = mx + b)
Let $m \neq 0$. The $x$-intercept of the line $y = mx + b$ is the solution of the equation $mx + b = 0$, the number $-\tfrac{b}{m}$.
:::

::: proof
A point of the horizontal axis has the second coordinate 0. So the line meets the horizontal axis at the points $(x, 0)$ with $mx + b = 0$. This is a [[linear-equation|linear equation]] in $x$. Subtract $b$ from both sides: $mx = -b$. Divide both sides by $m$, which is not 0: $x = -\tfrac{b}{m}$. The equation has exactly one solution, so the line meets the horizontal axis at exactly one point, and the $x$-intercept is $-\tfrac{b}{m}$.
:::

We do not need to learn the formula $-\tfrac{b}{m}$. It is enough to put $y = 0$ and solve. When $m = 0$, the line $y = b$ is horizontal. If $b \neq 0$ it has no $x$-intercept, and if $b = 0$ it is the horizontal axis itself.

::: example ex:yeq-find-intercepts (Finding the intercepts)
1. For $y = 3x - 6$: the $y$-intercept is $-6$. Put $y = 0$: $3x - 6 = 0$, so $x = 2$. The $x$-intercept is 2.
2. For $y = -\tfrac{1}{2}x + 2$: the $y$-intercept is 2. Put $y = 0$: $-\tfrac{1}{2}x + 2 = 0$, so $\tfrac{1}{2}x = 2$ and $x = 4$. This is the line of @fig:yeq-intercepts.
3. For $y = 5x$: both intercepts are 0. The line passes through the origin.
4. For $y = -7$: the $y$-intercept is $-7$, and there is no $x$-intercept.
:::

## The intercepts in a story

In a story, the two intercepts often answer the two natural questions: where do we start, and when do we reach zero?

::: example ex:yeq-story (A tank that empties)
A tank holds 600 litres of water. A pump takes out 40 litres each minute. Find the intercepts of the graph and say what they mean.

Step 1. Write the rule. After $t$ minutes the tank holds $w = 600 - 40t$ litres, so $w = -40t + 600$.

Step 2. The $w$-intercept is 600. It is the water at the start, for $t = 0$.

Step 3. Put $w = 0$: $-40t + 600 = 0$, so $40t = 600$ and $t = 15$. The $t$-intercept is 15. After 15 minutes the tank is empty.

Step 4. Check: $600 - 40 \times 15 = 600 - 600 = 0$.
:::

In a story the letters are often not $x$ and $y$. We name each intercept by the letter of its axis: the $w$-intercept is on the vertical axis of $w$, and the $t$-intercept is on the horizontal axis of $t$.

Not every intercept makes sense in a story. The taxi line $y = 2x + 3$ has the $x$-intercept $-\tfrac{3}{2}$, because $2 \times (-\tfrac{3}{2}) + 3 = 0$. But a ride of $-\tfrac{3}{2}$ km means nothing. The graph of the story starts at $x = 0$, and only the part of the line to the right of the vertical axis belongs to it.

::: pitfall pit:yeq-swap (The two intercepts mixed up)
Leo finds the $x$-intercept of $y = 3x - 6$ by putting $x = 0$, and he gets $-6$. That is the $y$-intercept. To find where a line meets an axis, set the other coordinate to 0. The $x$-intercept is on the horizontal axis, where $y = 0$. The $y$-intercept is on the vertical axis, where $x = 0$. A quick sketch of the line shows which point is which.
:::

::: check chk:yeq-intercepts
1. Find both intercepts of $y = 4x + 8$ and of $y = -x + 5$.
2. Which line has a $y$-intercept but no $x$-intercept: $y = 2x$, $y = 3$, $x = 3$?
3. A phone has 90 % of its charge, and it loses 6 % each hour. Find both intercepts of the graph of the charge against the time, and say what they mean.
4. The line $y = mx + 4$ has the $x$-intercept 2. Find $m$.
:::
