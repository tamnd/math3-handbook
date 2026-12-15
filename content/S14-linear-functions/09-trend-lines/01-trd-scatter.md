---
title: Scatter plots
---

A doctor measures the age and the height of many children. A shop writes down the temperature and the number of cold drinks it sells each day. In each case the data are pairs of numbers. To see how the two numbers in a pair go together, we draw each pair as a point.

## Points for pairs

::: definition def:trd-scatter (Scatter plot) {lean="none: a drawing of a data set, with one point in a coordinate plane for each pair of values"}
A **scatter plot** of a data set of pairs $(x, y)$ is a coordinate plane with one point for each pair. The points are not joined.
:::

In S6 a line graph joins its points in the order of time, such as the temperature at each hour. In a scatter plot the points have no order, so we do not join them. The axes of a scatter plot often start at a number other than 0, so that the points fill the drawing.

The points of a scatter plot can show a pattern. @fig:trd-patterns shows three patterns. The points can rise from left to right: a larger $x$ goes with a larger $y$. They can fall: a larger $x$ goes with a smaller $y$. Or they can show no trend.

::: figure fig:trd-patterns {fig=s14-trd-patterns width=0.95}
Three scatter plots. Left: the points rise, as height with arm span. Middle: the points fall, as the price of a used bike with its age. Right: the points show no trend, as the height of a student with the day of the month of their birthday.
:::

::: example ex:trd-arm (Arm span and height)
The eight students of the opening give a scatter plot that rises: a longer arm span goes with a greater height. The pattern is strong, since the points lie close to a line. But it is not a rule. The student with the arm span 162 cm is shorter than the student with the arm span 158 cm.
:::

::: example ex:trd-line-graph (A non-example: joining the points)
Bao joins the eight points of @fig:trd-opening from left to right, and gets a zigzag. This drawing suggests that the height goes down between the arm spans 158 and 162. But no student has an arm span between these values, and the zigzag says nothing new. A scatter plot keeps the points apart, and we look at the whole cloud.
:::

## The point of the means

The mean of a list of numbers is their sum divided by how many there are, as in S13. For a data set of pairs we take the mean of the first numbers and the mean of the second numbers.

For the eight students, the arm spans add up to 1296 and the heights also add up to 1296. Both means are $1296 \div 8 = 162$. So the point of the means is $(162, 162)$. It lies in the middle of the cloud of points. The next proposition says that it always lies inside the range of the data.

::: proposition prop:trd-middle (The mean lies in the middle)
Let $x_1, x_2, \dots, x_n$ be numbers, with least value $s$ and largest value $t$, and let $p$ be their mean. Then $s \le p \le t$.
:::

::: proof
Each number is at least $s$, so their sum is at least $n \times s$. Divide by $n$: $p \ge s$. Each number is at most $t$, so their sum is at most $n \times t$, and $p \le t$.
:::

So the point of the means $(p, q)$ lies inside the rectangle that holds all the points of the scatter plot. It can still be a point that is not in the data, as $(162, 162)$ is.

::: pitfall pit:trd-mean-point (The mean of the pairs)
Lan wants the point of the means of $(1, 5)$, $(2, 3)$ and $(6, 4)$. She adds all six numbers, $1 + 5 + 2 + 3 + 6 + 4 = 21$, and divides by 6. But the first numbers and the second numbers mean different things. Take the two means apart: $(1 + 2 + 6) \div 3 = 3$ and $(5 + 3 + 4) \div 3 = 4$. The point of the means is $(3, 4)$.
:::

::: check chk:trd-scatter
1. Do the points $(1, 3)$, $(2, 5)$, $(4, 6)$ and $(5, 10)$ rise or fall? Find their point of the means.
2. Five students give the hours they watch television on a school day and their score in a test out of 10: $(0, 9)$, $(1, 9)$, $(2, 7)$, $(3, 6)$, $(4, 4)$. Describe the pattern, and find the point of the means.
3. The first numbers of a data set are 3, 5, 6 and 10. Can their mean be 11? Explain.
4. Why do we not join the points of a scatter plot?
:::
