---
title: "Changes of units and comparisons"
---

A temperature can be in degrees Celsius or in degrees Fahrenheit, and a length in centimetres or in inches. The values of the list change with the unit. We prove here that the z-scores do not change, or at most change their sign. Then we use z-scores to compare values from two different lists.

## A linear change of units

A change from degrees Celsius $c$ to degrees Fahrenheit $f$ is $f = 1.8c + 32$. A change from metres to centimetres is $y = 100x$. Both are linear: $y = ax + b$ with numbers $a \ne 0$ and $b$.

::: proposition prop:zsc-change (z-scores after a change of units)
Let $x_1, \dots, x_n$ be a list with the mean $\bar{x}$ and the standard deviation $\sigma_x > 0$. Let $a \ne 0$ and $b$ be numbers, and let $y_i = a x_i + b$. Then:

1. the mean of the $y_i$ is $\bar{y} = a\bar{x} + b$, and their standard deviation is $\sigma_y = |a| \, \sigma_x$;
2. if $a > 0$, each $y_i$ has the same z-score as $x_i$; if $a < 0$, the z-score of $y_i$ is the negative of the z-score of $x_i$.
:::

::: proof
1. By @prop:sig-add, @prop:sig-factor and @prop:sig-constant, $\sum (a x_i + b) = a \sum x_i + nb$. Divide by $n$: $\bar{y} = a\bar{x} + b$. So each deviation is $y_i - \bar{y} = a x_i + b - a\bar{x} - b = a(x_i - \bar{x})$. Its square is $a^2 (x_i - \bar{x})^2$. By @prop:sig-factor, the mean of these squares is $a^2 \sigma_x^2$. The standard deviation is $\sqrt{a^2 \sigma_x^2} = |a| \, \sigma_x$.

2. By part 1, $\sigma_y > 0$ and
$$ \frac{y_i - \bar{y}}{\sigma_y} = \frac{a(x_i - \bar{x})}{|a| \, \sigma_x} = \frac{a}{|a|} \cdot \frac{x_i - \bar{x}}{\sigma_x} . $$
The factor $\frac{a}{|a|}$ is 1 when $a > 0$ and $-1$ when $a < 0$.
:::

::: example ex:zsc-temps (A week in two units)
The highest temperatures of an invented week are 28, 29, 30, 31, 32, 33 and 34 degrees Celsius. The mean is 31. The squared deviations add up to $9 + 4 + 1 + 0 + 1 + 4 + 9 = 28$, so $\sigma = \sqrt{28 / 7} = 2$. The hottest day, 34 degrees, has the z-score $\frac{34 - 31}{2} = 1.5$.

In degrees Fahrenheit the list is $f = 1.8c + 32$: 82.4, 84.2, 86, 87.8, 89.6, 91.4, 93.2. By @prop:zsc-change, the mean is $1.8 \cdot 31 + 32 = 87.8$ and the standard deviation is $1.8 \cdot 2 = 3.6$. The hottest day has the z-score $\frac{93.2 - 87.8}{3.6} = 1.5$ again.
:::

A z-score is a position in the list, and a change of units does not move a value inside its list. A change with $a < 0$ turns the list around: the largest value becomes the smallest. An example is a change from "minutes needed" to "minutes saved". So the z-scores change sign.

## Comparing values from two lists

Two values from two lists can have different units or different spreads. Their z-scores are on the same scale, so we can compare them.

::: example ex:zsc-lan (Lan's two tests)
In @fig:zsc-opening, the maths test has the mean 60 and the standard deviation 10, and the English test has the mean 72 and the standard deviation 4. Lan has 70 in maths and 80 in English.

The z-scores are $\frac{70 - 60}{10} = 1$ in maths and $\frac{80 - 72}{4} = 2$ in English. Compared with the class, Lan did better in English. The raw gap above the mean was smaller, 8 points against 10, but the English scores were much closer together.
:::

Some exams report each result on a new scale with a fixed mean and standard deviation. A common choice is the mean 50 and the standard deviation 10, with the reported score $50 + 10z$. By @prop:zsc-change, the new list has the mean 50 and the standard deviation 10, and each z-score stays the same. On this scale Lan has $50 + 10 \cdot 1 = 60$ in maths and $50 + 10 \cdot 2 = 70$ in English. Scores on such a scale compare directly, because they are z-scores in a new unit.

::: pitfall pit:zsc-direction (Which way is better?)
In a race, a short time is good. A runner with the z-score $-2$ in the 100 metres is fast, and a jumper with the z-score $2$ in the long jump jumps far. Before you compare, turn the lists so that "better" points the same way, or compare the sizes of the z-scores with care.
:::

::: pitfall pit:zsc-shape (Equal z-scores, different rarity)
The z-score 2 is rare in some lists and common in others. In the invented waiting times of @ex:nor-waits, the mean is 10 minutes and the standard deviation is 8.15 minutes. The values 26 and 33 have the z-scores 1.96 and 2.82. So 2 of the 20 values, 10%, have a z-score of 1.96 or more. In a normal list only 2.5% lie above $z = 1.96$. Two z-scores compare fairly only when the two lists have similar shapes.
:::

::: check chk:zsc-change
A list of lengths has the mean 2.5 m and the standard deviation 0.4 m. (a) Find the mean and the standard deviation in centimetres. (b) A length has the z-score 1.2 in metres. What is its z-score in centimetres?
:::
