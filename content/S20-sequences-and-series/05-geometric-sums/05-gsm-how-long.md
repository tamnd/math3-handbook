---
title: "How long, and which offer?"
---

So far we knew the number of payments and found the amount or the payment. Often the question goes the other way. How many months must I save to reach a goal? How long does it take to pay back a debt with the payment that I can afford? Then the unknown $n$ is an exponent, and we need a [[logarithm]].

## The number of payments

::: example ex:gsm-months-goal (Months to a goal)
Sara saves 200 at the end of each month at 0.3 % a month. When does she first have 20 000?

By @thm:gsm-annuity she has $200 \cdot \frac{1.003^n - 1}{0.003}$ after $n$ months. Set this equal to 20 000 and solve for the power:
$$ 1.003^n - 1 = \frac{20\,000 \cdot 0.003}{200} = 0.3, \qquad 1.003^n = 1.3. $$
Take logarithms, as in S18 (@thm:xeq-solve): $n = \frac{\log 1.3}{\log 1.003} \approx 87.6$. After 87 months she has 19 848.03, and after 88 months she has 20 107.58. So she reaches the goal with payment 88, after 7 years and 4 months.
:::

The same steps work for a loan. If the payment $P$ is known, @thm:gsm-present gives an equation for $n$.

::: proposition prop:gsm-how-many (How many payments clear a debt)
A debt $L$ at the rate $i > 0$ for one period is paid back with payments $P$ at the ends of the periods.

1. If $P \le iL$, the debt never falls below $L$.
2. If $P > iL$, then $n$ equal payments clear the debt exactly when
$$ n = -\frac{\log\left(1 - \frac{iL}{P}\right)}{\log(1 + i)}. $$
:::

::: proof
1. In each period the debt first grows by $i$ times itself. If the debt is at least $L$, this interest is at least $iL \ge P$, so the payment does not bring the debt below where it was. So the debt stays at $L$ or more.
2. By @thm:gsm-present, $n$ payments clear the debt exactly when $P \cdot \frac{1 - (1 + i)^{-n}}{i} = L$. This gives $(1 + i)^{-n} = 1 - \frac{iL}{P}$. The right side lies between 0 and 1 because $0 < iL < P$, so it has a logarithm. Take logarithms: $-n \log(1 + i) = \log\left(1 - \frac{iL}{P}\right)$, and divide by $-\log(1 + i)$.
:::

The $n$ of the formula is seldom a whole number. Round it up: the last payment is then smaller than the others, and it pays the rest of the debt.

::: example ex:gsm-card (A debt on a card)
Tom owes 3000 on a card that charges 1.5 % a month. The interest of the first month is $0.015 \cdot 3000 = 45$.

If he pays 100 a month, then $1 - \frac{45}{100} = 0.55$, and $n = -\frac{\log 0.55}{\log 1.015} \approx 40.2$. So he needs 41 payments: 40 of 100, and a last one of about 15.49. If he pays 60 a month, $n \approx 93.1$, so he needs 94 payments, almost 8 years. If he pays 45 a month or less, he never clears the debt.
:::

@fig:gsm-months shows the number of months for each payment. Near 45 the number of months shoots up, and a small change of the payment makes a large change of the time. Each payment above the interest pays back debt, and the part that pays back grows by the factor $1 + i$ (@prop:gsm-principal). So a small payment above the interest still clears the debt, but only after a long time.

::: figure fig:gsm-months {fig=s20-gsm-months width=0.9}
The number of months to clear a debt of 3000 at 1.5 % a month, for monthly payments from 50 to 200. The dashed line is at the interest of one month, 45. For a payment of 100 it takes 41 months, for 60 it takes 94 months, and for 50 it takes 155 months.
:::

::: pitfall pit:gsm-rate (A rate for the wrong period)
A loan of 6000 is paid back in 12 monthly payments, at 12 % a year, added monthly. Minh puts $i = 0.12$ and $n = 12$ in @prop:gsm-payment, and he gets a payment of 968.62. But in the formula $i$ is the rate for one period. Here the period is a month, so $i = \frac{0.12}{12} = 0.01$, and the payment is $\frac{6000 \cdot 0.01}{1 - 1.01^{-12}} \approx 533.09$. Check the size: 12 payments of 968.62 would be almost twice the loan. With interest added monthly, the [[effective-rate|effective annual rate]] is $1.01^{12} - 1 \approx 12.68$ %, more than 12 %.
:::

## Comparing offers

An offer that pays later must be compared with an offer that pays now. Move every amount to one time, and compare the totals. Present values do this.

::: example ex:gsm-offers (Pay now or pay later?)
A car costs 18 000. Offer A: pay 18 000 now. Offer B: pay 5000 now and 4700 at the end of each of the next 3 years. Kim can save or borrow at 5 % a year. Which offer is cheaper for her?

The present value of offer B is $5000 + 4700 \cdot \frac{1 - 1.05^{-3}}{0.05} \approx 5000 + 12\,799.27 = 17\,799.27$. This is less than 18 000, so offer B is cheaper at 5 %, although it pays $5000 + 3 \cdot 4700 = 19\,100$ in all.

At 3 % a year the present value of offer B is about 18 294.47, so offer A is cheaper. The answer depends on the rate.
:::

@fig:gsm-offers shows the present value of offer B for rates from 0 to 10 %. At 0 % it is 19 100, the plain total. As the rate grows, the later payments are worth less now, and the curve falls. It crosses 18 000 near 4.17 %. Below that rate pay now, and above it pay later.

::: figure fig:gsm-offers {fig=s20-gsm-offers width=0.9}
The present value of offer B, 5000 now and 4700 at the end of each of 3 years, as the rate goes from 0 to 10 % a year. The dashed line is offer A, 18 000 now. The curve crosses it at a rate of about 4.17 %.
:::

::: check chk:gsm-how-long
1. A debt of 5000 at 1 % a month is paid back with 150 a month. How many payments does it take?
2. A debt of 8000 at 2 % a month is paid back with 150 a month. What happens?
3. Offer A is 10 000 now. Offer B is 3600 at the end of each of the next 3 years. Which offer is cheaper at 4 % a year?
:::
