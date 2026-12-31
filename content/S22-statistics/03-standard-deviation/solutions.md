---
title: Solutions
---

## Check yourself

::: answer chk:sdv-rms
1. The squares are 9, 16, 25 and 0, with the mean 12.5. The root-mean-square is $\sqrt{12.5} \approx 3.54$. The mean of the absolute values is $\frac{12}{4} = 3$.
2. Each square is 49, so the root-mean-square is 7.
3. The mean of the squares is 0, so each square is 0, and each number of the list is 0.
:::

::: answer chk:sdv-sd
1. The mean is $\frac{40}{8} = 5$. The squared deviations are 9, 1, 1, 1, 0, 0, 4 and 16, with the mean $\frac{32}{8} = 4$. So $\sigma = 2$.
2. The mean of the squares is $\frac{730}{5} = 146$ and the mean is 12, so $\sigma^2 = 146 - 144 = 2$ and $\sigma = \sqrt2 \approx 1.41$.
3. No. The variance is the mean of the squared deviations, and a mean is at most the largest of its numbers. So $\sigma^2$ is at most the largest squared deviation.
:::

::: answer chk:sdv-change
1. The mean is 66, and the SD stays 8.
2. One centimetre is 10 mm, so the SD is 42 mm.
3. The mean is 5, so the value is $\frac{26}{3} + (5 - 4)^2 = \frac{29}{3}$. Directly: $\frac{4 + 0 + 25}{3} = \frac{29}{3}$.
:::

::: answer chk:sdv-chebyshev
1. The ends 30 and 70 lie 2 SDs from the mean. At most 25% of the list lies 2 or more SDs away, so at least 75% lies strictly between 30 and 70.
2. The list $-3$, 3 and 16 zeros. Its mean is 0, its variance is $\frac{18}{18} = 1$, and $\frac{2}{18} = \frac19$ of it lies 3 SDs from the mean.
3. No. By @thm:sdv-chebyshev with $k = 2$, at most 25% can.
:::

::: answer chk:sdv-sample
1. The mean is 6 and the sum of the squared deviations is 8. So $\sigma = \sqrt{4} = 2$ and $s = \sqrt{8} \approx 2.83$.
2. The mean is 15 and the sum of the squared deviations is 18. So $\sigma = \sqrt{4.5} \approx 2.12$ and $s = \sqrt6 \approx 2.45$.
3. By @prop:sdv-s-sigma, $s = 5 \sqrt{100/99} \approx 5.03$.
:::

## Exercises

::: solution exr:sdv-rms-list
Both lists have the root-mean-square 2: $\sqrt{16/4} = 2$. The means of the absolute values are 2 and 1. The first list has the larger mean size. The second list has one large number, and the squares weight it more.
:::

::: solution exr:sdv-small
(a) The mean is 5 and $\sigma = 0$. (b) The mean is 8, the squared deviations are 16, 4, 0, 4 and 16, and $\sigma = \sqrt8 \approx 2.83$. (c) The mean is 5 and $\sigma = 5$.
:::

::: solution exr:sdv-guess
About 2 years. The ages spread over about 5 years, so the typical distance from the mean is a few years, and 0.2 years is too small. The SD cannot exceed half the range, 2.5 years, by @exr:sdv-range, so 20 years is impossible.
:::

::: solution exr:sdv-bonus
(a) The mean is 65 and the SD is 11. (b) The mean is 87 and the SD is $1.5 \cdot 11 = 16.5$. (c) The mean is 42 and the SD is $|-1| \cdot 11 = 11$.
:::

::: solution exr:sdv-cheb-read
At most $\frac19 \approx 11.1$% lies 3 or more SDs away. With $k = 1.5$, at most $\frac{1}{2.25} \approx 44.4$% lies 1.5 or more SDs away, so at least 55.6% lies within 1.5 SDs.
:::

::: solution exr:sdv-buttons
The mean is 4 and the sum of the squared deviations is 8. So $\sigma = \sqrt{8/3} \approx 1.63$ and $s = \sqrt{8/2} = 2$. The button for $s$ gives the larger number.
:::

::: solution exr:sdv-table
The mean is $\frac{0 + 8 + 10 + 6}{20} = 1.2$. The mean of the squares is $\frac{0 + 8 + 20 + 18}{20} = 2.3$. So $\sigma^2 = 2.3 - 1.44 = 0.86$ and $\sigma \approx 0.93$ children.
:::

::: solution exr:sdv-add-mean
The sum becomes $270 + 30 = 300$, so the mean stays 30. The sum of the squared deviations stays $9 \cdot 16 = 144$, because the new value has the deviation 0. So $\sigma^2 = \frac{144}{10} = 14.4$ and $\sigma \approx 3.79$.
:::

::: solution exr:sdv-cheb-count
(a) The ends lie 2 SDs from the mean. At most $\frac14 \cdot 200 = 50$ values lie outside.

(b) The distance 15 is 1.5 SDs. At most $\frac{200}{2.25} \approx 88.9$ values, so at most 88.
:::

::: solution exr:sdv-q-min
Directly: $\frac{9 + 25 + 100}{3} = \frac{134}{3}$, $\frac{4 + 0 + 25}{3} = \frac{29}{3}$ and $\frac{9 + 1 + 16}{3} = \frac{26}{3}$. The mean is 6 and $\sigma^2 = \frac{26}{3}$. By @prop:sdv-min the values are $\frac{26}{3} + 36 = \frac{134}{3}$, $\frac{26}{3} + 1 = \frac{29}{3}$ and $\frac{26}{3} + 0$.
:::

::: solution exr:sdv-sample-est
The mean is $\frac{785}{5} = 157$ g. The deviations are $-5$, 3, $-10$, 14 and $-2$, and their squares add up to 334. So $s = \sqrt{334/4} \approx 9.14$ g and $\sigma = \sqrt{334/5} \approx 8.17$ g. The sample SD $s$ estimates the SD of the harvest.
:::

::: solution exr:sdv-ozone-k
It is $\frac{168 - 42.13}{32.85} \approx 3.83$ SDs above the mean. By @thm:sdv-chebyshev, at most the fraction $\frac{1}{3.83^2} \approx 0.068$ of the readings lies so far away, that is, at most $0.068 \cdot 116 \approx 7.9$, so at most 7 readings. In fact only the reading 168 itself does.
:::

::: hint exr:sdv-two-groups
Use @prop:sdv-min for each class, with $c$ the mean of all 20 marks.
:::

::: solution exr:sdv-two-groups
The mean of all 20 marks is 65 (@prop:dst-groups). For each class, @prop:sdv-min gives $\frac{1}{10} \sum (x_i - 65)^2 = 25 + 5^2 = 50$. So the sum over each class is 500, the sum over all 20 marks is 1000, and $\sigma^2 = \frac{1000}{20} = 50$. The SD is $\sqrt{50} \approx 7.07$, larger than 5, because the two means differ.
:::

::: hint exr:sdv-range
Use @prop:sdv-min with $c$ the midpoint $\frac{a + b}{2}$.
:::

::: solution exr:sdv-range
Let $c = \frac{a + b}{2}$. Each value lies from $a$ to $b$, so $|x_i - c| \leq \frac{b - a}{2}$. By @prop:sdv-min, $\sigma^2 \leq \frac1n \sum (x_i - c)^2 \leq \left(\frac{b - a}{2}\right)^2$. Take the square roots. For the list $a$, $b$ the mean is $c$ and $\sigma = \frac{b - a}{2}$.
:::

::: hint exr:sdv-sharp
Generalize the list $-2$, 0, 0, 0, 0, 0, 0, 2 of Section 4.
:::

::: solution exr:sdv-sharp
Let $n = 2k^2 \geq 2$. Take the values $-k$ and $k$ once each and $n - 2$ zeros. The mean is 0, and $\sigma^2 = \frac{k^2 + k^2}{2k^2} = 1$. The values at least $k\sigma = k$ from the mean are $-k$ and $k$. Their fraction is $\frac{2}{2k^2} = \frac{1}{k^2}$.
:::

::: hint exr:sdv-largest
Suppose that every value lies less than $\sigma$ from the mean, and compute the mean of the squared deviations.
:::

::: solution exr:sdv-largest
If $\sigma = 0$, each value satisfies $|x_i - \bar{x}| \geq 0 = \sigma$. Let $\sigma > 0$, and suppose that $(x_i - \bar{x})^2 < \sigma^2$ for each $i$. Then the mean of these squares is less than $\sigma^2$. But that mean is $\sigma^2$ by definition, a contradiction.
:::

::: hint exr:sdv-bienayme
In the proof of @thm:sdv-chebyshev, replace $k\sigma$ by $t$.
:::

::: solution exr:sdv-bienayme
(a) Let $m$ values satisfy $|x_i - \bar{x}| \geq t$. Then $n\sigma^2 = \sum (x_i - \bar{x})^2 \geq m t^2$, so $\frac{m}{n} \leq \frac{\sigma^2}{t^2}$.

(b) The bound is $\frac{192.3}{900} \approx 0.214$, so at most $0.214 \cdot 299 \approx 63.9$ waits, that is, at most 63. Such a wait is at most 42.3 or at least 102.3 minutes. Only the wait of 108 minutes is, so there is 1.

(c) The bound uses only the mean and the SD. It must also hold for a list with a few values far away. The waits lie from 43 to 108 minutes, with no long tail, so the true count is much smaller.
:::
