---
title: "The least-squares line"
---

The shop of Chapter 6 sold more cold drinks on hotter days, with the correlation $r = 0.97$. The owner wants to know how many drinks to order for tomorrow, when the forecast says 30 degrees. In S14 we drew a trend line by eye. Two people draw two different lines and get two different answers. Which line is the best one, and in what sense?

::: figure fig:lsl-opening {fig=s22-lsl-opening width=0.6}
The 12 invented days of Chapter 6 with the least-squares line. Each vertical segment joins a point to the line. Its length, with a sign, is the residual of the point.
:::

This chapter answers the question. For each line we measure the vertical distances of the points from it, square them and add the squares. The best line makes this sum as small as possible. We find it by completing the square, as in S15, and need no calculus. The line in @fig:lsl-opening is this best line. It predicts about 150 drinks for a day of 30 degrees.

::: note {for=teachers}
Section 1 defines the residuals and the residual sum of squares, and proves that the best horizontal line is the mean. Section 2 finds the least-squares line: its slope is $r \frac{\sigma_y}{\sigma_x}$, and it passes through the point of the means. Section 3 explains the regression effect, which Galton found in the heights of parents and children. Section 4 proves that the line leaves the share $1 - r^2$ of the variance of $y$ unexplained, and uses residual plots to judge the form. Section 5 is about prediction, extrapolation and the second line for predicting $x$ from $y$. Students often think that the best line makes the sum of the residuals as small as possible. Ask them to find several lines with the sum 0.
:::

## Goals

After this chapter you can:

1. find the residuals and the residual sum of squares of a line, and prove that the best constant is the mean;
2. prove that the least-squares line has the slope $r \frac{\sigma_y}{\sigma_x}$ and passes through the point of the means, and compute it;
3. explain the regression effect with z-scores and spot the regression fallacy;
4. use $r^2$ and the standard deviation of the residuals to say how well the line fits, and read a residual plot;
5. predict with the line, and say when a prediction is an extrapolation;
6. tell the line for predicting $y$ from $x$ from the line for predicting $x$ from $y$.

## What you need

From Chapter 6 you need the correlation coefficient $r$ (@def:crr-r), its second formula (@prop:crr-formula) and its range (@thm:crr-range). From Chapter 5 you need the z-scores (@def:zsc-score). From S14 you need [[trend-line|trend lines]] and the errors of a line (@prop:trd-means). From S15 you need completing the square (@thm:cs-complete) and the least value of $a(x - h)^2 + k$ (@prop:cs-least). From S20 you need the rules for sums (@prop:sig-constant, @prop:sig-factor, @prop:sig-add).
