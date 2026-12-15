---
title: Points in a straight line
---

Why are the points of $3n + 1$ in a straight line? Walk from each point to the next one. @fig:drw-stairs shows the walk. From $(1, 4)$ to $(2, 7)$ you go 1 across and 3 up. From $(2, 7)$ to $(3, 10)$ you go 1 across and 3 up again. Every step of the walk is the same.

::: figure fig:drw-stairs {fig=s8-drw-stairs width=0.8}
The points of $3n + 1$ with a staircase between them. Each stair goes 1 across and 3 up, so all the stairs are the same, and the points lie on one straight line.
:::

::: proposition prop:drw-stairs (The same stair each time)
Take the rule "$\times d$, then $+ c$". Plot its points for the inputs 0, 1, 2, 3 and so on. From each point to the next, you go 1 across and $d$ up. So all the stairs are the same, and the points lie on one straight line.
:::

::: proof (Why it works)
When the input goes up by 1, the output goes up by $d$ (@prop:iro-goes-up). So the walk from one point to the next is 1 across and $d$ up, for every point. Equal stairs climb at the same slant, so the line from one point to the next always points the same way. The points are in one straight line.
:::

A larger $d$ gives taller stairs, so the line is steeper. The number $c$ is the output for the input 0. It tells you where the line meets the line going up.

::: example ex:drw-where-start (Where the line starts)
For the rule $2n + 5$, the output for 0 is 5. So the line meets the line going up at $(0, 5)$. Each stair goes 1 across and 2 up: the next points are $(1, 7)$ and $(2, 9)$.
:::

Not every rule gives a straight line. The square numbers 1, 4, 9, 16 of Chapter 2 go up by 3, then 5, then 7. Their stairs get taller and taller, so their points bend upwards, as @fig:drw-curve shows.

::: figure fig:drw-curve {fig=s8-drw-curve width=0.8}
The points of $3n + 1$ (dots) lie in a line. The points of the square numbers (rings) climb by 3, 5 and 7, and they bend upwards.
:::

::: pitfall pit:drw-not-line (A rule that is not of this form)
Ben plots the points $(1, 1)$, $(2, 4)$, $(3, 9)$ and $(4, 16)$ and draws a straight line through the first two. The other points are not on it. Look at the stairs first: if they are not all the same, the points are not in a straight line.
:::

::: check chk:drw-in-a-line
1. Plot the points of $2n + 1$ for the inputs 0 to 4. How tall is each stair?
2. Where does the line of $4n + 3$ meet the line going up?
3. A table has the outputs 2, 5, 9, 14 for the inputs 1, 2, 3, 4. Are its points in a straight line? Explain.
:::
