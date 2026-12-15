---
title: Estimates with a trend line
---

Mai measures her bean plant every two days. The table gives the height of the plant in centimetres.

| day | 2 | 4 | 6 | 8 | 10 | 12 |
|---|---|---|---|---|---|---|
| height (cm) | 5 | 6 | 10 | 14 | 15 | 19 |

How tall was the plant on day 7, when she did not measure it? How tall will it be on day 14? A trend line gives estimates for both questions. In this section we use it, and we see which estimates we can trust.

## The trend line of the plant

The left group, days 2, 4 and 6, has the point of the means $(4, 7)$, since $5 + 6 + 10 = 21$. The right group, days 8, 10 and 12, has $(10, 16)$, since $14 + 15 + 19 = 48$. The slope is $\frac{16 - 7}{10 - 4} = \frac{9}{6} = \frac{3}{2}$, and the trend line is $y = 7 + \frac{3}{2}(x - 4)$, that is, $y = \frac{3}{2}x + 1$. @fig:trd-plant shows the data and the line.

::: figure fig:trd-plant {fig=s14-trd-plant width=0.65}
The heights of the bean plant and the trend line $y = \frac{3}{2}x + 1$. The estimate for day 7 lies between the data, and the estimate for day 14 lies to the right of the data.
:::

The slope of a trend line is a [[rate]], as in Chapter 2. Here it says that the plant grows about $\frac{3}{2}$ cm a day.

::: proposition prop:trd-rate (The slope as a rate)
On the line $y = mx + b$, if $x$ grows by $h$, then $y$ grows by $mh$.
:::

::: proof
At $x$ the line gives $mx + b$, and at $x + h$ it gives $m(x + h) + b = mx + b + mh$. The difference is $mh$.
:::

So by the trend line the plant grows about $\frac{3}{2} \times 4 = 6$ cm in 4 days. The proposition holds for the line, not for the data: from day 4 to day 8, the plant grew 8 cm.

## Inside and outside the data

::: example ex:trd-day7 (An estimate inside the data)
Estimate the height of the plant on day 7.

Step 1. The trend line is $y = \frac{3}{2}x + 1$.

Step 2. At $x = 7$ it gives $\frac{3}{2} \times 7 + 1 = \frac{21}{2} + 1 = 11.5$.

So the plant was about 11.5 cm tall on day 7. Day 7 lies between the measured days 6 and 8, where the plant was 10 cm and 14 cm tall. The estimate lies between these heights, so it is believable. This is [[linear-interpolation]] along the trend line.
:::

::: example ex:trd-day14 (An estimate a little outside the data)
At $x = 14$ the trend line gives $\frac{3}{2} \times 14 + 1 = 22$. So the plant may be about 22 cm tall on day 14. Day 14 lies outside the measured days, so this estimate is a guess: it assumes that the plant keeps the same rate of growth for two more days. For a short time after the data this is often reasonable.
:::

::: example ex:trd-day365 (A non-example: far outside the data)
At $x = 365$ the trend line gives $\frac{3}{2} \times 365 + 1 = 548.5$. A bean plant more than 5 m tall after one year is not believable. The plant stops growing, and the line knows nothing about that. A trend line describes the data, and it can mislead far outside them.
:::

::: pitfall pit:trd-cause (A trend is not a cause)
In summer, a town sells more ice cream, and more people swim. The scatter plot of ice cream sold and swimmers per day rises. Lan says that ice cream makes people swim. But both quantities grow with the heat of the day. A trend between two quantities shows that they go together, not that one causes the other.
:::

::: check chk:trd-predict
1. Use the trend line $y = \frac{3}{2}x + 1$ to estimate the height of the plant on day 9.
2. By the trend line, how much does the plant grow in 10 days?
3. A trend line for the mass of a puppy is $w = 2t + 3$, with $w$ in kilograms and $t$ in months, from data for the months 2 to 8. Estimate the mass at 5 months. Should you trust the estimate for 120 months? Explain.
4. Towns with more shops also have more schools. Do the shops cause the schools? Explain.
:::
