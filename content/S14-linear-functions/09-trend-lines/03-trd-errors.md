---
title: How good is a trend line?
---

No trend line passes through all the points of real data. Each point is a little above or below the line. To judge a line, we measure how far each point is from it, in the direction of $y$. In this section we add up these distances with their signs, and we find which lines give the sum 0.

## The error of a point

Let $y = mx + b$ be a trend line, and let $(x_i, y_i)$ be a point of the data. The line gives the estimate $mx_i + b$ at $x_i$. The error of the point is the data value minus the estimate:
$$e_i = y_i - (mx_i + b).$$
The error is positive when the point lies above the line, and negative when it lies below. Its size is the vertical distance from the point to the line. @fig:trd-errors shows the errors of the eight students for the line $y = x$.

::: figure fig:trd-errors {fig=s14-trd-errors width=0.6}
The trend line $y = x$ and the eight students. A vertical segment joins each point to the line. Its length is the size of the error. The errors are $2, 0, 2, -4, -1, 4, -2, -1$, and they add up to 0.
:::

::: example ex:trd-errors (The errors of y = x)
For the line $y = x$, the estimate at each arm span is the arm span itself. The student with the arm span 150 cm and the height 152 cm has the error $152 - 150 = 2$. The student with the arm span 162 cm and the height 158 cm has the error $158 - 162 = -4$. All eight errors are
$$2, \quad 0, \quad 2, \quad -4, \quad -1, \quad 4, \quad -2, \quad -1.$$
Their sum is $8 - 8 = 0$. The positive errors balance the negative errors.
:::

## When the errors add up to 0

The sum 0 in the example is not luck. The next proposition says exactly when it happens.

::: proposition prop:trd-means (Errors that add up to 0)
Let $(x_1, y_1), \dots, (x_n, y_n)$ be points with the point of the means $(p, q)$. For the line $y = mx + b$, the sum of the errors is
$$e_1 + e_2 + \dots + e_n = n \times (q - (mp + b)).$$
So the errors add up to 0 exactly when the line passes through the point of the means.
:::

::: proof
The sum of the errors is $(y_1 + \dots + y_n) - m(x_1 + \dots + x_n) - nb$. The sum of the $y_i$ is $nq$, and the sum of the $x_i$ is $np$, by the definition of the means. So the sum of the errors is $nq - mnp - nb = n(q - (mp + b))$. Since $n$ is not 0, this is 0 exactly when $q = mp + b$, that is, when $(p, q)$ is on the line.
:::

With @prop:trd-groups, this shows that the line of two groups always has errors that add up to 0. Another line through $(162, 162)$, such as $y = \frac{1}{2}x + 81$, has the same property. A line that misses the point of the means does not. For the line $y = x + 2$, each error is 2 less than for $y = x$, so the sum is $-16$. This agrees with the proposition: $8 \times (162 - 164) = -16$.

::: example ex:trd-flat (A non-example: the sum 0 is not enough)
Bao takes the horizontal line $y = 162$ through the point of the means. Its errors are
$$-10, \quad -8, \quad -2, \quad -4, \quad 1, \quad 8, \quad 4, \quad 11,$$
and they add up to 0 too. But Bao's line ignores the pattern: it says that every student is about 162 cm tall, whatever the arm span. The sizes of its errors add up to 48, while those of $y = x$ add up to 16. A good trend line passes through the point of the means and also has small errors.
:::

::: pitfall pit:trd-sign (The sign of an error)
Tuan computes the error of the point $(162, 158)$ for the line $y = x$ as $162 - 158 = 4$. But the error is the data value minus the estimate, $158 - 162 = -4$. The point lies below the line, so the error is negative. With the wrong sign, the sum of the errors is no longer 0, and the check of @prop:trd-means fails.
:::

::: check chk:trd-errors
1. Find the errors of the points $(1, 4)$, $(2, 4)$ and $(3, 7)$ for the line $y = 2x + 1$. What is their sum?
2. The points $(1, 3)$, $(3, 4)$ and $(5, 8)$ have the point of the means $(3, 5)$. Without the single errors, find the sum of the errors for the line $y = x + 1$.
3. A data set has the point of the means $(4, 10)$. For which $b$ do the errors of the line $y = 2x + b$ add up to 0?
4. For the points $(1, 1)$, $(2, 5)$ and $(3, 9)$, compare the lines $y = 5$ and $y = 4x - 3$. Which is the better trend line?
:::
