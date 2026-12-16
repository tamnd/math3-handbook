---
title: "How well does the line fit?"
---

Every list of pairs with $\sigma_x > 0$ has a least-squares line, even a round cloud or the points of a parabola. So we need ways to say how well the line fits. This section measures the size of the residuals and looks at their pattern.

## The residuals of the best line

::: theorem thm:lsl-residuals (The residuals of the least-squares line)
Let $e_1, \dots, e_n$ be the residuals of the least-squares line of pairs with $\sigma_x > 0$ and $\sigma_y > 0$. Then:

1. the residuals add up to 0, so their mean is 0;
2. $\sum_{i=1}^{n} (x_i - \bar{x}) e_i = 0$;
3. the mean of the $e_i^2$ is $\sigma_y^2 (1 - r^2)$, so the standard deviation of the residuals is $\sigma_e = \sigma_y \sqrt{1 - r^2}$.
:::

::: proof
By @sec:lsl-line, $e_i = (y_i - \bar{y}) - b(x_i - \bar{x})$ with $b = r\frac{\sigma_y}{\sigma_x}$.

1. The deviations of $y$ and of $x$ add up to 0, so $\sum e_i = 0 - b \cdot 0 = 0$.

2. By @prop:sig-add, @prop:sig-factor and @prop:crr-formula,
$$ \sum (x_i - \bar{x}) e_i = \sum (x_i - \bar{x})(y_i - \bar{y}) - b \sum (x_i - \bar{x})^2 = n r \sigma_x \sigma_y - r\frac{\sigma_y}{\sigma_x} \cdot n\sigma_x^2 = 0 . $$

3. By @thm:lsl-line, $\sum e_i^2 = n\sigma_y^2(1 - r^2)$. Divide by $n$. The mean of the residuals is 0 by part 1, so the mean of their squares is their variance.
:::

Part 2 says that the residuals have no linear association with $x$: if $\sigma_e > 0$, their correlation with $x$ is 0, by @prop:crr-formula. The line has taken out all the linear trend. What is left has no trend.

Part 3 gives the size of a typical miss. For the drinks, $\sigma_e = 27.97 \sqrt{1 - 0.9662^2} = 7.2$ drinks. For the five pupils, $\sigma_e = 5\sqrt{2} \cdot \sqrt{0.19} = 3.08$ points.

## The share of the variance

::: definition def:lsl-r2 (Coefficient of determination)
The **coefficient of determination** of the least-squares line is
$$ 1 - \frac{\text{residual sum of squares of the line}}{\text{residual sum of squares of the line } y = \bar{y}} . $$
:::

The line $y = \bar{y}$ is the best line that does not use $x$, with the residual sum of squares $n\sigma_y^2$ (@prop:lsl-constant). The least-squares line has $n\sigma_y^2(1 - r^2)$. So the coefficient of determination is
$$ 1 - \frac{n\sigma_y^2 (1 - r^2)}{n\sigma_y^2} = r^2 . $$
It is the share of the variance of $y$ that the line explains with $x$, and $1 - r^2$ is the share left in the residuals.

::: proposition prop:lsl-split (The variance splits in two)
The predicted values $\hat{y}_i$ of the least-squares line have the mean $\bar{y}$ and the variance $r^2 \sigma_y^2$. So
$$ \sigma_y^2 = r^2 \sigma_y^2 + \sigma_y^2 (1 - r^2) , $$
the variance of the predictions plus the variance of the residuals.
:::

::: proof
Here $\hat{y}_i = \bar{y} + b(x_i - \bar{x})$. The deviations of $x$ add up to 0, so the mean of the $\hat{y}_i$ is $\bar{y}$. Their deviations are $b(x_i - \bar{x})$, so by @prop:sig-factor their variance is $b^2 \sigma_x^2 = r^2 \frac{\sigma_y^2}{\sigma_x^2} \sigma_x^2 = r^2 \sigma_y^2$. By @thm:lsl-residuals, the residuals have the variance $\sigma_y^2 (1 - r^2)$. The two add up to $\sigma_y^2$.
:::

::: example ex:lsl-r2 (The share for the drinks)
For the drinks, $r^2 = 0.9662^2 = 0.934$. The temperature explains about 93% of the variance of the sales. The residual sum of squares is 623.6, against $12 \cdot 27.97^2 = 9390.7$ for the line $y = \bar{y}$. For the two tests of @ex:lsl-tests, $r^2 = 0.37$: the first test explains only about a third of the variance of the second.
:::

::: pitfall pit:lsl-r2 (r squared is smaller than r)
A correlation of 0.5 sounds like half, but it explains only $0.5^2 = 25\%$ of the variance. The standard deviation of the residuals is $\sqrt{1 - 0.25} = 0.87$ of $\sigma_y$. So a correlation of 0.5 shrinks the typical error of a prediction by only 13%.
:::

## Residual plots

The numbers $r^2$ and $\sigma_e$ say how large the residuals are. They do not say whether a line is the right form. For this we plot the residuals.

::: definition def:lsl-residual-plot (Residual plot)
A **residual plot** of a line is the scatter plot of the points $(x_i, e_i)$: each $x$-value with the residual of its point.
:::

By @thm:lsl-residuals, the residuals of the least-squares line have the mean 0 and no linear association with $x$. When a line is the right form, the residual plot is a band about 0 with no pattern. A curve, a fan that widens, or a single far point in the residual plot is a warning. @fig:lsl-residuals shows a good plot and a bad one.

::: figure fig:lsl-residuals {fig=s22-lsl-residuals width=1}
The residual plots of the sets I and II of Anscombe [@anscombe1973] for their common line $y = 3 + 0.5x$. Set I has no pattern. The residuals of set II follow an arch, so a curve fits set II better than a line.
:::

::: example ex:lsl-anscombe (Two sets with the same line)
The sets I and II of @fig:crr-anscombe have the same least-squares line $y = 3 + 0.5x$ and the same $r^2 = 0.816^2 = 0.67$. @fig:lsl-residuals shows their residual plots. For set I, the residuals scatter above and below 0 at all $x$. For set II, they are negative at both ends and positive in the middle. The line misses in a regular way, so a line is the wrong form for set II.
:::

::: check chk:lsl-fit
The least-squares line of some pairs has $r = -0.8$ and $\sigma_y = 15$. (a) What share of the variance of $y$ does the line explain? (b) Find the standard deviation of the residuals. (c) The residual plot shows a fan: small residuals for small $x$, large ones for large $x$. What does this say?
:::
