---
title: "Constant ratios and semi-log plots"
---

The savings account at the end of @sec:fit-differences grew by the same factor 1.1 each year, and its differences never settled. For growth of this kind we divide instead of subtracting. Then we take logarithms, which turn the division back into subtraction and the curve into a line.

## Constant ratios

::: proposition prop:fit-ratios (Exponential models from tables)
Let a table have equal steps $h$ and positive values $y_i$. Its points lie on the graph of an [[exponential-model|exponential model]] $y = a \cdot b^x$, with $a > 0$ and $b > 0$, exactly when all the ratios $\frac{y_{i+1}}{y_i}$ are the same number $r$. Then $b = r^{1/h}$ and $a = y_1 \, b^{-x_1}$.
:::

::: proof
If $y_i = a\,b^{x_i}$ for every $i$, then $\frac{y_{i+1}}{y_i} = \frac{a\,b^{x_i + h}}{a\,b^{x_i}} = b^h$ for every $i$.

Conversely, let all the ratios be $r$. Then the values form a [[geometric-sequence|geometric sequence]], and $y_i = y_1 r^{i-1}$. With $i - 1 = \frac{x_i - x_1}{h}$ and $b = r^{1/h}$, this is $y_i = y_1\,b^{x_i - x_1} = \left(y_1 b^{-x_1}\right) b^{x_i}$.
:::

So equal steps in $x$ that multiply $y$ by the same factor mean an exponential model, as equal steps that add the same amount mean a linear one. The differences of an exponential model show the same pattern again.

::: proposition prop:fit-exp-differences (Differences of an exponential)
Let a table have equal steps $h$ and $y_i = a\,b^{x_i}$. Then $y_{i+1} - y_i = (b^h - 1)\,y_i$. So the first differences are proportional to the values, and they form a geometric sequence with the same ratio $b^h$.
:::

::: proof
$y_{i+1} - y_i = a\,b^{x_i}\,b^h - a\,b^{x_i} = (b^h - 1)\,a\,b^{x_i} = (b^h - 1)\,y_i$. Each difference is the same multiple of a value, so the ratio of two neighbouring differences is the ratio $b^h$ of two neighbouring values.
:::

This is why the savings account had differences 100, 110, 121, each a tenth of a value, and why every row of differences repeats the growth of the row above.

## The semi-log plot

Ratios of measured values are never exactly equal. A picture shows at once whether they are close to equal, if we plot the right quantity.

::: definition def:fit-semilog (Semi-log plot)
Let $(x_1, y_1), \dots, (x_n, y_n)$ be data with every $y_i > 0$. The **semi-log plot** of the data is the plot of the points $(x_i, \log y_i)$. The horizontal axis has the ordinary scale, and the vertical axis carries $\log y$.
:::

Here $\log$ is the common [[logarithm|logarithm]], to the base 10, as in S18. If the vertical axis is marked with the values of $y$ at the heights $\log y$, the plot is the [[semi-log-graph|semi-log graph]] of S18, drawn on semi-log paper. The picture is the same, only the labels differ.

::: theorem thm:fit-semilog (Exponential models are lines in a semi-log plot)
Let $a > 0$ and $b > 0$. The points $(x, y)$ lie on the graph of $y = a \cdot b^x$ exactly when the points $(x, \log y)$ lie on the line $Y = mx + c$ with
$$ m = \log b, \qquad c = \log a. $$
Conversely, if the points $(x, \log y)$ lie on the line $Y = mx + c$, then $y = 10^c \cdot \left(10^m\right)^x$.
:::

::: proof
By the laws of the product and of the power, @thm:logl-product and @thm:logl-power, $\log\left(a\,b^x\right) = \log a + x \log b$. So $y = a\,b^x$ gives $\log y = mx + c$ with the stated $m$ and $c$. Conversely, $\log y = mx + c$ means $y = 10^{mx + c} = 10^c \cdot \left(10^m\right)^x$, by the definition of the logarithm and the laws of exponents.
:::

The line tells us the model. Its slope $m$ gives the growth factor $b = 10^m$ for each unit of $x$, and its height $c$ at $x = 0$ gives the starting value $a = 10^c$. A rising line, $m > 0$, means growth by $100(b - 1)$ per cent for each unit. The [[doubling-time|doubling time]] is the run in which the line rises by $\log 2$, so it is $\frac{\log 2}{m}$. A falling line, $m < 0$, means decay, with the [[half-life|half-life]] $\frac{\log 2}{-m}$.

## Population

::: example ex:fit-census (The United States, 1790 to 1860)
The censuses of the United States counted these populations, in millions [@forstall1996].

| year | 1790 | 1800 | 1810 | 1820 | 1830 | 1840 | 1850 | 1860 |
|---|---|---|---|---|---|---|---|---|
| $P$ | 3.929 | 5.308 | 7.240 | 9.638 | 12.866 | 17.069 | 23.192 | 31.443 |
| $\log P$ | 0.594 | 0.725 | 0.860 | 0.984 | 1.109 | 1.232 | 1.365 | 1.498 |

The ratios of neighbouring counts are $1.351$, $1.364$, $1.331$, $1.335$, $1.327$, $1.359$ and $1.356$. They are close to each other, so an exponential model is a good guess. Let $n$ be the number of decades after 1790. The line through the first and the last point of the semi-log plot has the slope
$$ m = \frac{1.498 - 0.594}{7} = 0.129 \text{ per decade}. $$
So $b = 10^{0.129} = 1.346$ per decade, and the model is $P = 3.929 \cdot 1.346^n$ million. Per year the factor is $1.346^{1/10} = 1.030$, a growth of 3 per cent a year. The doubling time is $\frac{0.301}{0.129} = 2.33$ decades, about 23 years.
:::

@fig:fit-census shows the semi-log plot. Every point lies within $0.015$ of the line, and a height of $0.015$ is a factor of $10^{0.015} = 1.035$. So every count lies within 4 per cent of the model.

::: figure fig:fit-census {fig=s24-fit-census width=0.85}
The semi-log plot of the population of the United States from 1790 to 1860, with the line through the first and the last point. Each decade the line rises by $0.129$, a factor of $1.346$.
:::

## Cooling

A cup of coffee at 90 degrees stands in a room at 20 degrees. A class reads its temperature $T$ every 5 minutes.

| $t$ (min) | 0 | 5 | 10 | 15 | 20 | 25 | 30 |
|---|---|---|---|---|---|---|---|
| $T$ | 90.0 | 79.6 | 70.4 | 63.1 | 56.4 | 51.2 | 46.5 |
| $T - 20$ | 70.0 | 59.6 | 50.4 | 43.1 | 36.4 | 31.2 | 26.5 |

The ratios of the temperatures are $0.884$, $0.884$, $0.896$, $0.894$, $0.908$ and $0.908$. They drift upwards, so $T$ itself does not follow an exponential model. That is no surprise: an exponential model with $b < 1$ decays towards 0, but the coffee cools towards the room temperature of 20 degrees. The excess $T - 20$ over the room has the ratios $0.851$, $0.846$, $0.855$, $0.845$, $0.857$ and $0.849$, all close to $0.85$.

::: example ex:fit-cooling (A model for the coffee)
The semi-log plot of the excess $E = T - 20$ has the heights $\log 70 = 1.845$ at $t = 0$ and $\log 26.5 = 1.423$ at $t = 30$. The line through them has the slope
$$ m = \frac{1.423 - 1.845}{30} = -0.0141 \text{ per minute}, $$
so $b = 10^{-0.0141} = 0.968$. The excess loses 3.2 per cent of itself each minute, and its half-life is $\frac{0.301}{0.0141} = 21$ minutes. The model is
$$ T = 20 + 70 \cdot 0.968^t. $$
At $t = 15$ it gives $63.0$ degrees, close to the measured value $63.1$.
:::

@fig:fit-cooling shows why the level matters. The logarithms of $T - 20$ lie on a line, and the logarithms of $T$ bend.

::: figure fig:fit-cooling {fig=s24-fit-cooling width=0.9}
(a) The temperatures of the coffee fall towards the room temperature, drawn dashed. (b) In the semi-log plot the points $(t, \log(T - 20))$ lie on a line, while the points $(t, \log T)$ bend and flatten.
:::

::: pitfall pit:fit-level (Subtract the level first)
A quantity that levels off at a value $L \ne 0$ is not exponential itself, but its distance $|y - L|$ from the level may be. Take the logarithm of $y - L$, not of $y$. In the same way, a semi-log plot has no place for values that are 0 or negative, as @pit:hlf-no-zero of S18 warns.
:::

::: check chk:fit-ratios
1. The table has $x = 0, 1, 2, 3$ and $y = 5, 15, 45, 135$. Find a model.
2. The table has $x = 0, 2, 4, 6$ and $y = 80, 20, 5, 1.25$. Find a model of the form $y = a \cdot b^x$.
3. A semi-log plot of some data lies on the line $\log y = 0.3 + 0.05x$. Find the model, the growth in per cent for each unit of $x$, and the doubling time.
4. Why did we subtract 20 from the temperatures of the coffee before we took logarithms?
:::
