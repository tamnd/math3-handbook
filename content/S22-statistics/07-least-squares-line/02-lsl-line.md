---
title: "The least-squares line"
---

Now we let the line tilt. We look for the numbers $a$ and $b$ that make the residual sum of squares of $y = a + bx$ as small as possible. We do it in two steps: first the best intercept $a$ for a fixed slope $b$, then the best slope.

## The best intercept for a fixed slope

Fix the slope $b$. The residuals of $y = a + bx$ are
$$ e_i = (y_i - b x_i) - a . $$
So $a$ plays the role of the constant $c$ of @prop:lsl-constant, for the list $w_i = y_i - b x_i$. By @prop:sig-add and @prop:sig-factor, this list has the mean $\bar{w} = \bar{y} - b\bar{x}$. By @prop:lsl-constant, the best intercept is $a = \bar{y} - b\bar{x}$.

With this intercept, the line is $y = \bar{y} + b(x - \bar{x})$. It passes through the point of the means $(\bar{x}, \bar{y})$. So for every slope, the best line with that slope passes through the point of the means. Its residuals are
$$ e_i = (y_i - \bar{y}) - b(x_i - \bar{x}) . $$

## The best slope

::: theorem thm:lsl-line (The least-squares line)
Let $(x_1, y_1), \dots, (x_n, y_n)$ be pairs with $\sigma_x > 0$ and $\sigma_y > 0$, and let $r$ be their correlation coefficient. Among all lines $y = a + bx$, exactly one has the least residual sum of squares. It has
$$ b = r \, \frac{\sigma_y}{\sigma_x} , \qquad a = \bar{y} - b\bar{x} . $$
It passes through the point of the means, and its residual sum of squares is $n\sigma_y^2 (1 - r^2)$.
:::

::: proof
Let $S(a, b)$ be the residual sum of squares of the line $y = a + bx$, and let $b^* = r \frac{\sigma_y}{\sigma_x}$ and $a^* = \bar{y} - b^* \bar{x}$.

Step 1. By the first part of this section, $S(a, b) \ge S(\bar{y} - b\bar{x}, b)$ for all $a$ and $b$, with equality exactly when $a = \bar{y} - b\bar{x}$.

Step 2. Write $Q(b) = S(\bar{y} - b\bar{x}, b)$. Square the residuals $(y_i - \bar{y}) - b(x_i - \bar{x})$ and add, with @prop:sig-add and @prop:sig-factor:
$$ Q(b) = \sum (y_i - \bar{y})^2 - 2b \sum (x_i - \bar{x})(y_i - \bar{y}) + b^2 \sum (x_i - \bar{x})^2 . $$
The three sums are $n\sigma_y^2$, $n r \sigma_x \sigma_y$ (by @prop:crr-formula) and $n\sigma_x^2$. So
$$ Q(b) = n \left( \sigma_x^2 b^2 - 2 r \sigma_x \sigma_y \, b + \sigma_y^2 \right) . $$
Divide the bracket by $\sigma_x^2$ and complete the square with @thm:cs-complete:
$$ b^2 - 2 r \frac{\sigma_y}{\sigma_x} b + \frac{\sigma_y^2}{\sigma_x^2} = \left( b - r\frac{\sigma_y}{\sigma_x} \right)^2 + \frac{\sigma_y^2}{\sigma_x^2} (1 - r^2) . $$
Multiply back by $n\sigma_x^2$:
$$ Q(b) = n\sigma_x^2 (b - b^*)^2 + n\sigma_y^2 (1 - r^2) . $$
By @prop:cs-least, $Q(b) \ge n\sigma_y^2(1 - r^2)$, with equality exactly when $b = b^*$.

Step 3. For all $a$ and $b$, Steps 1 and 2 give $S(a, b) \ge Q(b) \ge Q(b^*) = S(a^*, b^*)$. If $S(a, b) = S(a^*, b^*)$, both inequalities are equalities. Then $b = b^*$ by Step 2, and $a = \bar{y} - b^* \bar{x} = a^*$ by Step 1. So the line $y = a^* + b^* x$ is the only best line. By Step 1, it passes through the point of the means.
:::

::: definition def:lsl-line (Least-squares line)
The line of @thm:lsl-line is the **least-squares line** of the pairs. Many books call it the regression line of $y$ on $x$.
:::

@fig:lsl-slope shows Step 2 for the five pupils. All the lines pass through the point of the means $(3, 60)$. The residual sum of squares is a parabola in the slope $b$, least at $b = 4.5$.

::: figure fig:lsl-slope {fig=s22-lsl-slope width=1}
(a) The five pupils and three lines through the point of the means, with the slopes 2, 4.5 and 7. (b) The residual sum of squares of the line through $(3, 60)$ with the slope $b$ is $10(b - 4.5)^2 + 47.5$.
:::

::: example ex:lsl-study (The line for the five pupils)
For the five pupils of @ex:crr-study, $r = 0.9$, $\sigma_x = \sqrt{2}$, $\sigma_y = 5\sqrt{2}$, $\bar{x} = 3$ and $\bar{y} = 60$. By @thm:lsl-line,
$$ b = 0.9 \cdot \frac{5\sqrt{2}}{\sqrt{2}} = 4.5 , \qquad a = 60 - 4.5 \cdot 3 = 46.5 . $$
The least-squares line is $y = 46.5 + 4.5x$: each extra hour of study goes with 4.5 more points, on average. Its residual sum of squares is $5 \cdot 50 \cdot (1 - 0.81) = 47.5$, as we found in @ex:lsl-residuals.
:::

::: example ex:lsl-drinks (The line for the drinks)
For the 12 days, $\bar{x} = 28.5$, $\sigma_x = 3.731$, $\bar{y} = 139.33$, $\sigma_y = 27.97$ and $r = 0.9662$. Then
$$ b = 0.9662 \cdot \frac{27.97}{3.731} = 7.25 , \qquad a = 139.33 - 7.2455 \cdot 28.5 = -67.2 . $$
The least-squares line is $y = -67.2 + 7.25x$. On a day of 30 degrees it predicts $-67.2 + 7.25 \cdot 30 = 150$ drinks, to the nearest whole number.
:::

## The line in z-scores

The least-squares line has a short form in z-scores. Subtract $\bar{y}$ from $\hat{y} = \bar{y} + r \frac{\sigma_y}{\sigma_x}(x - \bar{x})$ and divide by $\sigma_y$:
$$ \frac{\hat{y} - \bar{y}}{\sigma_y} = r \cdot \frac{x - \bar{x}}{\sigma_x} . $$
In words: the predicted z-score of $y$ is $r$ times the z-score of $x$. A day one standard deviation warmer than the mean is predicted to sell $r = 0.97$ standard deviations more than the mean. This form explains the slope: one standard deviation of $x$ goes with $r$ standard deviations of $y$, that is with $r\sigma_y$ units of $y$. Divide by the $\sigma_x$ units of $x$ to get the slope $r\frac{\sigma_y}{\sigma_x}$.

::: remark rem:lsl-formula
By @prop:crr-formula, $r \frac{\sigma_y}{\sigma_x} = \frac{\frac{1}{n} \sum x_i y_i - \bar{x}\bar{y}}{\sigma_x^2}$. This form of the slope needs no $\sigma_y$. For the five pupils it gives $\frac{189 - 180}{2} = 4.5$.
:::

::: pitfall pit:lsl-units (The slope has units)
The correlation $r$ has no unit, but the slope $b$ has the unit of $y$ per unit of $x$: drinks per degree, or points per hour. A change of units changes the slope. In degrees Fahrenheit, the drinks line rises by $\frac{7.25}{1.8} = 4.03$ drinks per degree, with the same $r$.
:::

::: check chk:lsl-line
For the adults of a town, the heights have the mean 170 cm and the standard deviation 8 cm (invented numbers). The masses have the mean 65 kg and the standard deviation 10 kg, and $r = 0.5$. Find the least-squares line for predicting the mass from the height, and the predicted mass of an adult of 180 cm.
:::
