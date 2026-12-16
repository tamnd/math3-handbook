---
title: Solutions
---

## Check yourself

::: answer chk:lsl-residuals
The predicted values are 1, 2, 3, 4, so the residuals are $0, 1, -1, 2$ and the residual sum of squares is $0 + 1 + 1 + 4 = 6$. The best horizontal line is $y = \bar{y} = 3$. Its residuals are $-2, 0, -1, 3$, with the sum of squares $4 + 0 + 1 + 9 = 14$.
:::

::: answer chk:lsl-line
The slope is $b = 0.5 \cdot \frac{10}{8} = 0.625$ kg per cm, and $a = 65 - 0.625 \cdot 170 = -41.25$. The line is $\hat{y} = -41.25 + 0.625x$. For 180 cm it predicts $-41.25 + 112.5 = 71.25$ kg.
:::

::: answer chk:lsl-regression
(a) The z-score is 2, so the predicted z-score is $0.5 \cdot 2 = 1$, that is 70 points. (b) The z-score is $-1.5$, the predicted z-score $-0.75$, that is 52.5 points. (c) By @prop:crr-swap and the second line, the predicted first score is also 70, not 80.
:::

::: answer chk:lsl-fit
(a) $r^2 = 0.64$, so 64%. (b) $\sigma_e = 15\sqrt{1 - 0.64} = 15 \cdot 0.6 = 9$. (c) The misses of the line grow with $x$. Predictions for large $x$ are less sure than the single number $\sigma_e$ suggests.
:::

::: answer chk:lsl-predict
(a) $-67.2 + 7.25 \cdot 26 = 121.3$, about 121 drinks. (b) No: 15 degrees is outside the range 22 to 35 of the data, so it is an extrapolation. (c) The line for predicting the temperature from the number of drinks, not the drinks line solved for $x$.
:::

## Exercises

::: solution exr:lsl-from-summary
$b = -0.6 \cdot \frac{6}{4} = -0.9$ and $a = 50 - (-0.9) \cdot 20 = 68$. The line is $\hat{y} = 68 - 0.9x$, and for $x = 25$ it predicts $68 - 22.5 = 45.5$.
:::

::: solution exr:lsl-residuals-small
The predicted values are 2.5, 4, 5.5, 7. The residuals are $0.5, 1, -1.5, 1$, and the residual sum of squares is $0.25 + 1 + 2.25 + 1 = 4.5$.
:::

::: solution exr:lsl-z
(a) $0.7 \cdot (-1.5) = -1.05$. (b) $0.7 \cdot 2 = 1.4$. (c) 0: a point at the mean of $x$ is predicted at the mean of $y$.
:::

::: solution exr:lsl-share
(a) $r^2 = 0.09$ and $\sqrt{0.91} = 0.95$. (b) $r^2 = 0.81$ and $\sqrt{0.19} = 0.44$. (c) $r^2 = 0.49$ and $\sqrt{0.51} = 0.71$. The sign of $r$ plays no role.
:::

::: solution exr:lsl-extrapolate
(b) and (d) are extrapolations: they lie outside the range from 0 to 12 months. (a) and (c) lie inside it.
:::

::: solution exr:lsl-pattern
(a) A line is a good form. (b) The relation is curved, so a curve fits better than a line. (c) The spread about the line grows with $x$, so predictions for large $x$ are less sure.
:::

::: solution exr:lsl-four-points
The means are $\bar{x} = 2.5$ and $\bar{y} = 5$. The deviations are $-1.5, -0.5, 0.5, 1.5$ and $-2, 0, -1, 3$. The products add up to $3 + 0 - 0.5 + 4.5 = 7$, and the squares of the $x$-deviations to 5. So $b = \frac{7}{5} = 1.4$ and $a = 5 - 1.4 \cdot 2.5 = 1.5$. The line is $y = 1.5 + 1.4x$. Its residuals are $0.1, 0.7, -1.7, 0.9$, with the sum of squares $0.01 + 0.49 + 2.89 + 0.81 = 4.2 < 4.5$.
:::

::: solution exr:lsl-five
From the solution of @exr:crr-five, $\sum (x_i - \bar{x})(y_i - \bar{y}) = -34$ and $\sum (x_i - \bar{x})^2 = 40$. So $b = -0.85$ and $a = 6 + 0.85 \cdot 6 = 11.1$. The line is $y = 11.1 - 0.85x$. The residuals are $-0.4, -0.7, 2, -0.3, -0.6$. Their sum is 0, and the residual sum of squares is $0.16 + 0.49 + 4 + 0.09 + 0.36 = 5.1$. Also $r^2 = 0.922^2 = 0.85$, and $n\sigma_y^2 (1 - r^2) = 34 \cdot 0.15 = 5.1$. The sum $\sum (x_i - \bar{x}) e_i = 1.6 + 1.4 + 0 - 0.6 - 2.4 = 0$.
:::

::: solution exr:lsl-check-data
Here $\sigma_x = \sqrt{5}$ and $\sigma_y = \frac{\sqrt{5}}{2}$, so $b = -0.8 \cdot \frac{1}{2} = -0.4$ and $a = 2.5 + 0.4 \cdot 4 = 4.1$. The line is $y = 4.1 - 0.4x$.
:::

::: solution exr:lsl-fahrenheit
From $t = 1.8x + 32$ we get $x = \frac{t - 32}{1.8}$. So $y = a + \frac{b}{1.8}(t - 32) = \left(a - \frac{32b}{1.8}\right) + \frac{b}{1.8} t$. The slope is $\frac{7.2455}{1.8} = 4.03$ drinks per degree Fahrenheit, and the intercept is $-67.16 - 128.81 = -195.97$.
:::

::: solution exr:lsl-study-back
The slope is $r \frac{\sigma_x}{\sigma_y} = 0.9 \cdot \frac{\sqrt{2}}{5\sqrt{2}} = 0.18$. The line is $\hat{x} = 3 + 0.18(y - 60)$. For 70 points it predicts $3 + 1.8 = 4.8$ hours. Solving $70 = 46.5 + 4.5x$ gives $x = 5.22$, farther from the mean 3.
:::

::: solution exr:lsl-slope-sums
By @thm:lsl-line and @prop:crr-formula, $b = r \frac{\sigma_y}{\sigma_x} = \frac{\frac{1}{n}\sum x_i y_i - \bar{x}\bar{y}}{\sigma_x \sigma_y} \cdot \frac{\sigma_y}{\sigma_x}$, which is the formula. For the four points, $\sum x_i y_i = 3 + 10 + 12 + 32 = 57$, so $b = \frac{14.25 - 12.5}{1.25} = 1.4$.
:::

::: solution exr:lsl-add-trend
By @exr:lsl-slope-sums, the new slope is $\frac{\frac{1}{n} \sum x_i (y_i + k x_i) - \bar{x}(\bar{y} + k\bar{x})}{\sigma_x^2}$. The numerator is $\left(\frac{1}{n} \sum x_i y_i - \bar{x}\bar{y}\right) + k\left(\frac{1}{n}\sum x_i^2 - \bar{x}^2\right)$. The second bracket is $\sigma_x^2$, by @prop:crr-formula with $y = x$ and @prop:crr-swap, or directly. So the new slope is $b + k$.
:::

::: solution exr:lsl-product
$b_1 = r \frac{\sigma_y}{\sigma_x}$ and $b_2 = r \frac{\sigma_x}{\sigma_y}$, so $b_1 b_2 = r^2$.
:::

::: solution exr:lsl-tests-80
With the line: $23.3 + 0.614 \cdot 80 = 72.4$. With z-scores: $z_x = \frac{80 - 59.7}{9.76} = 2.08$, so the predicted z-score is $0.605 \cdot 2.08 = 1.26$, and the score is $59.95 + 1.26 \cdot 9.91 = 72.4$.
:::

::: hint exr:lsl-median
Split into the intervals $c \le 1$, $1 \le c \le 2$, $2 \le c \le 10$ and $c \ge 10$. On each, $T$ is a linear function of $c$: for example $T(c) = 11 - c$ for $1 \le c \le 2$ and $T(c) = c + 7$ for $2 \le c \le 10$. So $T$ falls up to 2 and rises after it. $T(2) = 9$, while the mean $\frac{13}{3}$ gives $T = \frac{34}{3} = 11.3$.
:::

::: hint exr:lsl-origin
The sum is $\sum (y_i - b x_i)^2 = b^2 \sum x_i^2 - 2b \sum x_i y_i + \sum y_i^2$, a quadratic in $b$ with a positive leading coefficient. Complete the square, or use @thm:mm-quadratic-extreme. For the five pupils, $b = \frac{945}{55} = 17.2$.
:::

::: hint exr:lsl-orthogonal
Write $\hat{y}_i = \bar{y} + b(x_i - \bar{x})$. Then $\sum \hat{y}_i e_i = \bar{y} \sum e_i + b \sum (x_i - \bar{x}) e_i$. Both sums are 0 by @thm:lsl-residuals.
:::

::: hint exr:lsl-mean-point
By the proof of @thm:lsl-line, $Q(b) - Q(b^*) = n\sigma_x^2 (b - b^*)^2$. In @fig:lsl-slope, $n\sigma_x^2 = 10$ and $b^* = 4.5$, so the line of slope 2 has the residual sum of squares $47.5 + 10 \cdot 6.25 = 110$.
:::

::: hint exr:lsl-galton
The slope is $r$ times the standard deviation of the children over the standard deviation of the mean of the parents: $\frac{2}{3} = r \cdot \frac{\sigma}{\sigma / \sqrt{2}} = r\sqrt{2}$. So $r = \frac{2}{3\sqrt{2}} = 0.47$. For the spread, use @prop:lsl-split: the predictions have the variance $r^2 \sigma^2$, and the residuals add the variance $(1 - r^2)\sigma^2$.
:::
