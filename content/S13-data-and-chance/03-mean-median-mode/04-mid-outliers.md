---
title: Outliers, and choosing a measure of centre
---

Minh times his walk to school on 9 days: 6, 7, 7, 8, 8, 8, 9, 9 and 10 minutes. The mean is 8 minutes, and so is the median. On the last day, a road is closed, and the walk takes 46 minutes instead of 10. @fig:mid-outlier shows what this one day does to the two measures of centre.

::: figure fig:mid-outlier {fig=s13-mid-outlier width=1}
Minh's walking times on 9 days. Top: the mean and the median are both 8. Bottom: the last time is 46 instead of 10. The median stays at 8, and the mean moves to 12.
:::

## Values far from the rest

::: definition def:mid-outlier (Outlier) {lean="none: the school name for a data value that lies far from the other values; the book gives a rule for far in Chapter 5"}
An **outlier** is a data value that lies far from the other values of the data, so that it does not fit the pattern of the rest.
:::

The time of 46 minutes is an outlier. In Chapter 5 we give a rule that decides when a value is far enough to count as an outlier. For now we judge by eye, from a dot plot.

An outlier asks a question, as in Chapter 2. It can be an error, such as 46 written for 4.6. Then we correct it. Or it can be real, like Minh's closed road. Then we keep it, and we say what happened.

::: proposition prop:mid-outlier (An outlier moves the mean and not the median)
Data have $n \geq 3$ values. When the greatest value increases by $d$, the mean increases by $\dfrac{d}{n}$, and the median does not change.
:::

::: proof
The sum of the data increases by $d$, so the mean, the sum divided by $n$, increases by $\dfrac{d}{n}$. The greatest value stays the greatest, so it stays in the last place, place $n$, and the other values keep their places. The median uses only the middle places: place $\dfrac{n + 1}{2}$ when $n$ is odd, and the places $\dfrac{n}{2}$ and $\dfrac{n}{2} + 1$ when $n$ is even. For $n \geq 3$, these places are all less than $n$. So the median uses the same values as before, and it does not change.
:::

For Minh, $n = 9$ and $d = 46 - 10 = 36$. The mean increases by $36 \div 9 = 4$, from 8 to 12. The median stays at 8. We say that the median is resistant to outliers, and the mean is not.

::: example ex:mid-not-outlier (A non-example: the largest value in a tail)
In the pocket money at the start of the chapter, 25 is the largest of the first nine amounts. But it is only 5 more than 20, and the values from 5 to 25 are spread evenly. The value 25 fits the pattern, so it is not an outlier. The value 120 is.
:::

## Shape and centre

For symmetric data, the mean and the median agree.

::: proposition prop:mid-symmetric (The mean of symmetric data)
If data are symmetric about the value $c$, then their mean is $c$.
:::

::: proof
For each number $d > 0$, the values $c - d$ and $c + d$ have the same frequency, say $f$. Together, these $2 \times f$ values add up to $f \times (c - d) + f \times (c + d) = 2 \times f \times c$, as if each of them were $c$. The values equal to $c$ are $c$ already. So the sum of all $n$ data values is $n \times c$, and the mean is $n \times c \div n = c$.
:::

In an exercise you show that the median of symmetric data is $c$ too. For skewed data, the mean and the median part ways, in @fig:mid-shapes. The few large values of a tail on the right pull the mean to the right, like an outlier. The median does not follow them. So for data skewed to the right, the mean is usually larger than the median.

::: figure fig:mid-shapes {fig=s13-mid-shapes width=1}
The mean and the median for three shapes. (a) Symmetric: both are 5. (b) Skewed to the right: the mean 3.55 is to the right of the median 3. (c) Skewed to the left: the mean 6.45 is to the left of the median 7.
:::

## Choosing a measure of centre

Each measure answers a different question.

- The mean answers: if the total were shared equally, how much would each get? Use it when the total matters, and when the data have no outliers and no long tail.
- The median answers: what does the middle member of the group have? Use it for skewed data and for data with outliers, such as prices of houses or pocket money.
- The mode answers: which value occurs most often? Use it for categorical data, and when the most common value matters, such as shoe sizes in a shop.

::: example ex:mid-choose (Choosing for the pocket money)
Which measure of centre describes the pocket money at the start of the chapter best?

Step 1. Look at the shape in @fig:mid-opening. Nine values lie from 5 to 25, and one value, 120, is an outlier.

Step 2. The mean 25 is pulled up by the outlier. Eight of the ten pupils get less than 25.

Step 3. The median 15 has five pupils on each side. It describes a usual pupil, so we choose the median. We can also report the mean, and say that one pupil gets far more than the rest.
:::

::: pitfall pit:mid-mean-skewed (The mean of skewed data as a usual value)
A newspaper writes: "The mean price of a flat in this street is 900,000 coins." Most flats cost about 300,000 coins, but two large flats cost several million. The mean is true, but a reader thinks it is the price of a usual flat. For skewed data, give the median, or give both.
:::

::: check chk:mid-outliers
1. The data are 4, 5, 5, 6, 30. Find the mean and the median. Which value is an outlier?
2. In question 1, the 30 is an error for 3. Find the mean and the median after the correction.
3. Data are symmetric about 7, and there are 11 values. What is their mean?
4. Which measure of centre would you use for the incomes of the families of a town? Why?
:::
