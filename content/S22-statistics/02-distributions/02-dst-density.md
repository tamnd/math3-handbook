---
title: "Histograms on a density scale"
---

From May to September 1973, a station in New York measured the ozone in the air each afternoon, in parts per billion (ppb). We have readings for 116 days [@chambers1983]. Most readings are low, but a few are much higher. So it is natural to group them in narrow classes where the data is dense and in wide classes where it is thin. The table uses the classes 0 to 20, 20 to 40, 40 to 60, 60 to 100 and 100 to 170.

| Ozone (ppb) | 0 to 20 | 20 to 40 | 40 to 60 | 60 to 100 | 100 to 170 |
| --- | --- | --- | --- | --- | --- |
| Frequency | 33 | 37 | 15 | 24 | 7 |
| Percent | 28.4 | 31.9 | 12.9 | 20.7 | 6.0 |

## The trouble with unequal classes

If we draw these frequencies as the heights of the bars, we get @fig:dst-unequal (a). The bar from 60 to 100 looks as large as the first two bars together, and the bar from 100 to 170 looks larger than the bar from 40 to 60. But only 7 days lie above 100, and 15 days lie from 40 to 60. The eye judges a bar by its area, and a wide class gets a large area even when its values are spread thin. In S13 all classes had the same width, so the area of each bar was in proportion to its frequency (@prop:dph-area). With unequal widths this fails.

::: figure fig:dst-unequal {fig=s22-dst-unequal width=1}
The ozone readings of 116 days in New York in 1973 [@chambers1983]. (a) The counts drawn as heights make the wide classes look too large. (b) On a density scale the area of each bar is its percent. The shaded area, from 30 to 50 ppb, is about 22% of the total.
:::

## The density scale

The cure is to choose the heights so that the areas are right.

::: definition def:dst-density (Density scale)
In a histogram on a **density scale**, the height of the bar over a class is the relative frequency of the class divided by the width of the class. This height is called the density of the class.
:::

With the relative frequency as a percent, the unit of the height is "percent per unit of the variable". For the ozone, the class from 60 to 100 has 20.7% of the days and the width 40 ppb, so its height is $20.7 \div 40 \approx 0.52$ percent per ppb. The class from 0 to 20 has the height $28.4 \div 20 = 1.42$ percent per ppb. @fig:dst-unequal (b) shows all five bars.

::: proposition prop:dst-area (Area is percent)
On a density scale, the area of each bar is the relative frequency of its class, and the areas of all the bars add up to 1. In percent, the areas are the percents of the classes, and they add up to 100%.
:::

::: proof
A bar over a class of width $w_j$ with the relative frequency $p_j$ is a rectangle with the base $w_j$ and the height $\frac{p_j}{w_j}$. Its area is $w_j \cdot \frac{p_j}{w_j} = p_j$. The total area is $\sum_j p_j$, which is 1 by @prop:dst-relative-sum.
:::

So the density scale gives the eye what it judges. The vertical axis of such a histogram does not show frequencies or percents. It shows how crowded the data is: the number of percent in each unit along the axis. Dense parts of the data stand high, and thin parts lie low, whatever the width of the classes.

::: pitfall pit:dst-height (A height is not a percent)
On a density scale, the height 1.42 does not mean that 1.42% of the days are in the class from 0 to 20. That class has 28.4% of the days. Multiply the height by the width to get the percent.
:::

## Reading percents as areas

A histogram on a density scale also lets us estimate the percent of the data between any two values. We assume that the values are spread evenly within each class. Then the part of a bar over a part of its class has the same share of the percent.

::: example ex:dst-between (Ozone from 30 to 50)
What percent of the days had ozone from 30 to 50 ppb? The interval covers the right half of the class from 20 to 40 and the left half of the class from 40 to 60. The estimate is the shaded area in @fig:dst-unequal (b):
$$ \tfrac12 \cdot 31.9\% + \tfrac12 \cdot 12.9\% = 22.4\% . $$
The list itself has 26 readings from 30 up to 50, which is $\frac{26}{116} \approx 22.4\%$ as well. The agreement is a lucky one. The estimate can be wrong when the values crowd at one end of a class.
:::

When the data come from a measurement, many books draw only the histogram and give no table. Then the areas are all we have. Chapter 4 replaces the bars by a smooth curve, and areas under that curve will play the same part.

::: check chk:dst-density
1. A class from 10 to 25 contains 30% of the data. What is its height on a density scale?
2. On a density scale, a bar over the class from 4 to 6 has the height 7.5 percent per unit. What percent of the data is in the class?
3. Use the table of the ozone to estimate the percent of days with more than 80 ppb.
:::
