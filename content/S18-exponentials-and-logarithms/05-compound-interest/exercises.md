---
title: Exercises
---

::: exercise exr:cmpd-amounts {level=1}
Find the amount after 6 years on 3000 at 4 % a year, with the interest added (a) once a year, (b) each quarter, (c) each month.
:::

::: exercise exr:cmpd-present-values {level=1}
Find the present value of 15 000 in 10 years, at 3 % a year and at 6 % a year. Why is the present value smaller at the higher rate?
:::

::: exercise exr:cmpd-effective-rates {level=1}
Find the effective annual rate of each offer: (a) 9 % a year added monthly, (b) 9 % a year added each half year, (c) 2.5 % a quarter.
:::

::: exercise exr:cmpd-sums {level=1}
Use @prop:cmpd-sum to compute (a) $1 + 1.1 + 1.1^2 + 1.1^3 + 1.1^4$, (b) $1 + \frac12 + \frac14 + \dots + \frac{1}{2^9}$.
:::

::: exercise exr:cmpd-laptop {level=1}
A laptop costs 1500 and loses 30 % of its value each year. Find its value after 4 years. After how many whole years is it first worth less than 300?
:::

::: exercise exr:cmpd-simple-compound {level=1}
Find the amount after 10 years on 5000 at 7 % a year with simple interest and with compound interest added once a year. How large is the interest on interest?
:::

::: exercise exr:cmpd-double-rate {level=2}
Which yearly rate doubles a sum in 8 years? Which yearly rate triples a sum in 20 years? Give the rates to two decimal places of a percent.
:::

::: exercise exr:cmpd-not-multiple {level=2}
(a) Compute the amount of 1000 after one year at 12 %, added monthly and added daily, with $n = 365$.

(b) Explain why @prop:cmpd-split does not say which of the two amounts is larger.

(c) Use @prop:cmpd-split to show that $n = 24$ pays more than $n = 12$, and that $n = 730$ pays more than $n = 365$.
:::

::: exercise exr:cmpd-three-offers {level=2}
Offer A pays 7 % a year, added once a year. Offer B pays 6.8 % a year, added monthly. Offer C pays 6.85 % a year, added daily, with $n = 365$. Rank the offers.
:::

::: exercise exr:cmpd-monthly-plan {level=2}
Ben pays 100 into an account at the end of each month for 5 years. The account pays 6 % a year, added monthly. How much does he have after the last payment? How much of it is interest?
:::

::: exercise exr:cmpd-car-loan {level=2}
A loan of 15 000 for a car runs for 3 years at 6 % a year, added monthly. It is paid back in 36 equal payments at the ends of the months. Find the payment, and the total interest.
:::

::: exercise exr:cmpd-real-growth {level=2}
A savings account pays 4 % a year, and prices rise by 2.5 % a year. By which factor does the real value of the savings grow each year? What is 10 000 saved now worth after 10 years, in money of today?
:::

::: exercise exr:cmpd-half-value {level=2}
A car loses 15 % of its value each year. After how many whole years is it first worth less than half of its first value? Which rate of depreciation halves the value in exactly 4 years?
:::

::: exercise exr:cmpd-start-of-year {level=2}
Lan pays $D$ into an account at the start of each year for $n$ years, at the rate $r$. Show that at the end of year $n$ she has $D(1 + r) \cdot \frac{(1 + r)^n - 1}{r}$. Compare with @prop:cmpd-savings.
:::

::: exercise exr:cmpd-two-accounts {level=2}
Account A starts with 10 000 at 3 % a year, and account B starts with 6000 at 6 % a year. Both add the interest once a year. Explain why B must pass A at some time, and find the first whole year in which B holds more.
:::

::: exercise exr:cmpd-loan-present {level=3}
A loan $L$ at the rate $r$ is paid back by $n$ payments $R$ at the ends of the years, as in @prop:cmpd-loan. Show that the present values of the payments add up to $L$:
$$ \frac{R}{1 + r} + \frac{R}{(1 + r)^2} + \dots + \frac{R}{(1 + r)^n} = L. $$
:::

::: exercise exr:cmpd-forever {level=3}
A fund holds $L$ at the rate $r$ a year, and pays out $R$ at the end of each year. Use @prop:cmpd-loan to show: if $R = rL$, the fund stays at $L$ for ever; if $R < rL$, it grows; if $R > rL$, it is empty after some years. How much must a fund hold at 4 % to pay a prize of 5000 each year for ever?
:::

::: exercise exr:cmpd-ceiling {level=3}
Let $0 < r < 1$. Show that for every whole number $n \ge 1$,
$$ \left(1 + \frac{r}{n}\right)^n < \frac{1}{1 - r}. $$
So 1000 at 12 % a year can never grow beyond about 1136.36 in one year, however often the interest is added.
:::

## Talk about it

1. A bank advertises "the highest rate in town" with its nominal rate. Another bank advertises its effective rate. Which number should a law ask the banks to show, and why?
2. Is it better to pay a loan back early, if the bank allows it? Talk about the interest that you save and the money that you no longer have.
3. Project: find the rates of two real savings accounts and one loan, with their compounding periods. Compute the effective rates and compare them with the rates that the banks publish.
4. A grandparent saved 100 at 5 % a year in 1950 and forgot about it. How much would it be in 2050? Why are such stories rare in real life?
