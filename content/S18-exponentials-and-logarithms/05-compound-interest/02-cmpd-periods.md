---
title: "Interest more than once a year"
---

Bank B of the opening adds its interest each month. Many banks do this, and some add interest each quarter of a year or even each day. A rate is still given per year, but the bank splits it into equal parts. In this section we find the amount for any number of parts, and we prove that more parts always pay more.

## The compounding period

::: definition def:cmpd-period (Compounding period)
A bank adds interest to an account $n$ times a year, at equal intervals. Each interval is a **compounding period**. With the yearly rate $r$, the rate for one period is $\frac{r}{n}$.
:::

So a rate of 12 % a year, added monthly, has $n = 12$ and pays $\frac{0.12}{12} = 0.01$, or 1 %, each month. Added quarterly, it has $n = 4$ and pays 3 % each quarter. The yearly rate $r$ of an offer of this kind is its nominal rate: the rate that the bank names.

::: proposition prop:cmpd-periods (Interest $n$ times a year)
A principal $P$ earns the yearly rate $r$, added $n$ times a year. After $t$ years, with $nt$ a whole number, the amount is
$$ A = P\left(1 + \frac{r}{n}\right)^{nt}. $$
:::

::: proof
Each period multiplies the amount by $1 + \frac{r}{n}$, so the amount grows by this factor, one step per period. In $t$ years there are $nt$ periods, and @prop:dbl-formula gives the amount $P\left(1 + \frac{r}{n}\right)^{nt}$.
:::

::: example ex:cmpd-quarterly
Kim saves 5000 for 3 years at 4 % a year, added quarterly. How much does she have at the end?

Here $n = 4$, so each quarter pays $\frac{0.04}{4} = 0.01$. In 3 years there are 12 quarters. The amount is $5000 \cdot 1.01^{12} \approx 5634.13$. With interest once a year she would have $5000 \cdot 1.04^3 = 5624.32$.
:::

@fig:cmpd-steps shows the amount of 1000 at 12 % for two years, with interest added once a year, each quarter and each month. Between two periods the amount stays the same, so each graph is a staircase.

::: figure fig:cmpd-steps {fig=s18-cmpd-steps width=0.9}
1000 at 12 % a year for 2 years. The yearly staircase has 2 steps and ends at 1254.40. The quarterly staircase has 8 steps and ends at 1266.77. The monthly staircase has 24 small steps and ends at 1269.73.
:::

::: pitfall pit:cmpd-rate-per-period (The rate per period)
Ben puts 1000 at 6 % a year, added monthly, and computes $1000 \cdot 1.06^{12} \approx 2012.20$ after one year. He has used the yearly rate for each month. The rate per month is $\frac{0.06}{12} = 0.005$, and the amount is $1000 \cdot 1.005^{12} \approx 1061.68$. Check the size of an answer: 6 % of 1000 is 60, so the amount after a year must be close to 1060.
:::

## More periods pay more

The table shows 1000 after one year at 12 %, for several values of $n$. The amounts grow with $n$, but more and more slowly.

| $n$ | 1 | 2 | 4 | 12 | 52 | 365 |
|---|---|---|---|---|---|---|
| amount | 1120.00 | 1123.60 | 1125.51 | 1126.83 | 1127.34 | 1127.47 |

Why does a shorter period pay more? Split one period with the rate $s$ into two halves with the rate $\frac{s}{2}$ each. One period gives the factor $1 + s$. Two halves give
$$ \left(1 + \frac{s}{2}\right)^2 = 1 + s + \frac{s^2}{4}. $$
The extra term $\frac{s^2}{4}$ is the interest of the second half on the interest of the first half. @fig:cmpd-split shows it as the small square in the corner.

::: figure fig:cmpd-split {fig=s18-cmpd-split width=0.6}
A square of side $1 + \frac{s}{2}$ for a period split into two halves. Its area $\left(1 + \frac{s}{2}\right)^2$ is the factor of the two halves. It is made of the square 1, two strips of area $\frac{s}{2}$ and the small square $\frac{s^2}{4}$, the interest on interest inside the period.
:::

The inequality of Bernoulli turns this picture into a proof for every split.

::: proposition prop:cmpd-split (Shorter periods pay more)
Let $r > 0$, and let $n$ and $k$ be whole numbers with $n \ge 1$ and $k \ge 2$. Then
$$ \left(1 + \frac{r}{kn}\right)^{kn} > \left(1 + \frac{r}{n}\right)^{n}. $$
So if each period is split into $k$ equal periods, the amount after one year grows.
:::

::: proof
Put $s = \frac{r}{kn} > 0$. By @prop:cmpd-beats-simple with $t = k \ge 2$, $(1 + s)^k > 1 + ks = 1 + \frac{r}{n}$. Both sides are positive, so we may raise them to the power $n$ and keep the order (@prop:rtx-power-order):
$$ \left(1 + \frac{r}{kn}\right)^{kn} = \left((1 + s)^k\right)^n > \left(1 + \frac{r}{n}\right)^n. $$
:::

So monthly interest beats quarterly interest ($k = 3$), and quarterly interest beats yearly interest ($k = 4$). Daily interest with $n = 365$ beats yearly interest, but the proposition does not compare it with monthly interest, since 365 is not a multiple of 12. @exr:cmpd-not-multiple shows that the order still holds there.

@fig:cmpd-often plots the amount after one year against $n$. The points rise, but they seem to stay below 1128. Do they stop at some ceiling, or do they grow without end if the bank adds the interest every hour, every second, or more often still? We come back to this question at the end of the chapter.

::: figure fig:cmpd-often {fig=s18-cmpd-often width=0.85}
The amount of 1000 after one year at 12 %, added $n$ times a year, for $n = 1, 2, 3, \dots, 24$ and for $n = 52$ and $n = 365$. The points rise more and more slowly. The dashed line is at 1127.50.
:::

::: check chk:cmpd-periods
1. Find the amount after 2 years on 8000 at 6 % a year, added monthly.
2. An account pays 5 % a year, added each half year. What is the rate for one period, and how many periods are there in 4 years?
3. Which is larger, $1.02^{6}$ or $1.01^{12}$? Answer with @prop:cmpd-split, and then check with a calculator.
4. Explain with the extra term $\frac{s^2}{4}$ why the gain from splitting is small when the rate is small.
:::
