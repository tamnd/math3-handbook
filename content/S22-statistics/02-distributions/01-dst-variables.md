---
title: "Variables and their distribution"
---

A class of 25 students fills in a short form. Each student gives the way to school, the number of brothers and sisters, and the height in centimetres. Each of these is a variable: a property that we record for each member, and that can change from member to member. In S13 we met two kinds of data. The way to school is [[categorical-data|categorical]]: its values are names, such as "bus" or "on foot". The number of siblings and the height are [[numerical-data|numerical]]: their values are numbers, and arithmetic with them makes sense.

Numerical variables come in two kinds as well. The number of siblings is a count, with only whole values. The height is a measurement: it can take any value in an interval, and we round it only because our rulers have marks. This difference decides how we group the values for a table or a picture.

## The distribution

::: definition def:dst-distribution (Distribution)
The **distribution** of a variable in a list of data tells which values occur and how often. For a categorical variable, or a count with few values, it is given by the relative frequency of each value. For a measurement, it is given by the relative frequency of each class of a grouping.
:::

Recall that the relative frequency of a value is its frequency divided by the number $n$ of members. As a percent, it is 100 times this.

::: example ex:dst-geyser-table (The waits of the geyser)
The 299 waiting times of Old Faithful [@azzalini1990] are measurements, so we group them in classes of 10 minutes. Each class contains its left end and not its right end.

| Minutes | 40 to 50 | 50 to 60 | 60 to 70 | 70 to 80 | 80 to 90 | 90 to 100 | 100 to 110 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Frequency | 16 | 60 | 32 | 81 | 90 | 19 | 1 |
| Percent | 5.4 | 20.1 | 10.7 | 27.1 | 30.1 | 6.4 | 0.3 |

The frequencies add up to 299. Each percent is rounded to one decimal place, so the percents add up to 100.1 and not to 100.
:::

::: proposition prop:dst-relative-sum (The relative frequencies add up to 1)
Let a list of $n$ members be split into classes $1, \ldots, k$ that do not overlap and together contain every member, with the frequencies $f_1, \ldots, f_k$. Then the relative frequencies satisfy
$$ \sum_{j=1}^{k} \frac{f_j}{n} = 1 . $$
:::

::: proof
Each member lies in exactly one class, so it is counted in exactly one frequency. So $f_1 + \cdots + f_k = n$. By the rule for a common factor (@prop:sig-factor), $\sum_j \frac{f_j}{n} = \frac{1}{n} \sum_j f_j = \frac{n}{n} = 1$.
:::

In percent the sum is 100. A table that adds up to 99.9 or 100.1, as in the example, is not wrong. Its entries are rounded. But a table whose percents add up to 130 has classes that overlap, or it counts some members twice.

::: pitfall pit:dst-overlap (Classes must not overlap)
Classes such as "40 to 50" and "50 to 60" share the end 50. Say in which class a wait of exactly 50 minutes goes, and use the same rule for every class. Otherwise some values are counted twice, or not at all.
:::

A categorical variable has no order of its values on a number line. We show its distribution with a bar chart, in which the order and the width of the bars carry no meaning. A numerical variable is shown with a histogram, whose bars stand on a number line and touch each other. The next section makes the area of each bar count.

::: check chk:dst-variables
1. Is each variable categorical, a count, or a measurement: the colour of a car, the number of goals in a match, the mass of an apple?
2. A survey of 40 households finds 6 with no car, 22 with one car and 12 with two or more cars. Give the relative frequencies, and check that they add up to 1.
3. A table of percents adds up to 112. Name a mistake that can cause this.
:::
