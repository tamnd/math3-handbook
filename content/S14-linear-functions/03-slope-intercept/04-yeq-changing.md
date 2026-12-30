---
title: Changing m and changing b
---

Three taxi companies work in one town. Company A charges 3 at the start and 2 for each kilometre: $y = 2x + 3$. Company B charges 5 at the start and also 2 for each kilometre: $y = 2x + 5$. Company C charges 3 at the start and 3 for each kilometre: $y = 3x + 3$. How do their graphs differ? Each pair of companies differs in one number only. In this section we change one number of $y = mx + b$ at a time and watch the line.

## The same b, a different m

All the lines $y = mx + 2$ pass through the point $(0, 2)$, whatever the slope $m$ is. @fig:yeq-same-b shows four of them.

::: figure fig:yeq-same-b {fig=s14-yeq-same-b width=0.55}
The lines $y = 2x + 2$, $y = \tfrac{1}{2}x + 2$, $y = 2$ and $y = -x + 2$. They all pass through $(0, 2)$. When the slope is positive, a larger slope turns the line toward the vertical.
:::

When the slope grows, the line turns about the point $(0, b)$. To the right of the vertical axis it rises, and to the left it falls. Companies A and C have the same start charge, so their lines meet at $(0, 3)$. For each ride longer than 0 km, company C costs more, because its line is steeper: for a ride of $x$ km the difference of the fares is $(3x + 3) - (2x + 3) = x$.

## The same m, a different b

The lines $y = \tfrac{1}{2}x + b$ all have the slope $\tfrac{1}{2}$. @fig:yeq-same-m shows four of them, for $b = -3$, $-1$, 1 and 3.

::: figure fig:yeq-same-m {fig=s14-yeq-same-m width=0.55}
The lines $y = \tfrac{1}{2}x - 3$, $y = \tfrac{1}{2}x - 1$, $y = \tfrac{1}{2}x + 1$ and $y = \tfrac{1}{2}x + 3$. They have the same slope. Each one is the line $y = \tfrac{1}{2}x$ moved up or down. They never meet.
:::

::: proposition prop:yeq-shift (Changing b moves the line up or down)
Let $k$ be a number. The graph of $y = mx + b + k$ is the graph of $y = mx + b$ moved $k$ units up. When $k$ is negative, it moves $|k|$ units down.
:::

::: proof
For each input $x$, the first line has the point $(x, mx + b)$ and the second line has the point $(x, mx + b + k)$. The second point is the first point moved $k$ units up. So moving every point of the first line $k$ units up gives every point of the second line.
:::

::: proposition prop:yeq-never-meet (Same slope, different intercepts)
Let $b \neq c$. The lines $y = mx + b$ and $y = mx + c$ have no point in common.
:::

::: proof
Suppose that a point $(x, y)$ is on both lines. Then $y = mx + b$ and $y = mx + c$, so $mx + b = mx + c$. Subtract $mx$ from both sides: $b = c$. This is false. So no point is on both lines.
:::

The lines of companies A and B have the same slope 2 and the $y$-intercepts 3 and 5. By @prop:yeq-shift the line of B is the line of A moved 2 units up: company B costs 2 more for every ride. By @prop:yeq-never-meet the two lines never meet, so the two companies never charge the same fare. Chapter 5 calls such lines parallel, and it proves the converse: two lines that never meet have the same slope.

::: example ex:yeq-moves (Moving a line)
1. The line $y = 3x - 2$ moved 5 units up is $y = 3x - 2 + 5$, which is $y = 3x + 3$.
2. The line $y = 3x - 2$ moved 2 units down is $y = 3x - 4$.
3. The line with the slope of $y = -4x + 1$ and the $y$-intercept 6 is $y = -4x + 6$. It is the first line moved 5 units up.
4. The lines $y = 2x + 1$ and $y = 1 + 2x$ are the same line. The two equations differ only in the order of the terms, so they have the same $m$ and the same $b$.
:::

## What m and b mean in a story

When a line describes a story, each number has its own meaning. The $y$-intercept $b$ is the start value: the output when the input is 0. The slope $m$ is the rate: the change of the output for each unit of the input.

::: example ex:yeq-gym (Two gym plans)
Gym P charges 40 to join and 15 for each month. Gym Q charges nothing to join and 20 for each month. Write the cost of $x$ months for each gym, and say what the slope and the $y$-intercept mean.

Step 1. Gym P: $y = 15x + 40$. The slope 15 is the price of a month. The $y$-intercept 40 is the joining fee.

Step 2. Gym Q: $y = 20x$. The slope 20 is the price of a month. The $y$-intercept 0 means that there is no joining fee.

Step 3. The line of Q is steeper, and the line of P starts higher. So Q is cheaper at first, and P is cheaper for a long stay.

Step 4. Find where they agree: $15x + 40 = 20x$ gives $40 = 5x$, so $x = 8$. Both plans cost 160 for 8 months.
:::

Chapter 10 compares plans of this kind in detail, and Chapters 6 to 8 solve two equations at once.

::: pitfall pit:yeq-b-steep (A larger b is not steeper)
Mai says that $y = 2x + 9$ is steeper than $y = 2x + 1$, because its line is higher. But the steepness is the slope, and both slopes are 2. The second line is the first line moved 8 units down, as in @fig:yeq-same-m. The number $b$ moves a line up and down, and only $m$ changes its steepness.
:::

::: check chk:yeq-changing
1. Which of these lines pass through the same point of the vertical axis: $y = 4x - 1$, $y = -1 + x$, $y = x + 1$, $y = -1$?
2. Write the equation of the line $y = -2x + 7$ moved 3 units down.
3. Do the lines $y = 5x - 3$ and $y = 5x + 2$ meet? Explain.
4. A plumber charges 30 to come and 25 for each hour. Write the rule, and say what the slope and the $y$-intercept mean.
:::
