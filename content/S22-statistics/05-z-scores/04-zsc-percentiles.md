---
title: "Percentiles"
---

Test results often come as "Lan is at the 90th percentile". This says what percent of the class is below Lan, not what percent of the points Lan got. In this section we define percentiles for a list and for a normal curve. For a normal curve, we find them with the table of $\Phi$ used backwards.

## Percentiles of a list

::: definition def:zsc-rank (Percentile rank)
The **percentile rank** of a value $x$ in a list is the percent of the values of the list that are less than $x$.
:::

::: definition def:zsc-percentile (Percentile of a list)
Let $0 < p < 100$. A $p$th **percentile** of a list is a number $c$ such that at least $p\%$ of the values are $\le c$ and at least $(100 - p)\%$ of the values are $\ge c$.
:::

::: example ex:zsc-ranks (Lan's ranks)
In the maths test of @fig:zsc-opening, 16 of the 20 scores are less than 70. So Lan's percentile rank in maths is $\frac{16}{20} = 80\%$, or 80 for short. In English, 18 of the 20 scores are less than 80, so the percentile rank is 90. The ranks agree with the z-scores of @ex:zsc-lan: the English result is better.
:::

::: example ex:zsc-height-percentiles (Percentiles of 20 heights)
The 20 invented heights of @ex:nor-heights, in order, are 156, 160, 162, 164, 165, 166, 167, 168, 169, 170, 170, 171, 172, 173, 174, 176, 178, 180, 184, 185 cm.

For the 90th percentile, at least 18 values must be $\le c$ and at least 2 values must be $\ge c$. Each number $c$ from 180 to 184 works, and no other number does. For the 50th percentile, at least 10 values must be $\le c$ and at least 10 must be $\ge c$. Only $c = 170$ works, and 170 is the median.

The quartiles of S13 are $Q_1 = 165.5$ and $Q_3 = 175$. Five values are $\le 165.5$ and fifteen are $\ge 165.5$, so $Q_1$ is a 25th percentile. In the same way, $Q_3$ is a 75th percentile.
:::

A short list can have many $p$th percentiles, as the example shows. Books and computers use different rules to pick one of them, so their answers can differ a little. For a long list the differences are small.

When a list is close to normal, the normal curve estimates percentile ranks too. The rank of $x$ is about $100\,\Phi(z)$, where $z$ is the z-score of $x$ (@prop:zsc-areas).

::: example ex:zsc-rank-normal (A rank from the curve)
In the 20 heights of @ex:zsc-height-percentiles, 15 values are less than 176 cm, so the percentile rank of 176 is 75. The normal curve gives an estimate. The z-score is $\frac{176 - 170.5}{7.41} = 0.74$. The table gives $\Phi(0.7) = 0.7580$ and $\Phi(0.8) = 0.7881$, so $\Phi(0.74) \approx 0.7580 + 0.4 \cdot 0.0301 = 0.770$. The estimate is 77, close to the true rank 75.
:::

::: pitfall pit:zsc-rank-percent (A rank is not a score)
The percentile rank 80 does not say that Lan got 80% of the points. Lan got 70 points of 100 in maths, and 80% of the class got less. A percent of the points and a percent of the class are different things.
:::

## Percentiles of a normal curve

::: definition def:zsc-normal-percentile (Percentile of a normal curve)
Let $0 < p < 100$. The $p$th **percentile of a normal curve** is the number $c$ such that the area under the curve to the left of $c$ is $\frac{p}{100}$.
:::

To find it, use the table of $\Phi$ backwards: look for the area $\frac{p}{100}$ inside the table, and read the $z$ beside it.

::: example ex:zsc-ninety (The 90th percentile of the standard curve)
Find $z$ with $\Phi(z) = 0.90$. In the table, $\Phi(1.2) = 0.8849$ and $\Phi(1.3) = 0.9032$. The number 0.90 lies between them, at $\frac{0.90 - 0.8849}{0.9032 - 0.8849} = 0.83$ of the way. So $z$ is about $1.2 + 0.083 = 1.28$ (@fig:zsc-backwards). A computer gives 1.2816.
:::

::: figure fig:zsc-backwards {fig=s22-zsc-backwards width=0.9}
The table used backwards. The area to the left of $z = 1.28$ is 0.90, so 1.28 is the 90th percentile of the standard normal curve.
:::

Write $z_p$ for the $p$th percentile of the standard normal curve, so that $\Phi(z_p) = \frac{p}{100}$. The values that we use most are below.

| $p$ | 50 | 75 | 80 | 90 | 95 | 97.5 | 99 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $z_p$ | 0 | 0.674 | 0.842 | 1.282 | 1.645 | 1.960 | 2.326 |

::: proposition prop:zsc-normal-percentile (Percentiles of any normal curve)
Let $0 < p < 100$, and let $z_p$ satisfy $\Phi(z_p) = \frac{p}{100}$. Then:

1. $\mu + z_p \sigma$ is the $p$th percentile of the normal curve with the mean $\mu$ and the standard deviation $\sigma$, and no other number has the area $\frac{p}{100}$ to its left;
2. $z_{100 - p} = -z_p$.
:::

::: proof
1. The z-score of $c = \mu + z_p \sigma$ is $z_p$. By @prop:zsc-areas, the area to the left of $c$ is $\Phi(z_p) = \frac{p}{100}$. Let $c' > c$. The area to the left of $c'$ is the area to the left of $c$ plus the area between $c$ and $c'$. The curve lies above the axis, since $e^t > 0$ for every $t$. So the area between $c$ and $c'$ is positive, and the area to the left of $c'$ is more than $\frac{p}{100}$. In the same way, each $c' < c$ has less area to its left.

2. By @prop:nor-rules, $\Phi(-z_p) = 1 - \Phi(z_p) = 1 - \frac{p}{100} = \frac{100 - p}{100}$. By part 1 with $\mu = 0$ and $\sigma = 1$, the only number with this area to its left is $z_{100 - p}$. So $z_{100 - p} = -z_p$.
:::

::: example ex:zsc-tall (The tallest tenth)
For the heights of @ex:zsc-heights, with the mean 158 cm and the standard deviation 6 cm, how tall is a woman of the tallest 10%? The 90th percentile is $158 + 1.282 \cdot 6 = 165.7$ cm. So the tallest 10% are taller than about 165.7 cm.
:::

## The quartiles of a normal curve

The 25th and the 75th percentiles of a normal curve are its quartiles. By the table and @prop:zsc-normal-percentile, they are $\mu - 0.674\sigma$ and $\mu + 0.674\sigma$. With the median $\mu$, they cut the area into four parts of 0.25 (@fig:zsc-quartiles).

::: proposition prop:zsc-normal-box (The box plot of a normal curve)
For a normal curve with the standard deviation $\sigma$:

1. the interquartile range is $1.349\sigma$, to three decimals;
2. the fences of the $1.5 \times \text{IQR}$ rule of S13 lie at $\mu \pm 2.698\sigma$, and the area outside them is 0.0070.
:::

::: proof
1. With the more exact value $z_{75} = 0.6745$, the IQR is $(\mu + 0.6745\sigma) - (\mu - 0.6745\sigma) = 1.349\sigma$.

2. The upper fence is $Q_3 + 1.5 \cdot \text{IQR} = \mu + (0.6745 + 1.5 \cdot 1.349)\sigma = \mu + 2.698\sigma$, and the lower fence is $\mu - 2.698\sigma$ in the same way. By @prop:nor-rules, the area outside both fences is $2\big(1 - \Phi(2.698)\big)$. A computer gives $\Phi(2.698) = 0.9965$, so the area is 0.0070.
:::

::: figure fig:zsc-quartiles {fig=s22-zsc-quartiles width=0.95}
The quartiles $\mu \pm 0.674\sigma$ and the median $\mu$ cut the area under a normal curve into four parts of 0.25. Below is the box plot of the curve, with dashed marks at the fences $\mu \pm 2.698\sigma$.
:::

So the rule of S13 marks about 7 values in 1000 of a large normal list as outliers. In a normal list of 20 values, an outlier by this rule is rare. A list with several outliers is probably not normal.

::: check chk:zsc-percentiles
Scores in a large test follow a normal curve with the mean 500 and the standard deviation 100 (invented numbers). (a) Find the 95th and the 5th percentiles. (b) Find the quartiles and the interquartile range.
:::
