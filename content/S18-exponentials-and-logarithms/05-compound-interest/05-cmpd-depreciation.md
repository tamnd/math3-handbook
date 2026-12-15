---
title: "Value that falls by a percent"
---

A new car costs 20 000. After one year it is worth less, because it is used. A common rule says that a car loses the same percent of its value each year. This is compound interest with a negative rate, and the growth factor becomes a [[decay-factor|decay factor]].

## Depreciation

::: definition def:cmpd-depreciation (Depreciation)
The loss of value of an object as it gets older is its **depreciation**. With the rate $d$ of depreciation per year, $0 < d < 1$, the object loses $d$ times its value each year. Its value after $t$ years is
$$ V = V_0 (1 - d)^t, $$
where $V_0$ is the value when new.
:::

The formula is @prop:dbl-formula with the decay factor $1 - d$: each year keeps $1 - d$ of the value. So depreciation of this kind is [[exponential-decay|exponential decay]]. For the car with $d = 15$ %, the values after 1, 2 and 5 years are 17 000, 14 450 and about 8874.

Another rule takes off the same amount each year: the car loses 2000 a year and is worth nothing after 10 years. This is linear depreciation. @fig:cmpd-car compares the two rules. The rule of percents takes off large amounts at the start, when the value is large, and less and less later.

::: figure fig:cmpd-car {fig=s18-cmpd-car width=0.9}
A car of 20 000 during 12 years. The points $20\,000 \cdot 0.85^t$ fall by 15 % of the value each year and never reach 0. The line falls by 2000 each year and reaches 0 after 10 years. The two rules give equal values at $t = 0$ and again between years 6 and 7.
:::

::: proposition prop:cmpd-loss (The loss in each year)
Under depreciation at the rate $d$, the loss in year $t + 1$ is $d V_0 (1 - d)^t$. These losses fall from year to year, and their sum over the first $n$ years is $V_0 - V_0(1 - d)^n$.
:::

::: proof
The value falls from $V_0(1 - d)^t$ to $V_0(1 - d)^{t+1}$, so the loss is $V_0(1 - d)^t\big(1 - (1 - d)\big) = d V_0 (1 - d)^t$. Each loss is $1 - d < 1$ times the loss before it, so the losses fall. The losses of the first $n$ years together are the drop from $V_0$ to $V_0(1 - d)^n$.
:::

::: example ex:cmpd-find-rate (Find the rate)
A machine cost 20 000 and is worth 11 000 after 3 years. Find the rate of depreciation, if the machine loses the same percent each year.

We need $(1 - d)^3 = \frac{11\,000}{20\,000} = 0.55$. So $1 - d = 0.55^{1/3} \approx 0.8193$, and $d \approx 0.181$. The machine loses about 18.1 % of its value each year.
:::

::: pitfall pit:cmpd-up-down (Down and up again)
A share falls by 20 % in one year and rises by 20 % the next year. It does not come back to its first value: the factors give $0.8 \cdot 1.2 = 0.96$, a loss of 4 %. To undo a fall of 20 %, the share must rise by 25 %, since $0.8 \cdot 1.25 = 1$.
:::

## Inflation

Prices also change by percents. If prices rise by 3 % a year, a basket of goods that costs 100 now costs $100 \cdot 1.03^t$ after $t$ years. This rise of the prices is inflation. Turn the question around: what does 100 buy in the future? The same money buys $\frac{1}{1.03^t} = \left(\frac{1}{1.03}\right)^t$ of the basket, so the value of money decays with the factor $\frac{1}{1.03} \approx 0.971$ each year (@fig:cmpd-inflation).

::: figure fig:cmpd-inflation {fig=s18-cmpd-inflation width=0.85}
The value of 100 in goods of today, with prices that rise by 3 % a year. The points $100 \cdot 1.03^{-t}$ fall to 74.4 after 10 years, 55.4 after 20 years and 41.2 after 30 years.
:::

So savings at 2 % a year lose value when the prices rise by 3 % a year. After a year, 100 has grown to 102, but the basket costs 103. The real growth factor is $\frac{1.02}{1.03} \approx 0.990$, a loss of about 1 % a year.

## A question for the next chapter

Go back to @fig:cmpd-often. Take the simplest numbers: 1 at 100 % a year, so $r = 1$. Added once a year, it gives 2. Added $n$ times a year, it gives $\left(1 + \frac{1}{n}\right)^n$.

| $n$ | 1 | 2 | 4 | 12 | 365 | 1000 |
|---|---|---|---|---|---|---|
| $\left(1 + \frac1n\right)^n$ | 2 | 2.25 | 2.4414 | 2.6130 | 2.7146 | 2.7169 |

By @prop:cmpd-split the numbers grow when $n$ is multiplied by a whole number. Do they grow without end, so that a bank that adds interest every second pays any amount you like? Or do they stop below some ceiling? @fig:cmpd-question shows the first values. Jacob Bernoulli asked this question in 1683 [@maor1994], and Chapter 6 answers it.

::: figure fig:cmpd-question {fig=s18-cmpd-question width=0.85}
The points $\left(n, \left(1 + \frac1n\right)^n\right)$ for $n = 1, 2, \dots, 40$. They start at 2 and 2.25, rise more and more slowly, and stay below 2.72.
:::

::: check chk:cmpd-depreciation
1. A phone costs 600 and loses 25 % of its value each year. Find its value after 3 years.
2. A car loses 12 % of its value each year. Which percent of its first value is left after 5 years?
3. Prices rise by 2 % a year. What does 1000 of today buy after 10 years, in money of today?
4. Compute $\left(1 + \frac{1}{10}\right)^{10}$ to four decimal places. Is it between the values for $n = 4$ and $n = 12$ in the table?
:::
