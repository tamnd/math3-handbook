---
title: Histograms
---

Leo's grouped frequency table from Section 3 has 8 intervals and 8 frequencies. To see it at a glance, he draws a bar on each interval, as tall as its frequency. This gives @fig:dph-opening at the start of the chapter. The bars touch each other, because the intervals touch each other: the interval from 145 to under 150 ends where the next one starts.

## Drawing a histogram

::: definition def:dph-histogram (Histogram) {lean="none: the school name for the picture of a grouped frequency table, drawn as touching bars on a number line"}
A **histogram** of a grouped frequency table with intervals of equal width is a picture on a number line. On each class interval stands a bar whose width is the interval, and whose height is the frequency of the interval. Next bars touch, with no gaps between them.
:::

A histogram looks like a bar graph, but it is different in two ways. The horizontal axis is a number line, with the values of the data in order. And the bars touch, since the line has no holes between the intervals. An interval with frequency 0 is a gap in the data, and it shows as an empty place on the line.

::: example ex:dph-read (Reading a histogram)
Read @fig:dph-opening. How many pupils are shorter than 145 cm? What fraction of the class is at least 155 cm tall?

Step 1. Shorter than 145 cm means the intervals from 135 to under 140 and from 140 to under 145. That is $2 + 3 = 5$ pupils.

Step 2. At least 155 cm means the last four intervals: $4 + 3 + 2 + 1 = 10$ pupils. That is $\dfrac{10}{30} = \dfrac{1}{3}$ of the class.

Step 3. We cannot say how many pupils are shorter than 152 cm. The value 152 lies inside an interval, and the histogram does not show the heights inside it.
:::

::: example ex:dph-not-histogram (A non-example: a bar graph of categories)
The bar graph of Chapter 1 shows how pupils come to school: walk, bus, bicycle and car. Its bars stand apart, and we could put them in any order. This is not a histogram. The data are categorical, so there is no number line and no interval. A histogram is only for numerical data.
:::

## Areas of the bars

The eye reads a bar by its area, not only by its height. For equal widths, this does no harm.

::: proposition prop:dph-area (Areas are in proportion to the frequencies)
In a histogram with $K$ intervals, all of width $w$, and frequencies $f_1, f_2, \ldots, f_K$, the area of bar number $i$ is $w \times f_i$. So the ratio of the areas of two bars is the ratio of their frequencies, and the total area of the bars is $w \times n$, where $n$ is the number of data values.
:::

::: proof
Bar number $i$ is a rectangle with width $w$ and height $f_i$, so its area is $w \times f_i$. For two bars, $\dfrac{w \times f_i}{w \times f_j} = \dfrac{f_i}{f_j}$, since the common factor $w$ cancels. The total area is $w \times f_1 + w \times f_2 + \cdots + w \times f_K = w \times (f_1 + f_2 + \cdots + f_K)$. By Section 3, each value lies in exactly one interval, so the sum of the frequencies is $n$. The total area is $w \times n$.
:::

So the fraction of the data in some intervals is the fraction of the total area over those intervals. In @fig:dph-opening, the bars from 145 to 155 cm hold $\dfrac{7 + 8}{30} = \dfrac{1}{2}$ of the area, so half the class is in that part.

## Choosing the width

The width changes the picture. @fig:dph-widths draws the same 30 heights three times.

::: figure fig:dph-widths {fig=s13-dph-widths width=1}
The same 30 heights with three widths. (a) 2 cm: the bars jump up and down, and the shape is hard to see. (b) 5 cm: the shape shows, with one peak. (c) 20 cm: three bars of 2, 22 and 6, and the shape is lost.
:::

With 2 cm, most bars hold 0, 1, 2 or 3 pupils, and small accidents of the data decide the picture. With 20 cm, almost all pupils fall in one bar, and we learn little. The width of 5 cm sits between the two. No rule gives the best width. Try two or three widths and keep the one that shows the shape best.

## Intervals of unequal width

Sometimes the intervals have different widths. A museum counts its 40 visitors one morning by age. There are 8 from 0 to under 10 years and 10 from 10 to under 20. There are 7 from 20 to under 30, and 15 from 30 to under 60. In @fig:dph-unequal (a), the height of each bar is its frequency. The wide bar from 30 to 60 looks huge, much larger than the others. But it covers 30 years, three times the width of the others.

::: figure fig:dph-unequal {fig=s13-dph-unequal width=1}
The ages of 40 museum visitors. (a) Wrong: the height is the frequency, and the wide bar looks far too large. (b) Right: the height is the frequency for each year of age, so the area of each bar is its frequency.
:::

By @prop:dph-area, the eye compares areas. So we make the area of each bar equal to its frequency: the height is the frequency divided by the width. This height is a [[rate]], the number of visitors for each year of age. For the four intervals it is $\dfrac{8}{10} = 0.8$, $\dfrac{10}{10} = 1$, $\dfrac{7}{10} = 0.7$ and $\dfrac{15}{30} = 0.5$. In @fig:dph-unequal (b), the last bar is the lowest. For each year of age, the museum had fewer visitors from 30 to 60 than in the other groups.

::: pitfall pit:dph-unequal (Unequal widths drawn with the frequency as height)
If the widths are not equal and the heights are the frequencies, the wide bars look too large. Divide each frequency by the width of its interval, and use this as the height. Then each area is a frequency, and the picture is fair. With equal widths, all the heights are divided by the same number, and the shape does not change.
:::

::: check chk:dph-histograms
1. Use @fig:dph-opening. How many pupils are at least 150 cm and shorter than 160 cm?
2. Why do the bars of a histogram touch each other?
3. A histogram has intervals of width 10 and frequencies 3, 9, 6 and 2. What is the total area of the bars?
4. An interval from 20 to under 50 holds 12 values. How tall is its bar, when the area of each bar is its frequency?
:::
