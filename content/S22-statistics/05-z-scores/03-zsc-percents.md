---
title: "Percents from the normal curve"
---

Many lists are close to normal: their histogram on a density scale follows a normal curve with the mean and the standard deviation of the list. For such a list, the z-score of a value and the table of $\Phi$ give the percent of the list below the value. We need no other facts about the list.

## Areas through z-scores

::: proposition prop:zsc-areas (Areas under a normal curve through z-scores)
Under the normal curve with the mean $\mu$ and the standard deviation $\sigma$, let $x < x'$ have the z-scores $z = \frac{x - \mu}{\sigma}$ and $z' = \frac{x' - \mu}{\sigma}$. Then:

1. the area to the left of $x$ is $\Phi(z)$;
2. the area to the right of $x$ is $1 - \Phi(z)$;
3. the area between $x$ and $x'$ is $\Phi(z') - \Phi(z)$.
:::

::: proof
Part 1 is @thm:nor-any, part 3. The total area under the curve is 1, also by @thm:nor-any, part 3. The vertical line at $x$ cuts the region into the parts to the left and to the right of $x$, so the area to the right is $1 - \Phi(z)$. For part 3, the region to the left of $x'$ is made of the region to the left of $x$ and the region between $x$ and $x'$. So the area between them is $\Phi(z') - \Phi(z)$.
:::

For a list that is close to normal, the areas are close to the proportions of the list. So the percent of the list below $x$ is about $100\,\Phi(z)$, with the mean and the standard deviation of the list. Work in four steps.

1. Draw a sketch of the curve, mark the values, and shade the region that the question asks for.
2. Turn the values into z-scores.
3. Read $\Phi$ from the table of @sec:nor-areas, and use $\Phi(-z) = 1 - \Phi(z)$ for negative $z$ (@prop:nor-rules).
4. Turn the area into a percent, and check it against the sketch.

::: example ex:zsc-heights (Heights of women)
The heights of the adult women of a town follow a normal curve with the mean 158 cm and the standard deviation 6 cm. These numbers are invented. What percent of the women are (a) shorter than 149 cm, (b) between 152 and 167 cm, (c) taller than 170 cm?

(a) The z-score of 149 is $\frac{149 - 158}{6} = -1.5$. The area to the left is $\Phi(-1.5) = 1 - \Phi(1.5) = 1 - 0.9332 = 0.0668$. About 6.7% of the women are shorter than 149 cm.

(b) The z-scores are $\frac{152 - 158}{6} = -1$ and $\frac{167 - 158}{6} = 1.5$. The area between them is $\Phi(1.5) - \Phi(-1) = 0.9332 - 0.1587 = 0.7745$ (@fig:zsc-percents). About 77% of the women are between 152 and 167 cm.

(c) The z-score of 170 is 2. The area to the right is $1 - \Phi(2) = 1 - 0.9772 = 0.0228$, about 2.3%.
:::

::: figure fig:zsc-percents {fig=s22-zsc-percents width=0.9}
The heights of @ex:zsc-heights. The shaded area between 152 and 167 cm is 0.7745. Under each height is its z-score.
:::

The table of @sec:nor-areas gives $\Phi$ in steps of 0.1. For a z-score between two steps, go a part of the way between the two values of the table. For example, the height 162 cm has the z-score $\frac{4}{6} = 0.667$. This is two thirds of the way from 0.6 to 0.7. So $\Phi(0.667)$ is about $0.7257 + \frac23 \cdot (0.7580 - 0.7257) = 0.7472$. A computer gives 0.7475. For most questions, two digits of the percent are enough, and the nearest step of the table is good enough.

::: remark rem:zsc-model (A model, not the data)
The answers of @ex:zsc-heights are percents of the normal curve. They are percents of the list only as far as the list follows the curve. For heights, the agreement is usually good in the middle and worse far out in the tails, where only a few people are.
:::

::: pitfall pit:zsc-not-normal (A curve that does not fit)
The waiting times of @ex:nor-waits have the mean 10 minutes and the standard deviation 8.15 minutes. The normal curve with these numbers puts the area $\Phi\left(\frac{0 - 10}{8.15}\right) = 0.11$ below 0 minutes. No wait is negative, so this percent is wrong. Before you use $\Phi$ for a list, ask whether the list is close to normal. @sec:zsc-checking gives two tests.
:::

::: example ex:zsc-two-sided (Far from the mean)
For the heights of @ex:zsc-heights, what percent of the women differ from the mean by more than 9 cm?

The heights 149 and 167 cm are 9 cm from the mean, with the z-scores $-1.5$ and 1.5. The area between them is $2\Phi(1.5) - 1 = 0.8664$ by @prop:nor-rules. So the area outside is $1 - 0.8664 = 0.1336$, about 13%. By the symmetry of the curve, each tail has half of it, 6.7%, as in part (a) of @ex:zsc-heights.
:::

::: check chk:zsc-percents
The masses of the eggs of a farm follow a normal curve with the mean 60 g and the standard deviation 5 g (invented numbers). What percent of the eggs weigh (a) less than 52 g, (b) between 58 and 68 g?
:::
