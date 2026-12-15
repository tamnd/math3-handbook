---
title: "What 95% means"
---

The word "confidence" sounds like a feeling. In statistics it is a statement about a method: about all the samples that we could have drawn. A simulation shows what it says.

## Fifty intervals

We simulate 50 samples of 100 from a population with $p = 0.4$, and compute the 95% interval of each sample. @fig:cfi-fifty shows the result. In this simulation, 48 intervals contain $p = 0.4$, and 2 miss it. The two samples that miss gave $\hat{p} = 0.25$ and $\hat{p} = 0.51$.

::: figure fig:cfi-fifty {fig=s22-cfi-fifty width=1}
Fifty 95% confidence intervals, each from a simulated sample of 100 from a population with $p = 0.4$. The dashed line is $p$. Forty-eight intervals cross it. The two black intervals miss it.
:::

The number of misses in 50 intervals is itself random. Each interval misses with a chance of about 0.05, so on average 2.5 of 50 intervals miss. Another run of the simulation can give 0, 2, 4 or 6 misses. Over many thousands of intervals, the proportion that contains $p$ comes close to 0.948, the exact value of Section 2.

You can run this simulation with a spreadsheet, as in Chapter 8.

1. In the cells A1 to CV1, write `=IF(RAND()<0.4,1,0)`. These are 100 draws.
2. In CW1, write `=AVERAGE(A1:CV1)` for $\hat{p}$. In CX1, write `=1.96*SQRT(CW1*(1-CW1)/100)` for the margin.
3. In CY1, write `=IF(ABS(CW1-0.4)<=CX1,1,0)`. It is 1 when the interval contains 0.4.
4. Copy the row down to row 1000, and compute the mean of the column CY.

The mean of the column CY is the proportion of correct intervals. It is usually between about 0.93 and 0.96.

## The correct reading

So "95% confidence" means: the method gives an interval that contains the parameter for 95% of all samples. After we compute one interval, such as 0.489 to 0.551, there is no chance left. The parameter $p$ is a fixed number, and the interval is fixed too. Either the interval contains $p$, or it does not, and we do not know which. We trust the interval because it comes from a method that is right 95% of the time.

::: pitfall
Do not say "there is a 95% chance that $p$ is between 0.489 and 0.551". Say "we are 95% confident that $p$ is between 0.489 and 0.551", and know that this means: the method gives a correct interval for 95% of all samples.
:::

::: pitfall
A 95% confidence interval is not a statement about the next sample. If another poll of 1000 asks the same question, its $\hat{p}$ need not fall in 0.489 to 0.551 with the chance 0.95. Both polls vary around $p$, and the first interval need not be centred at $p$. For $p = 0.5$, an exact computation with the binomial distribution shows that the second $\hat{p}$ misses the first interval in about 17% of all pairs of polls.
:::

## Other levels

A 95% interval is not the only choice. A 99% interval misses less often, but it is longer.

::: definition def:cfi-critical (Critical value)
Let $0 < C < 1$. The **critical value** $z^{*}$ for the level $C$ is the number $z^{*} > 0$ with the area $C$ under the standard normal curve between $-z^{*}$ and $z^{*}$, that is, with $2\Phi(z^{*}) - 1 = C$.
:::

The function $\Phi$ increases, so $2\Phi(z) - 1$ increases from 0 at $z = 0$ towards 1, and we can find $z^{*}$ by bisection: try a value, and move up or down. The table gives the three common levels. @fig:cfi-levels shows the three areas.

| Level $C$ | 90% | 95% | 99% |
| --- | --- | --- | --- |
| $z^{*}$ | 1.645 | 1.960 | 2.576 |

::: figure fig:cfi-levels {fig=s22-cfi-levels width=1}
The middle area $C$ of the standard normal curve for $C = 0.90$, 0.95 and 0.99. A higher level needs a larger critical value.
:::

::: proposition prop:cfi-level (An interval at any level)
Let a statistic $T$ have a normal sampling distribution with the centre $\theta$ and the standard error $\operatorname{SE}$, and let $z^{*}$ be the critical value for the level $C$. Then the interval $T \pm z^{*}\operatorname{SE}$ contains $\theta$ with the chance $C$. A higher level gives a longer interval.
:::

::: proof
By @prop:cfi-turn, the interval contains $\theta$ exactly when $\left|\frac{T - \theta}{\operatorname{SE}}\right| \le z^{*}$. The $z$ score of $T$ has the standard normal distribution, so this chance is $\Phi(z^{*}) - \Phi(-z^{*}) = 2\Phi(z^{*}) - 1 = C$. If $C_1 < C_2$, then the critical values satisfy $z_1^{*} < z_2^{*}$, because $2\Phi(z) - 1$ increases. So the interval for $C_2$ is longer.
:::

::: example ex:cfi-levels-park (The park at three levels)
For the poll with $\hat{p} = 0.52$ and $n = 1000$, the estimated standard error is 0.0158. The 90% interval is $0.52 \pm 0.026$, from 0.494 to 0.546. The 95% interval is $0.52 \pm 0.031$. The 99% interval is $0.52 \pm 0.041$, from 0.479 to 0.561.
:::

::: check chk:cfi-meaning
1. A class computes 200 confidence intervals at the level 90%, each from its own random sample. About how many of them miss the parameter?
2. A student says: "My 95% interval is 0.30 to 0.38, so $p$ is in it with the chance 0.95." Correct the sentence.
3. Find the 99% confidence interval for $p$ from a sample of 400 with $\hat{p} = 0.5$.
:::
