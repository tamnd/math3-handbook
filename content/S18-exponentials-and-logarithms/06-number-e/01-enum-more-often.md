---
title: Interest more and more often
---

A bank pays interest at the rate $r$ a year, written as a decimal, so $r = 0.06$ for 6 %. Many banks do not wait a whole year. They split the year into $n$ equal parts, the [[compounding-period|compounding periods]], and add the interest at the end of each part.

## The amount for $n$ parts

In each part of the year the bank pays the rate $\frac{r}{n}$. So each part multiplies the amount by the growth factor $1 + \frac{r}{n}$, and after $n$ parts the amount is $P\left(1 + \frac{r}{n}\right)^n$.

::: example ex:enum-six-percent (6 % a year, more often)
A sum of 1000 earns 6 % a year. Find the amount after one year when the interest is added once, twice, 12 times and 365 times.

Once: $1000 \cdot 1.06 = 1060$. Twice: $1000 \cdot 1.03^2 = 1060.90$. 12 times: $1000 \cdot 1.005^{12} \approx 1061.68$. 365 times: $1000 \cdot \left(1 + \frac{0.06}{365}\right)^{365} \approx 1061.83$. Each extra payment helps, but the gain from 12 to 365 parts is only 15 hundredths.
:::

The largest effect comes with the largest rate, so let us take $r = 1$, that is 100 %, and $P = 1$. Then the amount after one year is
$$ a_n = \left(1 + \frac1n\right)^n. $$

| $n$ | 1 | 2 | 4 | 12 | 100 | 365 | 10 000 |
|---|---|---|---|---|---|---|---|
| $a_n$ | 2 | 2.25 | 2.441 | 2.613 | 2.705 | 2.715 | 2.718 |

@fig:enum-steps shows how the amount grows during the year. With more parts, the steps are smaller but they come more often, and the amount at the end of the year is larger.

::: figure fig:enum-steps {fig=s18-enum-steps width=0.85}
One coin at 100 % a year. The amount during the year when the interest is added once (at the end), twice, four times and 12 times. Each step multiplies the amount by $1 + \frac1n$. The final amounts are 2, 2.25, 2.441 and 2.613.
:::

## The amounts rise

The table suggests that $a_n$ rises with $n$. A table does not prove it, but the inequality of Bernoulli does. In the proof of @prop:dbl-bernoulli, the step from $n$ to $n + 1$ drops the term $nr^2$. For $n \ge 1$ and $r \ne 0$ this term is positive, so for $n \ge 2$ the inequality is strict:
$$ (1 + r)^n > 1 + nr \quad \text{for } r \ge -1, \ r \ne 0, \ n \ge 2. $$

::: proposition prop:enum-rise (More parts, more money)
For every whole number $n \ge 2$, $a_{n-1} < a_n$. So $a_1 < a_2 < a_3 < \dots$
:::

::: proof
We show that $\frac{a_n}{a_{n-1}} > 1$. Write $1 + \frac1n = \frac{n+1}{n}$ and $1 + \frac{1}{n-1} = \frac{n}{n-1}$. Then
$$ \frac{a_n}{a_{n-1}} = \frac{\left(\frac{n+1}{n}\right)^n}{\left(\frac{n}{n-1}\right)^{n-1}} = \frac{n}{n-1} \cdot \left(\frac{n+1}{n} \cdot \frac{n-1}{n}\right)^n = \frac{n}{n-1} \cdot \left(1 - \frac{1}{n^2}\right)^n. $$
For the middle step we multiplied the top and the bottom by $\frac{n}{n-1}$. Now use the strict inequality of Bernoulli with $r = -\frac{1}{n^2}$, which is at least $-1$ and not 0:
$$ \left(1 - \frac{1}{n^2}\right)^n > 1 - \frac{n}{n^2} = 1 - \frac1n = \frac{n-1}{n}. $$
So $\frac{a_n}{a_{n-1}} > \frac{n}{n-1} \cdot \frac{n-1}{n} = 1$.
:::

The same proof works for every rate $r > 0$: the amount $\left(1 + \frac{r}{n}\right)^n$ rises with $n$ (@exr:enum-any-rate). So more payments always give more money, but the table shows that the gain becomes small.

## A base near 1, an exponent that grows

::: pitfall pit:enum-one
"The base $1 + \frac1n$ comes closer and closer to 1, and every power of 1 is 1. So $a_n$ comes closer to 1." This is false: $a_n$ rises from 2. The base comes close to 1, but the exponent $n$ grows at the same time, and the two effects pull in opposite ways.
:::

Which effect wins depends on how fast each one moves. @fig:enum-balance compares three rows with the same base $1 + \frac1n$ and three different exponents. With the exponent $\sqrt{n}$, the base wins and the values fall towards 1. With the exponent $n^2$, the exponent wins and the values grow beyond every bound. With the exponent $n$, the two are in balance, and the values settle near $2.718$.

::: figure fig:enum-balance {fig=s18-enum-balance width=0.85}
Three rows with the base $1 + \frac1n$, for $n = 1, \dots, 30$. With the exponent $\sqrt n$ the values fall towards 1. With the exponent $n$ they rise and settle below 3. With the exponent $n^2$ they grow fast: at $n = 10$ the value is already $1.1^{100} \approx 13\,781$, far above the picture.
:::

::: check chk:enum-more-often
1. Compute $a_3 = \left(\frac43\right)^3$ as a fraction and as a decimal.
2. A sum of 5000 earns 4 % a year, added every three months. Find the amount after one year.
3. Check the strict inequality of Bernoulli for $r = -\frac14$ and $n = 2$.
4. Is $\left(1 + \frac{1}{100}\right)^{100}$ larger or smaller than $\left(1 + \frac{1}{99}\right)^{99}$? Give a reason with no calculator.
:::
