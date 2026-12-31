---
title: "How many values lie far from the mean?"
---

An SD is useful because it tells how much of a list lies near the mean. For a list whose histogram follows a normal curve, about 68% of the values lie within one SD of the mean and about 95% within two SDs (@cor:nor-rule). Many lists do not follow a normal curve. The geyser waits have two peaks, and the ozone readings are skewed. Is there a bound that holds for every list?

## The inequality of Chebyshev

::: theorem thm:sdv-chebyshev (The inequality of Chebyshev for a list)
Let a list of $n$ values have the mean $\bar{x}$ and the SD $\sigma > 0$, and let $k > 0$. Then at most the fraction $\frac{1}{k^2}$ of the values satisfy $|x_i - \bar{x}| \geq k\sigma$.
:::

::: proof
Let $m$ be the number of values with $|x_i - \bar{x}| \geq k\sigma$. Call them the far values. By the definition of $\sigma$,
$$ n\sigma^2 = \sum_{i=1}^{n} (x_i - \bar{x})^2 \geq \sum_{\text{far } i} (x_i - \bar{x})^2 \geq m \cdot k^2 \sigma^2 . $$
The first inequality drops the terms of the values that are not far, and these terms are not negative. The second holds because each far value has $(x_i - \bar{x})^2 \geq k^2 \sigma^2$. Divide by $n k^2 \sigma^2 > 0$: $\frac{m}{n} \leq \frac{1}{k^2}$.
:::

With $k = 2$, at most $\frac14$ of each list lies 2 or more SDs from the mean. So at least 75% lies within 2 SDs. With $k = 3$, at least $1 - \frac19 \approx 88.9$% lies within 3 SDs. For $k \leq 1$ the bound is 1 or more, and it says nothing.

::: example ex:sdv-ozone (The ozone readings)
The 116 ozone readings have the mean 42.13 ppb and the SD 32.85 ppb. The mean minus 2 SDs is negative, and no reading is negative. The mean plus 2 SDs is 107.8 ppb. Only 7 days, or 6.0%, have 107.8 ppb or more (@fig:sdv-chebyshev). The theorem allows up to 25%.
:::

::: figure fig:sdv-chebyshev {fig=s22-sdv-chebyshev width=1}
The ozone readings of 116 days in New York in 1973 [@chambers1983]. The darker bars lie beyond the mean plus 2 SDs. They hold 6.0% of the days.
:::

@fig:sdv-bound compares the bound with the two real lists for several values of $k$. The real percents lie far below the bound. The bound must hold for every list, also for strange ones, so it is cautious.

::: figure fig:sdv-bound {fig=s22-sdv-bound width=0.85}
The percent of values at least $k$ SDs from the mean, for the geyser waits and the ozone readings, and the bound $\frac{100}{k^2}$ of Chebyshev.
:::

## The bound cannot be improved

Some list reaches the bound exactly. Take the 8 values $-2$, 0, 0, 0, 0, 0, 0, 2. The mean is 0, and the variance is $\frac{4 + 4}{8} = 1$, so $\sigma = 1$. The two values $\pm 2$ lie exactly 2 SDs from the mean, and they are $\frac28 = \frac14$ of the list. So no better bound than $\frac{1}{k^2}$ holds for every list with $k = 2$.

::: pitfall pit:sdv-normal-rule (The 68-95 rule is not a theorem about every list)
The percents 68% and 95% hold for lists that follow a normal curve. For other lists use the theorem of Chebyshev. For example, only 59.5% of the geyser waits lie within one SD of the mean, because the histogram has two peaks.
:::

::: check chk:sdv-chebyshev
1. A list has the mean 50 and the SD 10. At least what percent of it lies strictly between 30 and 70?
2. Give a list of 18 values that reaches the bound of Chebyshev with $k = 3$.
3. Can 30% of a list lie 2 or more SDs from its mean?
:::
