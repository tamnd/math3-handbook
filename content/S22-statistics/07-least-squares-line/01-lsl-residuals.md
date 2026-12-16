---
title: "Residuals"
---

A line $y = a + bx$ gives a value for each $x$. For a point $(x_i, y_i)$ of the data, the line gives the predicted value $\hat{y}_i = a + b x_i$, read "y hat". The point lies above the line, on it or below it. We measure the miss in the direction of $y$, because the line is meant to predict $y$.

## Residuals and their squares

::: definition def:lsl-residual (Residual and residual sum of squares)
Let $(x_1, y_1), \dots, (x_n, y_n)$ be pairs of values and let $y = a + bx$ be a line. The **residual** of the point $i$ is
$$ e_i = y_i - \hat{y}_i = y_i - (a + b x_i) . $$
The **residual sum of squares** of the line is $\sum_{i=1}^{n} e_i^2$.
:::

In S14 the residual was called the error of the point. A point above the line has a positive residual, and a point below it has a negative residual. In @fig:lsl-opening, the residuals are the vertical segments.

Why squares? In S14 we proved that the residuals add up to 0 exactly when the line passes through the point of the means (@prop:trd-means). So every line through $(\bar{x}, \bar{y})$ has the sum 0, the flat ones and the steep ones. The sum of the residuals cannot choose among them. Squares are never negative, so a positive and a negative residual cannot cancel. Squares also punish large misses more than small ones, and they lead to algebra that we can do with completing the square.

::: example ex:lsl-residuals (Residuals of two lines)
Take the five pupils of @ex:crr-study, with the hours $x = 1, 2, 3, 4, 5$ and the scores $y = 50, 55, 65, 60, 70$.

For the line $y = 50 + 4x$, the predicted values are 54, 58, 62, 66, 70. The residuals are $-4, -3, 3, -6, 0$, and the residual sum of squares is $16 + 9 + 9 + 36 + 0 = 70$.

For the line $y = 46.5 + 4.5x$, the predicted values are 51, 55.5, 60, 64.5, 69. The residuals are $-1, -0.5, 5, -4.5, 1$, and the residual sum of squares is $1 + 0.25 + 25 + 20.25 + 1 = 47.5$. The second line fits better. Section 2 shows that no line does better than 47.5.
:::

## The best constant

We start with the simplest lines, the horizontal lines $y = c$. They predict the same value $c$ for every point, whatever its $x$. Which $c$ is best?

::: proposition prop:lsl-constant (The mean is the best constant)
Let $y_1, \dots, y_n$ be a list with the mean $\bar{y}$ and the standard deviation $\sigma_y$. For every number $c$,
$$ \sum_{i=1}^{n} (y_i - c)^2 = n\sigma_y^2 + n(\bar{y} - c)^2 . $$
So the sum of squares is least exactly when $c = \bar{y}$, and its least value is $n\sigma_y^2$.
:::

::: proof
Write $y_i - c = (y_i - \bar{y}) + (\bar{y} - c)$ and square:
$$ (y_i - c)^2 = (y_i - \bar{y})^2 + 2(\bar{y} - c)(y_i - \bar{y}) + (\bar{y} - c)^2 . $$
Add over $i$ with @prop:sig-add, @prop:sig-factor and @prop:sig-constant. The first terms add up to $n\sigma_y^2$, by the definition of $\sigma_y$. The middle terms add up to $2(\bar{y} - c) \sum (y_i - \bar{y}) = 0$, since the deviations from the mean add up to 0 (@prop:zsc-mean-sd). The last term is the same for each $i$, so it adds up to $n(\bar{y} - c)^2$.

The first term $n\sigma_y^2$ does not depend on $c$. The second term is at least 0, and it is 0 exactly when $c = \bar{y}$. This is @prop:cs-least with the variable $c$, the vertex $h = \bar{y}$ and $k = n\sigma_y^2$.
:::

::: example ex:lsl-constant (The scores again)
The five scores have the mean 60 and the deviations $-10, -5, 5, 0, 10$. Their squares add up to 250, so $5\sigma_y^2 = 250$. By @prop:lsl-constant, the line $y = c$ has the residual sum of squares $250 + 5(c - 60)^2$. For $c = 55$ it is $250 + 125 = 375$. @fig:lsl-constant shows the parabola.
:::

::: figure fig:lsl-constant {fig=s22-lsl-constant width=1}
(a) The five scores with the horizontal line $y = 60$ and their residuals. (b) The residual sum of squares of the line $y = c$ is $250 + 5(c - 60)^2$, least at the mean $c = 60$.
:::

The proposition gives a new reason to use the mean: it is the single value that predicts a list best in the sense of squares. It also gives a new reading of the variance. The variance $\sigma_y^2$ is the mean squared residual of the best constant. The line $y = \bar{y}$ ignores $x$, so we use it as the baseline. A line that uses $x$ should do better than $n\sigma_y^2$.

::: pitfall pit:lsl-horizontal (Residuals are vertical)
A residual is the vertical distance from the point to the line, not the shortest distance. The shortest distance runs at a right angle to the line. With vertical distances, the line is the best for predicting $y$ from $x$. Section 5 shows that predicting $x$ from $y$ needs a different line.
:::

::: remark rem:lsl-median
If we add the sizes $|y_i - c|$ in place of the squares, the best constant is a median of the list, not the mean. @exr:lsl-median checks this for a short list. Squares are easier to handle with algebra, and they lead to the mean.
:::

::: check chk:lsl-residuals
For the four points $(0, 1)$, $(1, 3)$, $(2, 2)$, $(3, 6)$ and the line $y = 1 + x$, find the residuals and the residual sum of squares. Then find the best horizontal line and its residual sum of squares.
:::
