---
title: "Comparing offers: the effective rate"
---

Three banks make offers for a savings account. Bank A pays 6 % a year, added monthly. Bank B pays 6.1 % a year, added once a year. Bank C pays 6.05 % a year, added quarterly. The nominal rates differ, and so do the periods, so we cannot compare the offers by their rates. We need one number for each offer that says what it pays in a whole year.

## The effective annual rate

::: definition def:cmpd-effective (Effective annual rate)
The **effective annual rate** of an offer is the rate $i$ that, with interest added once a year, gives the same amount after one year as the offer. For the yearly rate $r$ added $n$ times a year,
$$ i = \left(1 + \frac{r}{n}\right)^n - 1. $$
:::

The formula follows from @prop:cmpd-periods with $t = 1$: the offer turns $P$ into $P\left(1 + \frac{r}{n}\right)^n$, and the rate $i$ once a year turns $P$ into $P(1 + i)$. The two amounts are equal for the value of $i$ in the definition. For $n = 1$ the effective rate is the nominal rate. For $n \ge 2$ it is larger, by @prop:cmpd-split.

The effective rate does not only describe one year. It describes every whole number of years.

::: proposition prop:cmpd-effective-years (One rate for all years)
Let $i$ be the effective annual rate of the yearly rate $r$ added $n$ times a year. After $t$ whole years the offer turns $P$ into $P(1 + i)^t$.
:::

::: proof
By @prop:cmpd-periods and the law of a power of a power, the amount after $t$ years is
$$ P\left(1 + \frac{r}{n}\right)^{nt} = P\left(\left(1 + \frac{r}{n}\right)^{n}\right)^{t} = P(1 + i)^t. $$
:::

So two offers with the same effective rate give the same amount after each whole year. To compare offers, we compare their effective rates.

::: example ex:cmpd-three-banks (The three banks)
Find the effective rates of the three offers at the start of the section, and choose the best one.

Bank A: $i = 1.005^{12} - 1 \approx 0.06168$, or 6.168 %. Bank B: $i = 0.061$, or 6.1 %. Bank C: $i = \left(1 + \frac{0.0605}{4}\right)^4 - 1 \approx 0.06189$, or 6.189 %. Bank C is the best, then bank A, then bank B. The highest nominal rate, at bank B, is the worst offer. @fig:cmpd-offers shows the three rates.
:::

::: figure fig:cmpd-offers {fig=s18-cmpd-offers width=0.9}
The three offers of @ex:cmpd-three-banks. Each pair of bars shows the nominal rate (light) and the effective annual rate (dark), in percent. The vertical axis starts at 5.9 % to show the small differences.
:::

The differences look small: on 1000 for one year, bank C pays about 0.89 more than bank B. On larger sums and over many years they grow. On 50 000 for 20 years the amounts are $50\,000 \cdot \left(1 + \frac{0.0605}{4}\right)^{80} \approx 166\,162$ at bank C and $50\,000 \cdot 1.061^{20} \approx 163\,410$ at bank B.

## Loans and cards

The same rate works against you when you borrow. A card for shopping charges 2 % a month on the money that you owe. Its nominal rate is $12 \cdot 2 = 24$ % a year. Its effective rate is
$$ i = 1.02^{12} - 1 \approx 0.2682, $$
or about 26.8 %. A debt of 1000 that you do not pay grows to about 1268 in a year. @fig:cmpd-card shows the debt month by month.

::: figure fig:cmpd-card {fig=s18-cmpd-card width=0.85}
A debt of 1000 on a card at 2 % a month, for 24 months. The points are $1000 \cdot 1.02^m$ after $m$ months. The dashed line is the debt with 24 % simple interest a year. After 24 months the debt is about 1608, against 1480 with simple interest.
:::

::: pitfall pit:cmpd-months-add (Monthly rates do not add)
"1 % a month is 12 % a year." The months multiply, so 1 % a month is $1.01^{12} - 1 \approx 12.68$ % a year. In the other direction, an effective rate of 12 % a year is not 1 % a month. It is $1.12^{1/12} - 1 \approx 0.949$ % a month, a little less.
:::

## From a yearly rate to a monthly rate

A bank must sometimes pay interest for part of a year, at an effective rate $i$ that it names. For each month it uses the rate $j$ with $(1 + j)^{12} = 1 + i$, so that twelve months give one year. With the [[rational-exponent|rational exponent]] $\frac{1}{12}$,
$$ j = (1 + i)^{1/12} - 1. $$
For $i = 5$ %, $j = 1.05^{1/12} - 1 \approx 0.4074$ %. Then the factor for $t$ years is $(1 + i)^t$ even when $t$ is a fraction such as $\frac{7}{12}$: seven months give $(1 + j)^7 = (1 + i)^{7/12}$. In the same way a [[real-exponent|real exponent]] $t$ gives the model $P(1 + i)^t$ for every time $t \ge 0$.

::: check chk:cmpd-effective
1. Find the effective annual rate of 8 % a year, added quarterly.
2. Which offer is better, 4.9 % added monthly or 5 % added once a year?
3. A loan costs 1.5 % a month. Find its effective annual rate.
4. An account has the effective rate 6 % a year. Find the amount after 9 months on 2000.
:::
