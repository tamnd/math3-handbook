---
title: Semi-log graphs
---

A scientist measures a quantity at several times. Do the measurements follow an exponential model? On an ordinary graph the points lie on a curve, and many curves look alike. The logarithm turns the curve of an exponential model into a straight line, and a straight line is easy to recognize and to measure.

## Exponential data on a straight line

::: proposition prop:hlf-straight (The logarithm of an exponential model)
Let $Q(t) = a \cdot b^t$ with $a > 0$ and $b > 0$. Then for every $t$,
$$ \log Q(t) = \log a + t \log b, $$
so the points $(t, \log Q(t))$ lie on the line with the slope $m = \log b$ and the intercept $c = \log a$. Conversely, if $\log Q(t) = m t + c$ for every $t$, then $Q(t) = 10^c \cdot \left(10^m\right)^t$.
:::

::: proof
By the law of the product and the law of the power (@thm:logl-product, @thm:logl-power), $\log\left(a \, b^t\right) = \log a + \log b^t = \log a + t \log b$. Conversely, if $\log Q(t) = mt + c$, then by the definition of the common logarithm, $Q(t) = 10^{mt + c} = 10^c \cdot 10^{mt} = 10^c \cdot \left(10^m\right)^t$, by the laws of exponents (@thm:rexp-laws).
:::

@fig:hlf-semilog-pair shows the model $Q(t) = 50 \cdot 1.5^t$ twice. On the left the vertical axis carries $Q$, and the graph is a curve. On the right it carries $\log Q$, and the graph is a line with the slope $\log 1.5 \approx 0.176$.

::: figure fig:hlf-semilog-pair {fig=s18-hlf-semilog-pair width=1}
(a) The points of $Q(t) = 50 \cdot 1.5^t$ for $t = 0, 1, \ldots, 8$ on an ordinary graph. (b) The same points with the height $\log Q$. They lie on the line $y = 1.699 + 0.176\,t$.
:::

## Semi-log paper

Scientists do not compute $\log Q$ for each point. They use paper with a special scale on the vertical axis.

::: definition def:hlf-semi-log-graph (Semi-log graph)
A **semi-log graph** puts the point with the value $Q$ at the height $\log Q$, but marks the axis with $Q$. The horizontal axis has the usual scale. Paper with this grid is called semi-log paper.
:::

On a semi-log graph, the marks 1, 10, 100 and 1000 are at equal distances, because their logarithms are 0, 1, 2 and 3 (@fig:hlf-semilog-paper). Each step of the same length multiplies by 10, and each step of the length $\log 2 \approx 0.301$ multiplies by 2. Between 1 and 10, the mark 2 is at 0.301 of the step, the mark 5 at 0.699, and the marks crowd together toward 10.

::: figure fig:hlf-semilog-paper {fig=s18-hlf-semilog-paper width=0.75}
Semi-log paper for the values from 1 to 1000. The lines of the grid are at $1, 2, \ldots, 9, 10, 20, \ldots$, and the numbered lines 1, 10, 100 and 1000 are at equal distances. The dots are a culture that doubles every hour, from 3 cells to 768 cells. They lie on a line that rises by $\log 2$ each hour.
:::

By @prop:hlf-straight, the slope of the line on a semi-log graph gives the factor of growth $b = 10^m$. A rise of $\log 2$ is a doubling, so we read the doubling time and the half-life from the slope:
$$ T = \frac{\log 2}{m} \ \text{ if } m > 0, \qquad H = \frac{\log 2}{-m} \ \text{ if } m < 0. $$

::: pitfall pit:hlf-no-zero (There is no 0 on a semi-log axis)
A semi-log axis has no mark for 0 and no marks for negative numbers. They have no logarithm. The axis goes down from 1 to 0.1, 0.01, 0.001 and further, without an end. If a measurement is 0, we cannot draw it on semi-log paper, and an exponential model does not fit it.
:::

## Fitting a model to data

Real data are not exactly on a line. We draw a [[trend-line]] through the points on the semi-log graph, and then read the model from the line.

::: example ex:hlf-dice (A half-life with dice)
A class throws 200 dice. After each throw they take away the dice that show a 6, and they throw the rest again. The counts after the throws $n = 0, 1, \ldots, 12$ are 200, 166, 141, 118, 99, 80, 69, 57, 45, 38, 33, 26 and 21. Find a model and the half-life.

@fig:hlf-dice shows the counts on a semi-log graph. The points lie near a line, so an exponential model fits. Two points of the line drawn by eye are $(0, \log 200) = (0, 2.30)$ and $(12, 1.33)$. The slope is $m = \frac{1.33 - 2.30}{12} \approx -0.081$, so $b = 10^{-0.081} \approx 0.830$ and $N(n) \approx 200 \cdot 0.830^n$. The half-life is $H = \frac{0.301}{0.081} \approx 3.7$ throws.
:::

::: figure fig:hlf-dice {fig=s18-hlf-dice width=0.85}
The counts of dice in @ex:hlf-dice on a semi-log graph, with the trend line drawn by eye. The line falls by $\log 2$ in about 3.7 throws, so the number of dice halves in each 3.7 throws.
:::

Each die shows a 6 with the probability $\frac16$, so we expect that $\frac56$ of the dice stay after each throw. The theory gives $b = \frac56 \approx 0.833$ and $H = \frac{\log 2}{\log 1.2} \approx 3.80$ throws, close to the measured values. Like radioactive atoms, each die can go at any throw, but the half-life of a large group is fixed.

::: remark rem:hlf-not-straight (When the points bend)
If the points on a semi-log graph bend, the model is not exponential. Linear growth $Q = 10 + 5t$ gives a curve that bends down on a semi-log graph, because each step of 5 multiplies by a smaller factor. Chapter 11 also puts the horizontal axis on a logarithmic scale.
:::

::: check chk:hlf-semi-log
1. On semi-log paper, how far above the line 1 is the line 3, in steps of a factor 10? And the line 30?
2. A line on a semi-log graph passes through $(0, 40)$ and $(5, 640)$, in the values of $Q$. Find the model and the doubling time.
3. The points $(t, \log Q)$ of a set of data lie on the line $y = 3 - 0.15\,t$. Find the model and the half-life.
4. Why does the curve $Q = 2^t + 100$ not give a straight line on a semi-log graph?
:::
