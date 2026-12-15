---
title: From a table to points
---

Each column of an input-output table has two numbers: an input and its output. Take the input as the first coordinate and the output as the second. Then each column is a point. @fig:drw-plot shows the table of the sticks, $3n + 1$, and its points.

::: figure fig:drw-plot {fig=s8-drw-plot width=1}
The table of $3n + 1$ and its points. The column with input 3 and output 10 becomes the point $(3, 10)$: 3 across and 10 up. The line going up has a step of 2.
:::

The outputs of the table go up to 16. A grid with one square for each 1 up would not fit on the page. So Kim uses a scale with a step of 2 on the line going up: each square up is 2 sticks. The point $(3, 10)$ is then 5 squares up. The scale going across still has a step of 1.

::: example ex:drw-plot-cards (Plot a table)
A shop sells cards at 2 pounds each. The table has the inputs 1, 2, 3, 4 and the outputs 2, 4, 6, 8. The points are $(1, 2)$, $(2, 4)$, $(3, 6)$ and $(4, 8)$. With 0 cards you pay 0 pounds, so the origin $(0, 0)$ belongs to the rule too.
:::

::: example ex:drw-names (Names on the lines)
Write the name of the input under the line going across, such as "number of squares". Write the name of the output next to the line going up, such as "number of sticks". Then a reader knows what each point means.
:::

::: pitfall pit:drw-swap (The input goes across)
Ben plots the column "3 squares, 10 sticks" at $(10, 3)$. The input is the first coordinate, so it goes across. The output goes up. The point is $(3, 10)$.
:::

::: pitfall pit:drw-uneven (Uneven gaps)
Lan writes 0, 2, 4, 10, 16 on the line going up, with equal gaps. Then one square means 2 sticks in one place and 6 sticks in another, and the picture is wrong. All the gaps of a scale must stand for the same number.
:::

::: check chk:drw-table-to-points
1. Write the points of the table of "$\times 2$, then $+ 1$" for the inputs 1 to 4.
2. On a grid whose line going up has a step of 5, how many squares up is the point $(2, 15)$?
3. Plot the table of the cards of @ex:drw-plot-cards on squared paper.
:::
