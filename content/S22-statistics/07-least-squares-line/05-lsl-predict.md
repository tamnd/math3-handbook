---
title: "Prediction"
---

The least-squares line was built to predict $y$ from $x$. In this section we say how to use it well: inside the range of the data, for averages rather than for single cases, and in the right direction.

## Predicting inside the data

To predict $y$ for a new value of $x$, we put $x$ into the line: $\hat{y} = a + bx$. The prediction is a mean, not a promise. For a day of 30 degrees, the drinks line predicts 150 drinks. On the days of the data, the actual sales missed the line by $\sigma_e = 7.2$ drinks in a typical case. So the owner can expect about 150 drinks, give or take 7 or so.

The line describes the data it came from. A line from one shop, one school or one year may not hold for another. The owner can use the line for the same shop in the next summer. It says little about a shop in another town.

## Outside the data

::: definition def:lsl-extrapolation (Extrapolation)
An **extrapolation** is a prediction from a line for a value of $x$ outside the range of the $x$-values of the data.
:::

The data say nothing about the form of the relation outside their range. A line that fits well from 22 to 35 degrees may bend, stop or turn at other temperatures.

::: example ex:lsl-cold (A cold day)
The drinks line is $y = -67.2 + 7.25x$. For a day of 0 degrees it predicts $-67$ drinks, which is impossible. For 45 degrees it predicts 259 drinks, but on such a day the shop may run out of drinks or close. @fig:lsl-extrapolate shows the line inside the data and outside them.
:::

::: figure fig:lsl-extrapolate {fig=s22-lsl-extrapolate width=0.6}
The drinks line, solid from 22 to 35 degrees, where the data are, and dashed outside. At 0 degrees it predicts $-67$ drinks.
:::

::: pitfall pit:lsl-time (Lines through time)
A line through the heights of a child from 2 to 10 years old rises by about 6 cm a year. It predicts more than 3 metres at 40 years. Trends over time are a common source of extrapolation errors, because growth slows, prices jump and habits change.
:::

## The second line

So far we predicted $y$ from $x$. To predict $x$ from $y$, we swap the roles. The correlation does not change (@prop:crr-swap), so by @thm:lsl-line the best line for predicting $x$ is
$$ \hat{x} = \bar{x} + r \frac{\sigma_x}{\sigma_y} (y - \bar{y}) . $$
It also passes through the point of the means. But it is a different line, because it makes the horizontal residuals small, not the vertical ones.

::: proposition prop:lsl-two-lines (The two lines)
Let $0 < |r| < 1$. In the plane with $x$ across and $y$ up, the line for predicting $y$ from $x$ has the slope $r \frac{\sigma_y}{\sigma_x}$, and the line for predicting $x$ from $y$ has the slope $\frac{1}{r} \frac{\sigma_y}{\sigma_x}$. The two lines meet at the point of the means and nowhere else.
:::

::: proof
The first slope is @thm:lsl-line. For the second line, solve $x = \bar{x} + r \frac{\sigma_x}{\sigma_y}(y - \bar{y})$ for $y$: $y = \bar{y} + \frac{1}{r} \frac{\sigma_y}{\sigma_x} (x - \bar{x})$. Both lines pass through $(\bar{x}, \bar{y})$. The quotient of the slopes is $r^2 \ne 1$, so the slopes differ, and two lines with different slopes meet in one point only.
:::

@fig:lsl-two-lines shows the two lines for the tests of @ex:lsl-tests.

::: figure fig:lsl-two-lines {fig=s22-lsl-two-lines width=0.6}
The two tests of @ex:lsl-tests. The solid line predicts the second test from the first, with the slope 0.61. The dashed line predicts the first test from the second; in this plot it has the slope 1.68. They meet at the point of the means.
:::

::: example ex:lsl-backwards (Predicting the first test)
For the two tests, the line for the second test is $\hat{y} = 23.3 + 0.614x$, and the line for the first test is $\hat{x} = 24.0 + 0.596y$. A pupil has 70 points in the second test. The second line predicts $24.0 + 0.596 \cdot 70 = 65.7$ points in the first test. If we solve the first line for $x$ instead, we get $\frac{70 - 23.3}{0.614} = 76.1$, which ignores the regression effect.
:::

::: pitfall pit:lsl-invert (Do not solve the line backwards)
The line for predicting $y$ from $x$ does not predict $x$ from $y$. Solving it for $x$ uses the flat line in the wrong direction, and the prediction lands too far from the mean of $x$. Use the second line.
:::

## One point can move the line

The least-squares line uses the same sums as $r$, so the far points of @sec:crr-limits also move the line. In set IV of @fig:crr-anscombe, one point decides the whole slope. A point far from $\bar{x}$ pulls the line hardest, because it has a large lever: a change of its $y$ by $d$ changes the slope by $\frac{d (x_i - \bar{x})}{n\sigma_x^2}$. Report the line with and without such a point.

::: remark rem:lsl-more
Real studies often use several explaining variables, such as the temperature and the day of the week for the drinks. The least-squares idea is the same, and A1 solves it with matrices. S22 stays with one explaining variable.
:::

::: check chk:lsl-predict
The drinks line is $y = -67.2 + 7.25x$, from days of 22 to 35 degrees. (a) Predict the sales for 26 degrees. (b) Is a prediction for 15 degrees safe? Why? (c) The owner wants to know which temperature goes with 180 drinks. Which line should the owner use?
:::
