---
title: Exercises
---

::: exercise exr:dst-kinds {level=1}
Is each variable categorical, a count, or a measurement?

(a) The blood group of a patient. (b) The number of brothers and sisters of a student. (c) The time of a runner over 100 m. (d) The postal code of a home.
:::

::: exercise exr:dst-rel-freq {level=1}
The 25 students of a class get the grades A, B, C, D and E with the frequencies 4, 9, 8, 3 and 1. Give the relative frequencies, and check that they add up to 1.
:::

::: exercise exr:dst-density-height {level=1}
A table has the classes 0 to 10, 10 to 30 and 30 to 60, with 20%, 50% and 30% of the data. Find the height of each bar on a density scale. Which bar is the tallest?
:::

::: exercise exr:dst-area-read {level=1}
On a density scale, the bar over the class from 2 to 5 has the height 8 percent per unit. What percent of the data lies in this class?
:::

::: exercise exr:dst-shape-name {level=1}
Sketch the likely shape of each distribution, and name it.

(a) The incomes of all households in a country. (b) The marks on an easy test. (c) The heights of all the adults in a town, women and men together.
:::

::: exercise exr:dst-mean-sigma {level=1}
Let $x_1, \ldots, x_5$ be 4, 7, 7, 10, 12. Compute $\sum_{i=1}^{5} x_i$, the mean $\bar{x}$, and $\sum_{i=1}^{5} (x_i - \bar{x})$.
:::

::: exercise exr:dst-weighted {level=1}
A course grade gives the homework the weight 20%, the tests 50% and the final exam 30%. A student has 85 for the homework, 72 for the tests and 64 for the exam. Find the course grade.
:::

::: exercise exr:dst-mean-median {level=1}
Find the mean and the median of the list 1, 2, 2, 3, 47. Which one describes a typical value of the list?
:::

::: exercise exr:dst-unequal {level=2}
The ages of the people of a small town (invented data) are given in classes of unequal width. The classes are 0 to 5 years 6%, 5 to 15 years 12%, 15 to 25 years 14%, 25 to 45 years 26%, 45 to 65 years 26%, and 65 to 90 years 16%.

(a) Find the height of each bar on a density scale. In which class are the ages the most crowded?

(b) Estimate the percent of the people aged from 20 to 30 years.
:::

::: exercise exr:dst-combine {level=2}
In a class, the 30 boys have the mean height 165 cm and the 20 girls have the mean height 158 cm. Find the mean height of the class. Why is it not 161.5 cm?
:::

::: exercise exr:dst-missing {level=2}
A list of 5 values has the mean 12. Four of the values are 8, 10, 15 and 16. Find the fifth value.
:::

::: exercise exr:dst-dev-zero {level=2}
The deviations from the mean of a list of five values are $-3$, 1, $d$, 4 and $-1$.

(a) Find $d$.

(b) The mean is 10. Find the list.
:::

::: exercise exr:dst-median-min {level=2}
Let $S(c) = |1 - c| + |3 - c| + |8 - c| + |10 - c|$.

(a) Compute $S(0)$, $S(3)$, $S(5)$ and $S(8)$.

(b) For which numbers $c$ is $S(c)$ smallest? Use @prop:dst-median-min.
:::

::: exercise exr:dst-geyser-mean {level=2}
@fig:dst-opening uses classes of 5 minutes from 40 to 110 minutes. Their frequencies are 1, 15, 38, 22, 16, 16, 26, 55, 50, 40, 16, 3, 0 and 1. Estimate the mean wait from the middles of the classes, and compare it with the true mean 72.3 minutes.
:::

::: exercise exr:dst-move-one {level=2}
A list of 20 marks has the mean 64. Then the teacher finds that one mark of 38 was typed as 83.

(a) Find the right mean.

(b) Can the median change by more than the mean? Explain.
:::

::: exercise exr:dst-between-proof {level=3}
Let $\bar{x}_A$ and $\bar{x}_B$ be the means of two groups with $\bar{x}_A \leq \bar{x}_B$. Prove that the mean of the two groups together lies from $\bar{x}_A$ to $\bar{x}_B$. When is it equal to $\bar{x}_A$?
:::

::: exercise exr:dst-skew-counter {level=3}
Find a list of ten values whose long tail is on the left but whose mean is larger than its median. Explain why your list does not contradict @prop:mid-symmetric.
:::

::: exercise exr:dst-resistant-proof {level=3}
Let $x_1 \leq x_2 \leq \cdots \leq x_n$ with $n = 2k + 1 \geq 3$, so the median is $x_{k+1}$. One value of the list is changed to any number. Prove that the new median lies from $x_k$ to $x_{k+2}$.
:::

::: exercise exr:dst-hippel {level=4 source=vonhippel2005}
In an invented survey, 1000 households give the number of children under 10 years old. There are 138 with 0, 302 with 1, 298 with 2, 174 with 3, 67 with 4, 18 with 5 and 3 with 6.

(a) Draw the histogram, and describe its shape.

(b) Find the mean and the median.

(c) Does the list follow the rule of @pit:dst-skew-rule? Von Hippel [@vonhippel2005] says that the rule fails often for counts. Use the frequencies near the median to explain why.
:::

## Talk about it

1. Explain to a friend why a histogram with classes of unequal width must use a density scale. Draw two pictures of the same data: one with heights as percents and one on a density scale. Which picture is honest, and why?
2. A news report says that "the average family" in a city earns a certain amount. Which questions would you ask before you trust this number?
3. A small project with real data. Record the time that each student of your class needs to come to school, in minutes. Draw a histogram on a density scale, describe its shape, and compute the mean and the median. Explain which number you would give to a new student, and why.
