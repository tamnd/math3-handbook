---
title: Drawing a trend line
---

The points of the arm spans and the heights lie close to a line, but no line passes through all of them. We want one line that follows the pattern. Different people may draw slightly different lines by eye. In this section we say what a good line is, and we give a method that always gives the same line.

## Trend lines

::: definition def:trd-line (Trend line) {lean="none: a line drawn to follow the pattern of the points of a scatter plot, judged by eye or by a method"}
A **trend line** of a scatter plot is a line that follows the pattern of its points. It runs through the middle of the cloud, with about as many points above it as below it.
:::

A trend line is a line, so it has an equation $y = mx + b$. Its slope tells how fast $y$ grows with $x$ along the pattern. Its equation turns the pattern into a rule that we can compute with.

## The method of two groups

1. Sort the points by $x$, and split them into a left group and a right group of the same size.
2. Find the point of the means of each group.
3. Draw the line through these two points, and find its equation as in Chapter 4.

::: proposition prop:trd-groups (The line of two groups)
Let $2k$ points be split into two groups of $k$ points each. Let $A = (p_1, q_1)$ and $B = (p_2, q_2)$ be the points of the means of the groups, with $p_1 \neq p_2$. Then the line through $A$ and $B$ passes through the point of the means of all $2k$ points.
:::

::: proof
The first numbers of the left group add up to $kp_1$, and those of the right group add up to $kp_2$. So the mean of all the first numbers is $p = \frac{kp_1 + kp_2}{2k} = \frac{p_1 + p_2}{2}$. In the same way, $q = \frac{q_1 + q_2}{2}$.

The line through $A$ and $B$ has the slope $m = \frac{q_2 - q_1}{p_2 - p_1}$ and the equation $y = q_1 + m(x - p_1)$. At $x = p$ it gives
$$q_1 + m \times \frac{p_2 - p_1}{2} = q_1 + \frac{q_2 - q_1}{2} = \frac{q_1 + q_2}{2} = q.$$
So the point $(p, q)$ is on the line.
:::

The point of the means is the midpoint of $A$ and $B$. @fig:trd-groups shows the method for the eight students.

::: figure fig:trd-groups {fig=s14-trd-groups width=0.6}
The left group of four students has the point of the means $A = (156, 156)$, and the right group has $B = (168, 168)$. The trend line through $A$ and $B$ is $y = x$. It passes through the point of the means of all eight students, $M = (162, 162)$.
:::

::: example ex:trd-groups (Arm span and height)
Find a trend line for the eight students by the method of two groups.

Step 1. The left group has the arm spans 150, 154, 158 and 162. The right group has 164, 166, 168 and 174.

Step 2. In the left group, the arm spans add up to 624 and the heights $152 + 154 + 160 + 158 = 624$. So $A = (156, 156)$. In the right group, the arm spans add up to 672 and the heights $163 + 170 + 166 + 173 = 672$. So $B = (168, 168)$.

Step 3. The slope is $\frac{168 - 156}{168 - 156} = 1$, and the line is $y = 156 + 1 \times (x - 156)$, that is, $y = x$.

The trend line says that the height is about the arm span. By @prop:trd-groups it passes through $(162, 162)$. Three points lie above it, four lie below it, and one lies on it.
:::

::: example ex:trd-bad-line (A non-example: a line through two points at the end)
Tuan draws the line through the two leftmost points, $(150, 152)$ and $(154, 154)$. Its slope is $\frac{2}{4} = \frac{1}{2}$, and its equation is $y = \frac{1}{2}x + 77$. At $x = 174$ it gives 164, but the tallest student is 173 cm. Of the other six points, five lie above this line and one lies on it. It passes through two data points, but it does not follow the pattern, so it is not a trend line.
:::

::: pitfall pit:trd-origin (Not through the origin)
Mai draws her trend line from the point $(0, 0)$, as if every line starts there. But the data are near $x = 160$, far from 0, and the line must follow the points there. The trend line need not pass through the origin. Its intercept $b$ comes from the data, by the method of two groups.
:::

::: check chk:trd-line
1. Find the trend line of the points $(1, 2)$, $(2, 4)$, $(3, 3)$, $(4, 6)$, $(5, 6)$ and $(6, 9)$ by the method of two groups.
2. Check that your line in Question 1 passes through the point of the means of the six points.
3. Lan draws a line with all eight points of the students above it. Is it a trend line? Explain.
4. The two groups of a data set have the points of the means $(2, 10)$ and $(8, 4)$. Find the trend line, and use it to estimate $y$ at $x = 5$.
:::
