---
title: "The mean and the balance point"
---

In S8 and S13 we found the mean of a list by adding the values and dividing by their number. Now we write this with the sign $\Sigma$ of S20, so that we can prove facts about it for every list at once.

## The mean with sigma notation

::: definition def:dst-mean (Mean of a list)
Let $x_1, x_2, \ldots, x_n$ be a list of $n$ numbers. The **mean of a list** is
$$ \bar{x} = \frac{1}{n} \sum_{i=1}^{n} x_i . $$
The **deviation** of the value $x_i$ from the mean is $x_i - \bar{x}$.
:::

We read $\bar{x}$ as "x bar". The index $i$ runs over the members of the list, so $x_i$ is the value of member $i$. A deviation is positive for a value above the mean and negative for a value below it.

::: example ex:dst-small (A small list)
For the list 1, 2, 4, 7, 11, we have $n = 5$ and $\sum_i x_i = 25$, so $\bar{x} = 5$. The deviations are $-4, -3, -1, 2$ and $6$. Their sum is $-8 + 8 = 0$.
:::

The sum of the deviations in the example is 0. This is no accident.

::: proposition prop:dst-deviations (The deviations add up to 0)
For every list $x_1, \ldots, x_n$,
$$ \sum_{i=1}^{n} (x_i - \bar{x}) = 0 . $$ {#eq:dst-deviations}
Moreover, $\bar{x}$ is the only number $c$ with $\sum_{i=1}^{n} (x_i - c) = 0$.
:::

::: proof
For any number $c$, the rules of S20 for a difference of sums (@prop:sig-add) and for a constant term (@prop:sig-constant) give
$$ \sum_{i=1}^{n} (x_i - c) = \sum_{i=1}^{n} x_i - nc = n\bar{x} - nc = n(\bar{x} - c) . $$
Since $n \geq 1$, this is 0 exactly when $c = \bar{x}$. Both claims follow.
:::

This is the fact of S8 that the amounts over the mean equal the amounts under it (@prop:fsh-balance), now with a proof for every list. It has a picture from physics. Put equal weights on a light beam at the places $x_1, \ldots, x_n$. The beam balances on a wedge at the point $c$ exactly when the turning effects on the two sides cancel, that is, when $\sum_i (x_i - c) = 0$. So the mean is the balance point, as @fig:dst-balance shows.

::: figure fig:dst-balance {fig=s22-dst-balance width=1}
The list 1, 2, 4, 7, 11 as weights on a beam. The beam balances at the mean 5, because the deviations add up to 0.
:::

The picture also explains why one far value moves the mean so much. A weight far from the wedge has a large turning effect, and the wedge must move towards it to balance the beam.

## Changing the units

Data often has to be changed to new units, or a fixed amount has to be added to each value. The mean follows the change.

::: proposition prop:dst-linear (The mean of a + bx)
Let $a$ and $b$ be numbers, and let $y_i = a + b x_i$ for $i = 1, \ldots, n$. Then $\bar{y} = a + b \bar{x}$.
:::

::: proof
By the rules for a sum of two sums, a constant term and a common factor (@prop:sig-add, @prop:sig-constant, @prop:sig-factor),
$$ \bar{y} = \frac{1}{n} \sum_{i=1}^{n} (a + b x_i) = \frac{1}{n} \Big( na + b \sum_{i=1}^{n} x_i \Big) = a + b \bar{x} . $$
:::

For example, the mean wait of the geyser is 72.3 minutes, which is $72.3 \div 60 \approx 1.21$ hours. If a tour bus arrives 10 minutes after an eruption, its mean wait for the next one is $72.3 - 10 = 62.3$ minutes. Chapter 3 asks the same question for the spread, and the answer there is different.

## Weighted means

A frequency table gives each value with its frequency. In S13 we found the mean as the sum of the products of the values and the frequencies, divided by $n$ (@prop:mid-table). This is a special case of a more general idea.

::: definition def:dst-weighted (Weighted mean)
Let $v_1, \ldots, v_k$ be numbers, and let $w_1, \ldots, w_k$ be numbers that are at least 0, with a positive sum. The **weighted mean** of the $v_j$ with the weights $w_j$ is
$$ \frac{\sum_{j=1}^{k} w_j v_j}{\sum_{j=1}^{k} w_j} . $$
:::

With equal weights, the weighted mean is the ordinary mean of $v_1, \ldots, v_k$. A value with a larger weight pulls the weighted mean towards itself. The weights need not add up to 1. But when they do, the denominator is 1, and the weighted mean is $\sum_j w_j v_j$.

::: proposition prop:dst-groups (The mean of a list from the means of its groups)
A list of $n$ members is split into groups $1, \ldots, k$ that do not overlap and together contain every member. Group $j$ has $n_j$ members and the mean $\bar{x}_j$. Then the mean of the whole list is the weighted mean of the group means with the sizes as weights:
$$ \bar{x} = \frac{\sum_{j=1}^{k} n_j \bar{x}_j}{n} = \sum_{j=1}^{k} \frac{n_j}{n}\, \bar{x}_j . $$
:::

::: proof
The sum of the values in group $j$ is $n_j \bar{x}_j$, by the definition of $\bar{x}_j$. Each member lies in exactly one group, so the sum of all $n$ values is $\sum_j n_j \bar{x}_j$, and the sizes add up to $n$. Divide by $n$.
:::

When each group contains only members with the same value $v_j$, the group mean is $v_j$, and we get the mean from a frequency table. With the relative frequencies $p_j = \frac{n_j}{n}$, it reads $\bar{x} = \sum_j p_j v_j$.

::: example ex:dst-geyser-groups (The two groups of waits)
Of the 298 waits after an eruption, 104 had the mean 55.6 minutes and 194 had the mean 81.2 minutes. By @prop:dst-groups the mean of all 298 is
$$ \frac{104 \cdot 55.6 + 194 \cdot 81.2}{298} \approx 72.3 \text{ minutes}. $$
The plain mean of the two group means, $\frac{55.6 + 81.2}{2} = 68.4$, is wrong, because the second group is almost twice as large.
:::

The same idea estimates a mean from a grouped table, when the single values are lost. Take the middle of each class as the value of all its members. For the classes of 10 minutes in @ex:dst-geyser-table, the middles are 45, 55, ..., 105, and the estimate is $\frac{16 \cdot 45 + 60 \cdot 55 + \cdots + 1 \cdot 105}{299} = \frac{21735}{299} \approx 72.7$ minutes. The true mean is 72.3. The error comes from the values that do not lie at the middles of their classes.

::: pitfall pit:dst-mean-of-means (A mean of means)
The mean of the group means is the mean of the list only when the groups have the same size. A school with a class of 10 and a class of 30 cannot find its mean mark as the plain mean of the two class means. Weight each class mean by the size of the class.
:::

::: check chk:dst-mean
1. Find the mean and the deviations of the list 3, 3, 5, 9, and check that the deviations add up to 0.
2. A test is marked out of 40, and the mean mark is 26. The teacher turns each mark $x$ into the score $y = 2.5x + 5$. What is the mean score?
3. A class of 12 has the mean mark 70, and a class of 18 has the mean mark 60. Find the mean mark of all 30 students.
:::
