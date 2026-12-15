---
title: "The shape of a distribution"
---

A histogram shows a shape, and we describe it in words. In S13 we called data [[symmetric-data|symmetric]] when its picture is its own mirror image, and [[skewed-data|skewed]] when it has a long tail on one side (@def:dph-symmetric). We also met the [[outlier]], a value far from the rest. The shapes of real data are seldom exact, so these words describe the main pattern and not each bar.

## Peaks and tails

The first thing to note in a histogram is the number of its peaks. A peak is a bar, or a group of bars, higher than its neighbours on both sides.

::: definition def:dst-peaks (Unimodal and bimodal)
A distribution is **unimodal** when its histogram has one clear peak, and **bimodal** when it has two clear peaks with a dip between them.
:::

The word "clear" matters. A histogram with narrow classes has many small ups and downs that come from chance. We count only the peaks that stay when we change the classes a little. @fig:dst-shapes shows three common shapes. The ozone data of the last section is unimodal and skewed to the right. The waits of the geyser are bimodal.

::: figure fig:dst-shapes {fig=s22-dst-shapes width=1}
Three shapes, with invented data. (a) Unimodal and symmetric. (b) Unimodal and skewed to the right, with a long right tail. (c) Bimodal.
:::

When we describe a distribution, we name four things. First, the centre: a typical value. Second, the spread: how far the values lie from the centre. Third, the shape: the peaks, the symmetry or skew, and the tails. Fourth, the outliers, and any gaps. This chapter treats the centre, and Chapter 3 treats the spread.

## Two peaks are often two groups

A bimodal histogram often means that the list mixes two groups, each with its own unimodal distribution. For the geyser, the length of the eruption before each wait was also recorded [@azzalini1990]. Split the 298 waits that follow an eruption by the length of that eruption. After 104 eruptions shorter than 3 minutes, the mean wait was 55.6 minutes. After the other 194 eruptions, it was 81.2 minutes. @fig:dst-mixture shows that each group gives one of the two peaks.

::: figure fig:dst-mixture {fig=s22-dst-mixture width=1}
The 298 waits of the geyser that follow an eruption, split by the length of that eruption [@azzalini1990]. Each bar is cut into the part of the waits after a short eruption (light) and the part after a long eruption (dark).
:::

The picture is a sum: each bar of the whole list is the sum of the bars of the two groups. The next proposition says how the histograms of the groups combine.

::: proposition prop:dst-mixture (The histogram of two groups)
A list is split into a group $A$ with the share $a$ of the members and a group $B$ with the share $1 - a$. Use the same classes for $A$, $B$ and the whole list, all on a density scale. Then for each class, the height $h$ for the whole list, and the heights $h_A$ and $h_B$ for the groups, satisfy
$$ h = a\, h_A + (1 - a)\, h_B . $$
:::

::: proof
Let the list have $n$ members, so $A$ has $an$ and $B$ has $(1 - a)n$. Take a class of width $w$, and let $A$ have $f_A$ of its members in the class and $B$ have $f_B$. Then $h_A = \frac{f_A}{an\,w}$ and $h_B = \frac{f_B}{(1 - a)n\,w}$. The whole list has $f_A + f_B$ members in the class, so
$$ h = \frac{f_A + f_B}{n\,w} = a \cdot \frac{f_A}{an\,w} + (1 - a) \cdot \frac{f_B}{(1 - a)n\,w} = a\, h_A + (1 - a)\, h_B . $$
:::

In @fig:dst-mixture the light part of each bar is $a h_A$, and the dark part is $(1 - a) h_B$. When the two groups have their centres far apart, the sum has two peaks. When their centres are close, the peaks merge into one, and the histogram by itself cannot show that there are two groups.

::: pitfall pit:dst-one-number (One number for a bimodal list)
For a bimodal list, no single number is typical. The mean of the waits, 72.3 minutes, falls in a class that holds fewer waits than its neighbours on the right. Report the two groups, or the two peaks, and say what separates them if you know.
:::

## Skew and outliers

Many variables have a lower limit and no upper limit: incomes, waiting times, the size of towns, the amount of a gas in the air. Their distributions are often skewed to the right. Most values are small, and a few are much larger. A long tail is not the same as an outlier. A tail is a thin but continuous part of the distribution. An outlier stands apart, with a gap between it and the rest. Before we call a value an outlier, we should check it. It can be an error in the data, or a real member that differs from the others in an important way.

::: check chk:dst-shape
1. Describe the shape of the distribution of the ages of all people at a primary school, pupils and teachers together.
2. In @prop:dst-mixture, take $a = 0.25$, $h_A = 2$ and $h_B = 6$ percent per unit for one class. Find $h$.
3. Name a variable whose distribution is likely skewed to the left.
:::
