---
title: "Changing the units"
---

Data often change their units. Marks get a bonus, minutes become hours, and a test score is scaled. Chapter 2 showed what happens to the mean (@prop:dst-linear). The SD follows a simpler rule.

## Adding and multiplying

::: proposition prop:sdv-linear (The SD of a + bx)
Let the list $x_1, \ldots, x_n$ have the SD $\sigma_x$, and let $y_i = a + b x_i$ for numbers $a$ and $b$. Then the list $y_1, \ldots, y_n$ has the SD $\sigma_y = |b| \, \sigma_x$.
:::

::: proof
By @prop:dst-linear, $\bar{y} = a + b\bar{x}$. So each deviation is $y_i - \bar{y} = (a + b x_i) - (a + b \bar{x}) = b(x_i - \bar{x})$. Then
$$ \sigma_y^2 = \frac{1}{n} \sum_{i=1}^{n} b^2 (x_i - \bar{x})^2 = b^2 \sigma_x^2 , $$
by @prop:sig-factor. Take the square roots: $\sigma_y = \sqrt{b^2} \, \sigma_x = |b| \, \sigma_x$.
:::

Two special cases are the most used. Adding the same number $a$ to each value moves the list but does not change its spread, so the SD stays the same. Multiplying each value by $b$ multiplies the SD by $|b|$. @fig:sdv-units shows both.

::: figure fig:sdv-units {fig=s22-sdv-units width=1}
The list $x$ = 1, 2, 4, 7, 11, the list $x + 5$ and the list $2x$. Each bar runs from one SD below the mean to one SD above it. Adding 5 moves the bar, and doubling doubles its length.
:::

::: example ex:sdv-hours (From minutes to hours)
The waits have the SD 13.87 minutes. In hours each wait is $\frac{1}{60}$ of its value in minutes, so the SD is $\frac{13.87}{60} \approx 0.231$ hours. If each wait were shortened by 10 minutes, the SD would stay 13.87 minutes.
:::

::: pitfall pit:sdv-negative (An SD is never negative)
For $y = 100 - x$ the rule gives $\sigma_y = |-1| \, \sigma_x = \sigma_x$, not $-\sigma_x$. The list turns over, but its spread stays the same.
:::

## The mean makes the mean square smallest

In Chapter 2 the median made the sum of the distances smallest (@prop:dst-median-min). The mean has the same role for the squares. The next identity says exactly how much the mean square grows when we measure from a number $c$ other than the mean.

::: proposition prop:sdv-min (The mean square deviation from c)
For each list and each number $c$,
$$ \frac{1}{n} \sum_{i=1}^{n} (x_i - c)^2 = \sigma^2 + (\bar{x} - c)^2 . $$
So the left side is smallest exactly when $c = \bar{x}$, and its smallest value is $\sigma^2$.
:::

::: proof
Write $x_i - c = (x_i - \bar{x}) + (\bar{x} - c)$ and square:
$$ (x_i - c)^2 = (x_i - \bar{x})^2 + 2(\bar{x} - c)(x_i - \bar{x}) + (\bar{x} - c)^2 . $$
Take the mean over $i$. The first terms give $\sigma^2$. The middle terms give $2(\bar{x} - c) \cdot \frac{1}{n} \sum (x_i - \bar{x}) = 0$, by @prop:dst-deviations. The last term is the same for each $i$, so its mean is $(\bar{x} - c)^2$. The square $(\bar{x} - c)^2$ is 0 exactly when $c = \bar{x}$, and positive otherwise.
:::

@fig:sdv-parabola shows the parabola for the list 1, 2, 4, 7, 11. Compare it with @fig:dst-absdev of Chapter 2. The sum of distances has corners and is smallest at the median. The mean square is smooth and is smallest at the mean. The two centres answer two different questions.

::: figure fig:sdv-parabola {fig=s22-sdv-parabola width=0.85}
The mean square deviation $Q(c)$ from $c$ for the list 1, 2, 4, 7, 11. It is the parabola $13.2 + (5 - c)^2$, smallest at the mean 5.
:::

::: check chk:sdv-change
1. Marks have the mean 61 and the SD 8. Each student gets a bonus of 5 marks. Give the new mean and SD.
2. Lengths have the SD 4.2 cm. What is their SD in millimetres?
3. The list 2, 4, 9 has the variance $\frac{26}{3}$. Use @prop:sdv-min to find $\frac13 \sum (x_i - 4)^2$, and check it directly.
:::
