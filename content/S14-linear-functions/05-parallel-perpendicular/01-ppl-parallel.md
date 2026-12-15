---
title: Parallel lines have equal slopes
---

The rails of a railway must stay at the same distance from each other, so they never meet. On a grid, two rails could be the lines $y = \tfrac{1}{2}x + 3$ and $y = \tfrac{1}{2}x - 1$. In Chapter 3 we proved that two lines with the same slope and different $y$-intercepts never meet. Here we prove the converse too: two lines that never meet have the same slope. So for lines that are not vertical, "parallel" and "equal slopes" say the same thing.

## Parallel lines

Recall from S12 that two lines in a plane are parallel when they never meet. In this book a line is not parallel to itself: we speak of parallel lines only for two different lines. @fig:ppl-parallel shows four parallel lines with the slope $\tfrac{1}{2}$.

::: figure fig:ppl-parallel {fig=s14-ppl-parallel width=0.6}
The lines $y = \tfrac{1}{2}x + b$ for $b = -3$, $-1$, 1 and 3. They have the same slope $\tfrac{1}{2}$, and they never meet. Each one is the line $y = \tfrac{1}{2}x - 3$ moved up.
:::

::: theorem thm:ppl-parallel (Parallel lines and slopes)
Let $L_1$ be the line $y = m_1 x + b_1$ and $L_2$ the line $y = m_2 x + b_2$, and let them be different lines. Then $L_1$ and $L_2$ are parallel exactly when $m_1 = m_2$.
:::

::: proof
A point $(x, y)$ is on both lines exactly when $y = m_1 x + b_1$ and $y = m_2 x + b_2$. So the lines meet at a point with the first coordinate $x$ exactly when
$$m_1 x + b_1 = m_2 x + b_2, \quad \text{that is,} \quad (m_1 - m_2)x = b_2 - b_1.$$

Suppose that $m_1 \neq m_2$. Then $x = \frac{b_2 - b_1}{m_1 - m_2}$ solves this equation. Put $y = m_1 x + b_1$. The point $(x, y)$ is on $L_1$, and it is on $L_2$ because $m_2 x + b_2 = m_1 x + b_1 = y$. So the lines meet, and they are not parallel.

Suppose that $m_1 = m_2$. The lines are different, so by the theorem of Chapter 3 on the equation of a line, $b_1 \neq b_2$. The equation becomes $0 \times x = b_2 - b_1$. Its left side is 0 for every $x$, and its right side is not 0. So it has no solution, and the lines never meet. They are parallel.

So the lines are parallel when $m_1 = m_2$, and they meet when $m_1 \neq m_2$.
:::

The proof gives more than the theorem. When the slopes differ, it finds the point where the lines meet. For $y = 2x + 1$ and $y = -x + 7$ we get $2x + 1 = -x + 7$, so $3x = 6$, $x = 2$ and $y = 5$. The lines meet at $(2, 5)$. Chapters 6 to 8 study such meeting points further.

## Vertical lines

The theorem says nothing about vertical lines, since they have no slope. Two different vertical lines $x = k_1$ and $x = k_2$, with $k_1 \neq k_2$, never meet: a point on both would have the first coordinate $k_1$ and $k_2$ at the same time. So any two different vertical lines are parallel. A vertical line $x = k$ and a line $y = mx + b$ always meet, at the point $(k, mk + b)$. So a vertical line is never parallel to a line that has a slope.

We can put all the cases in one sentence. Two different lines are parallel exactly when both are vertical, or both have a slope and the slopes are equal.

## Testing for parallel lines

::: example ex:ppl-test (Are the lines parallel?)
Decide whether the lines $2x + 3y = 6$ and $4x + 6y = 5$ are parallel.

Step 1. Solve each equation for $y$. The first gives $3y = -2x + 6$, so $y = -\tfrac{2}{3}x + 2$. The second gives $6y = -4x + 5$, so $y = -\tfrac{2}{3}x + \tfrac{5}{6}$.

Step 2. Compare the slopes. Both are $-\tfrac{2}{3}$.

Step 3. Compare the $y$-intercepts. They are 2 and $\tfrac{5}{6}$, so the lines are different.

Step 4. By @thm:ppl-parallel the lines are parallel.
:::

Step 3 matters. The equations $2x + 3y = 6$ and $4x + 6y = 12$ also give the same slope, but the second is the first with both sides doubled. They have the same $y$-intercept 2, and they describe one line, not two parallel lines.

::: example ex:ppl-not-parallel (A non-example)
The lines $y = 3x + 1$ and $y = -3x + 1$ look alike: the same steepness, and the same $y$-intercept. But their slopes are 3 and $-3$, which are different. So they are not parallel. They meet at $(0, 1)$, where one rises to the right and the other falls. Equal steepness is not enough: the slopes must be equal, with their signs.
:::

## The parallel line through a point

Through a point outside a line there is exactly one parallel to the line, as S12 says. With slopes we can prove this again and write the equation of the parallel.

::: proposition prop:ppl-parallel-through (The parallel through a point)
Let $L$ be the line $y = mx + b$, and let $P = (x_1, y_1)$ be a point that is not on $L$. The line through $P$ parallel to $L$ is
$$y - y_1 = m(x - x_1).$$
:::

::: proof
The line $K$ with this equation passes through $P$ and has the slope $m$, by the point-slope form of Chapter 4. It is not $L$, since $P$ is on $K$ but not on $L$. So $K$ and $L$ are two different lines with the same slope, and they are parallel by @thm:ppl-parallel. Any other line through $P$ parallel to $L$ is either vertical, and then it meets $L$, or it has a slope. Its slope must be $m$, by @thm:ppl-parallel. So it is the line through $P$ with the slope $m$, which is $K$.
:::

::: example ex:ppl-through (Writing a parallel line)
Write the equation of the line through $(4, -1)$ parallel to $y = -\tfrac{3}{4}x + 5$.

Step 1. The given line has the slope $-\tfrac{3}{4}$, so the new line has the slope $-\tfrac{3}{4}$ too.

Step 2. Point-slope form: $y - (-1) = -\tfrac{3}{4}(x - 4)$, that is, $y + 1 = -\tfrac{3}{4}x + 3$.

Step 3. Solve for $y$: $y = -\tfrac{3}{4}x + 2$.

Step 4. Check the point: $(-\tfrac{3}{4}) \times 4 + 2 = -3 + 2 = -1$. And the $y$-intercept 2 differs from 5, so the two lines are different.
:::

::: pitfall pit:ppl-same-b (Same intercept, not parallel)
Tuan thinks that $y = 2x + 4$ and $y = 5x + 4$ are parallel because "both have the 4". But the 4 is the $y$-intercept: both lines pass through $(0, 4)$, so they meet there. Lines with the same $y$-intercept and different slopes always meet on the vertical axis. For parallel lines, look at the numbers in front of $x$, not at the numbers added at the end.
:::

::: check chk:ppl-parallel
1. Which of these lines are parallel to $y = 4x - 3$: $y = 4x + 7$, $y = -4x - 3$, $y = 3 + 4x$, $8x - 2y = 1$?
2. Are the lines $x - 2y = 4$ and $3x - 6y = 12$ parallel? Explain.
3. Write the equation of the line through $(-2, 5)$ parallel to $y = 3x - 1$.
4. Write the equation of the line through $(6, 2)$ parallel to the vertical axis, and of the line through $(6, 2)$ parallel to the horizontal axis.
:::
