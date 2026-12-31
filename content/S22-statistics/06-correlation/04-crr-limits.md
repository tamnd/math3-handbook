---
title: "What r does not see"
---

The correlation coefficient is one number for a whole cloud of points. One number cannot describe every cloud. In this section we look at four kinds of data where $r$ by itself misleads: curves, clouds of different shapes with the same $r$, far points and averages of groups.

## Only lines

The correlation measures the closeness to a line. A strong relation that follows a curve can have a small $r$, or even $r = 0$.

::: example ex:crr-parabola (Points on a parabola)
Take the five points $(x, x^2)$ for $x = -2, -1, 0, 1, 2$, as in @fig:crr-parabola. Each $y$ is fixed by its $x$. But $\bar{x} = 0$ and $\bar{y} = \frac{4 + 1 + 0 + 1 + 4}{5} = 2$, and the sum of the products of the deviations is
$$ \sum_{i=1}^{5} (x_i - 0)(y_i - 2) = (-2)(2) + (-1)(-1) + 0 \cdot (-2) + 1 \cdot (-1) + 2 \cdot 2 = 0 . $$
By @prop:crr-formula, $r = 0$. The points on the left fall and the points on the right rise. Their products cancel.
:::

::: figure fig:crr-parabola {fig=s22-crr-parabola width=0.45}
Five points on the parabola $y = x^2$. The value of $y$ is fixed by $x$, but $r = 0$.
:::

So $r = 0$ means "no linear association". It does not mean "no relation". Before we compute $r$, we look at the plot and check that the cloud follows a line.

## Same r, different clouds

In 1973 the statistician Frank Anscombe made up four small data sets to show why a plot must come first [@anscombe1973]. Each set has 11 pairs. All four have $\bar{x} = 9$, $\bar{y} = 7.50$, $\sigma_x = 3.16$, $\sigma_y = 1.94$ and $r = 0.816$, to three digits. Even the trend line of Chapter 7, $y = 3 + 0.5x$, is the same. @fig:crr-anscombe shows the four plots.

::: figure fig:crr-anscombe {fig=s22-crr-anscombe width=1}
The four data sets of Anscombe [@anscombe1973], each with $r = 0.816$ and the same line $y = 3 + 0.5x$. Only set I looks like a cloud about a line.
:::

Set I is a cloud about a line, and $r$ describes it well. Set II lies on a smooth curve, and a line is the wrong form. In set III, ten points lie on a line with a correlation close to 1, and one point lies far above it. In set IV, ten points have the same $x$, so they say nothing about the link between $x$ and $y$. The value $r = 0.816$ comes from one far point. The four values of $r$ agree, but only the plots show what the data say.

## One far point

In S13 an [[outlier]] was a value that lies far from the other values of a list. In a scatter plot, a point can be far from the cloud although each of its two values is ordinary.

::: example ex:crr-hot-day (A day with few sales)
Add a 13th day to the drinks data: a day of 34 degrees on which the shop sold only 60 drinks, perhaps because the road was closed. The temperature 34 is within the range of the other days, but 60 is far below the smallest number of the other days, 95. The point lies far below the cloud. With 100 drinks, both values would be within the range of the other days, and the point would still lie far below the cloud. The correlation falls from 0.966 to 0.469, as in @fig:crr-outlier.
:::

::: figure fig:crr-outlier {fig=s22-crr-outlier width=1}
(a) The 12 days of @fig:crr-opening. (b) The same days and a 13th day of 34 degrees with 60 drinks. One point lowers $r$ from 0.97 to 0.47.
:::

::: definition def:crr-influential (Influential point)
A point of a scatter plot is an **influential point** when removing it changes the correlation, or the trend line, by much.
:::

Far points can also raise $r$. If the 13th day is a day of 45 degrees with 260 drinks, it lies far to the right, but on the line of the other days. Then $r$ rises from 0.966 to 0.986. In set IV of @fig:crr-anscombe, a single far point makes the whole correlation.

A point far from $\bar{x}$ and far from $\bar{y}$ gives a large product of z-scores, so it has a large effect on $r$. What to do with an influential point depends on its cause. A wrong entry is corrected. A true but unusual day stays in the data, and we report $r$ with it and without it.

::: pitfall pit:crr-remove (Removing points to improve r)
It is tempting to remove the points that spoil a strong correlation. This is not honest. If a point is removed, the report must say so and give the reason. A correlation that depends on one or two points is weak evidence.
:::

## Averages of groups

Data often come as averages: one mean for each school, each town or each country. The correlation of such averages can be far from the correlation for the persons in the groups.

::: definition def:crr-ecological (Ecological correlation)
An **ecological correlation** is the correlation coefficient of averages of groups, such as one pair of means for each school or each region, in place of one pair for each person.
:::

::: example ex:crr-schools (Reading and vocabulary)
In an invented survey, 8 pupils in each of 4 schools give the hours they read each week and their score in a vocabulary test. @fig:crr-ecological (a) shows the 32 pupils, with $r = 0.59$. The four school means are $(2.6, 43.8)$, $(5.4, 57.0)$, $(7.8, 60.0)$ and $(9.1, 63.0)$, to one decimal. They have $r = 0.96$, as in panel (b).
:::

::: figure fig:crr-ecological {fig=s22-crr-ecological width=1}
Invented reading hours and vocabulary scores. (a) 32 pupils of four schools, with $r = 0.59$. (b) The four school means, with $r = 0.96$. Each school has its own mark.
:::

The means hide the spread inside each school. Each mean is close to the middle of its group, so the four points lie closer to a line than the 32 pupils do. An ecological correlation is often stronger than the correlation for persons. It can even have the other sign.

::: example ex:crr-robinson (Born abroad and unable to read)
In 1950 the sociologist William Robinson used the census of the United States of 1930 [@robinson1950]. For each person he knew whether the person was born abroad and whether the person could read. For the persons, the correlation between "born abroad" and "cannot read" was 0.118: the people born abroad were a little more often unable to read. For the 48 states, the correlation between the percent born abroad and the percent unable to read was $-0.526$. The states with many people born abroad had fewer people unable to read.
:::

The sign changes because the people born abroad tended to live in states with good schools, where few of the people born there were unable to read. The state averages say something about states, not about persons. The mistake of reading a correlation of groups as a correlation of persons is called the ecological fallacy.

::: remark rem:crr-ecological-use
Ecological correlations are not wrong in themselves. A city planner may care about districts, not persons. The error is only in the jump from groups to persons.
:::

::: check chk:crr-limits
For each data set, say whether $r$ is a good summary, and why. (a) The ages and the heights of 200 persons aged 2 to 60 years. (b) The temperature and the drinks on 30 summer days, with one day where the shop was closed and sold nothing. (c) The mean income and the mean years of school in 20 countries, used to say how much one more year of school adds to the income of a person.
:::
