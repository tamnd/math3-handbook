---
title: "Summary"
---

1. For a line $y = a + bx$, the residual of a point is $e_i = y_i - \hat{y}_i$, the observed value minus the predicted value. The residual sum of squares $\sum e_i^2$ measures the misses of the line.
2. Among the horizontal lines, the line $y = \bar{y}$ has the least residual sum of squares, equal to $n\sigma_y^2$.
3. The least-squares line has the slope $b = r\frac{\sigma_y}{\sigma_x}$ and passes through the point of the means $(\bar{x}, \bar{y})$. In z-scores it predicts $z_y = r z_x$.
4. When $|r| < 1$, the predicted value is closer to the mean in standard units than the given value. This regression effect needs no cause. Reading a cause into it is the regression fallacy.
5. The residuals of the least-squares line have the sum 0, are not correlated with $x$, and have the standard deviation $\sigma_e = \sigma_y\sqrt{1 - r^2}$.
6. The variance of $y$ splits into the variance of the predictions and the variance of the residuals. The share of the predictions is the coefficient of determination $r^2$.
7. A residual plot shows the residuals against $x$. A band with no pattern supports the line. A curve or a growing spread is a warning.
8. A prediction outside the range of the data is an extrapolation and can be badly wrong. To predict $x$ from $y$, use the second least-squares line, not the first line solved for $x$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\hat{y}$ | the value of $y$ that a line predicts | @sec:lsl-residuals |
| $e_i$ | the residual of the point $(x_i, y_i)$ | @sec:lsl-residuals |
| $\sigma_e$ | the standard deviation of the residuals | @sec:lsl-fit |
