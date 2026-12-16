---
title: Exercises
---

::: exercise exr:lsl-from-summary {level=1}
Some pairs have $\bar{x} = 20$, $\sigma_x = 4$, $\bar{y} = 50$, $\sigma_y = 6$ and $r = -0.6$. Find the least-squares line and the predicted $y$ for $x = 25$.
:::

::: exercise exr:lsl-residuals-small {level=1}
For the four points $(1, 3)$, $(2, 5)$, $(3, 4)$, $(4, 8)$ and the line $y = 1 + 1.5x$, find the predicted values, the residuals and the residual sum of squares.
:::

::: exercise exr:lsl-z {level=1}
Two variables have $r = 0.7$. Predict the z-score of $y$ for a point with the z-score of $x$ equal to (a) $-1.5$, (b) 2, (c) 0.
:::

::: exercise exr:lsl-share {level=1}
For each correlation, find the share of the variance of $y$ that the least-squares line explains, and the standard deviation of the residuals as a part of $\sigma_y$: (a) $r = 0.3$, (b) $r = -0.9$, (c) $r = 0.7$.
:::

::: exercise exr:lsl-extrapolate {level=1}
A line was fitted to the masses of babies from birth to 12 months. Which predictions are extrapolations? (a) The mass at 6 months. (b) The mass at 3 years. (c) The mass at 2 weeks. (d) The mass at 20 years.
:::

::: exercise exr:lsl-pattern {level=1}
Describe what each residual plot says about the line. (a) A band about 0 with no pattern. (b) A U shape: positive residuals at both ends, negative ones in the middle. (c) A band that gets wider from left to right.
:::

::: exercise exr:lsl-four-points {level=2}
Find the least-squares line of the four points of @exr:lsl-residuals-small and its residual sum of squares. Check that it is smaller than the sum of squares of the line $y = 1 + 1.5x$.
:::

::: exercise exr:lsl-five {level=2}
For the five pairs $(2, 9)$, $(4, 7)$, $(6, 8)$, $(8, 4)$, $(10, 2)$ of @exr:crr-five, find the least-squares line, the residuals, the residual sum of squares and $r^2$. Check the three parts of @thm:lsl-residuals.
:::

::: exercise exr:lsl-check-data {level=2}
Find the least-squares line of the four pairs $(1, 4)$, $(3, 2)$, $(5, 3)$, $(7, 1)$ of @chk:crr-coefficient, where $r = -0.8$.
:::

::: exercise exr:lsl-fahrenheit {level=2}
The drinks line is $y = a + bx$ with $x$ in degrees Celsius. Write the line for the temperature $t$ in degrees Fahrenheit, where $t = 1.8x + 32$. Find its slope and intercept for $a = -67.16$ and $b = 7.2455$.
:::

::: exercise exr:lsl-study-back {level=2}
For the five pupils of @ex:crr-study, find the least-squares line for predicting the hours from the score. Predict the hours of a pupil with 70 points, and compare with the value from solving $y = 46.5 + 4.5x$ for $x$.
:::

::: exercise exr:lsl-slope-sums {level=2}
Prove that the slope of the least-squares line is $b = \frac{\frac{1}{n} \sum x_i y_i - \bar{x}\bar{y}}{\sigma_x^2}$. Use it for the four points of @exr:lsl-residuals-small.
:::

::: exercise exr:lsl-add-trend {level=2}
Let the least-squares line of the pairs $(x_i, y_i)$ have the slope $b$. Prove that the pairs $(x_i, y_i + k x_i)$ have a least-squares line with the slope $b + k$.
:::

::: exercise exr:lsl-product {level=2}
Let $b_1$ be the slope of the line for predicting $y$ from $x$, and $b_2$ the slope of the line for predicting $x$ from $y$, in the form $\hat{x} = \bar{x} + b_2 (y - \bar{y})$. Prove that $b_1 b_2 = r^2$.
:::

::: exercise exr:lsl-tests-80 {level=2}
In @ex:lsl-tests, the line for the second test is $\hat{y} = 23.3 + 0.614x$, with $\bar{x} = 59.7$, $\sigma_x = 9.76$, $\bar{y} = 59.95$, $\sigma_y = 9.91$ and $r = 0.605$. Predict the second score of a pupil with 80 points in the first test in two ways: with the line, and with the z-scores.
:::

::: exercise exr:lsl-median {level=3}
For the list 1, 2, 10, let $T(c) = |1 - c| + |2 - c| + |10 - c|$. Prove that $T$ is least at $c = 2$, the median, and compare $T(2)$ with $T$ at the mean.
:::

::: exercise exr:lsl-origin {level=3}
Some lines must pass through the origin, such as the line between a mass and its price at a fixed price per kilogram. Prove that among the lines $y = bx$, the residual sum of squares is least for $b = \frac{\sum x_i y_i}{\sum x_i^2}$, when not all $x_i$ are 0.
:::

::: exercise exr:lsl-orthogonal {level=3}
Prove that the predicted values and the residuals of the least-squares line satisfy $\sum_{i=1}^{n} \hat{y}_i e_i = 0$.
:::

::: exercise exr:lsl-mean-point {level=3}
A line passes through the point of the means and has a slope $b$ different from the least-squares slope $b^*$. By how much is its residual sum of squares larger than that of the least-squares line? Use the formula for $Q(b)$ in the proof of @thm:lsl-line, and check it with the line of slope 2 in @fig:lsl-slope.
:::

::: exercise exr:lsl-galton {level=4 source=galton1886}
Galton found that the deviation of an adult child from the mean height was on average about two thirds of the deviation of the mean of the two parents [@galton1886]. Suppose that the mean of the two parents has the standard deviation $\frac{\sigma}{\sqrt{2}}$, where $\sigma$ is the standard deviation of the children (an assumption for this exercise). Find $r$. Then explain why the regression effect does not make the children less spread than the parents.
:::

## Talk about it

1. Explain to a friend why the best line uses squares of the residuals and not the residuals themselves. Use two lines with the residual sum 0.
2. A school gives extra lessons to the pupils with the lowest marks in a test. In the next test, these pupils do better on average. Does this prove that the lessons work? What would you compare with?
3. A study finds $r = 0.4$ between the hours of sleep and the marks of pupils. A newspaper says that "sleep explains 40% of the marks". Correct the sentence.
4. Project. Take real paired data, for example the arm spans and the heights of your class, or a data set from the free OpenIntro book [@diez2019]. Find the least-squares line, $r^2$ and the standard deviation of the residuals. Draw the residual plot and say whether a line is the right form.
