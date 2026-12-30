---
title: "Present value and paying back a loan"
---

A saver pays now and gets the money later. A borrower gets the money now and pays later. To compare money at different times, we move each amount to one moment of time. For a saver this moment is the end, and for a borrower it is the start.

## The present value

::: definition def:gsm-present-value (Present value)
Let the rate be $i > 0$ for one period. The **present value** of an amount $A$ that is paid after $k$ periods is
$$ \frac{A}{(1 + i)^k} = A(1 + i)^{-k}. $$
It is the amount that grows to $A$ in $k$ periods at the rate $i$.
:::

You met present values in S18 (@sec:cmpd-yearly). For example, at 5 % a year the present value of 1000 in 3 years is $1000 \cdot 1.05^{-3} \approx 863.84$. If you put 863.84 in the bank now, you have 1000 in 3 years. Moving an amount $k$ periods back divides it by $(1 + i)^k$, and moving it $k$ periods forward multiplies it by $(1 + i)^k$.

::: theorem thm:gsm-present (The present value of an annuity)
An annuity has $n$ payments $P$, at the ends of the periods $1, 2, \dots, n$, at the rate $i > 0$ for one period. The present values of the payments add up to
$$ V = P \cdot \frac{1 - (1 + i)^{-n}}{i}. $$
:::

::: proof
The payment at the end of period $k$ has the present value $P(1 + i)^{-k}$. So
$$ V = P(1 + i)^{-1} + P(1 + i)^{-2} + \dots + P(1 + i)^{-n}. $$
This is a geometric series with $n$ terms, the first term $P(1 + i)^{-1}$ and the ratio $(1 + i)^{-1}$, which is less than 1. By @thm:gsm-sum,
$$ V = \frac{P}{1 + i} \cdot \frac{1 - (1 + i)^{-n}}{1 - (1 + i)^{-1}}. $$
The bottom is $1 - \frac{1}{1 + i} = \frac{i}{1 + i}$, so the factors $1 + i$ cancel and $V = P \cdot \frac{1 - (1 + i)^{-n}}{i}$.
:::

@fig:gsm-present shows the five terms of the sum for 1000 a year at 6 %. The later the payment, the smaller its present value. Together they are worth $1000 \cdot \frac{1 - 1.06^{-5}}{0.06} \approx 4212.36$ now.

::: figure fig:gsm-present {fig=s20-gsm-present width=0.95}
Five payments of 1000 at the ends of years 1 to 5 on a time line, at 6 % a year. Each arrow moves a payment back to year 0. The bars at year 0 are the present values 943.40, 890.00, 839.62, 792.09 and 747.26. Without rounding, they add up to 4212.36.
:::

The value $V$ at the start and the value $A$ of @thm:gsm-annuity at the end belong together: $V(1 + i)^n = P \cdot \frac{(1 + i)^n - 1}{i} = A$. So $V$ is the present value of $A$, as it must be.

## The payment of a loan

A bank lends $L$ now and gets $n$ equal payments $P$ back. At the rate $i$ of the loan, the payments must be worth $L$ now. In S18 you proved this in @exr:cmpd-loan-present. So $L = V$, and we solve for $P$.

::: proposition prop:gsm-payment (The payment of a loan)
A loan $L$ at the rate $i > 0$ for one period is paid back with $n$ equal payments at the ends of the periods. Each payment is
$$ P = \frac{L i}{1 - (1 + i)^{-n}}. $$
:::

::: proof
The debt is zero after the last payment exactly when the payments are worth $L$ now, as in @prop:cmpd-loan and @exr:cmpd-loan-present. By @thm:gsm-present this means $P \cdot \frac{1 - (1 + i)^{-n}}{i} = L$. Multiply by $i$ and divide by $1 - (1 + i)^{-n}$, which is positive.
:::

Multiply the top and the bottom by $(1 + i)^n$, and you get $P = \frac{L i (1 + i)^n}{(1 + i)^n - 1}$, the form of @prop:cmpd-loan.

## A repayment table

::: definition def:gsm-repayment-table (Repayment table)
A **repayment table** of a loan has one row for each payment. A row shows the payment, the interest for the period, the part of the payment that pays back the debt, and the debt after the payment.
:::

In each period the interest is $i$ times the debt at the start of the period. The payment first pays this interest. The rest of the payment pays back a part of the debt. Kenji borrows 20 000 at 6 % a year for 5 years. By @prop:gsm-payment, he pays $P = \frac{20\,000 \cdot 0.06}{1 - 1.06^{-5}} \approx 4747.93$ each year. Here is his repayment table, with each amount rounded to two decimal places.

| year | payment | interest | paid back | debt after |
|---|---|---|---|---|
| 1 | 4747.93 | 1200.00 | 3547.93 | 16 452.07 |
| 2 | 4747.93 | 987.12 | 3760.81 | 12 691.26 |
| 3 | 4747.93 | 761.48 | 3986.45 | 8704.81 |
| 4 | 4747.93 | 522.29 | 4225.64 | 4479.17 |
| 5 | 4747.92 | 268.75 | 4479.17 | 0.00 |

The rounding leaves 0.01 over at the end, so the last payment is 0.01 smaller. In all, Kenji pays $5 \cdot 4747.93 - 0.01 = 23\,739.64$, so the loan costs him 3739.64 in interest.

Look at the column "paid back": $3760.81 \approx 1.06 \cdot 3547.93$, and $3986.45 \approx 1.06 \cdot 3760.81$. The parts that pay back the debt grow by the factor 1.06 each year.

::: proposition prop:gsm-principal (The parts that pay back the debt)
A loan $L$ at the rate $i > 0$ for one period is paid back with $n$ equal payments $P$. Let $c_k$ be the part of payment $k$ that pays back the debt. Then $c_1 = P - iL$, and $c_{k+1} = (1 + i)c_k$ for each $k$. So $c_1, c_2, \dots, c_n$ is a geometric sequence with ratio $1 + i$, and its sum is $L$.
:::

::: proof
Let $B_k$ be the debt after payment $k$, with $B_0 = L$. Payment $k + 1$ pays the interest $iB_k$, so $c_{k+1} = P - iB_k$, and the debt falls to $B_k - c_{k+1}$. In particular $c_1 = P - iL$. Since $B_k = B_{k-1} - c_k$,
$$ c_{k+1} = P - iB_k = P - iB_{k-1} + ic_k = c_k + ic_k = (1 + i)c_k. $$
The parts $c_1, \dots, c_n$ together pay back the whole debt, because the debt is zero after the last payment. So their sum is $L$.
:::

The proposition gives a check of @prop:gsm-payment. By @thm:gsm-sum the parts add up to $c_1 \cdot \frac{(1 + i)^n - 1}{i}$. With $c_1 = P - iL$ this sum is $L$ exactly when $P\left((1 + i)^n - 1\right) = iL(1 + i)^n$, which is the payment of @prop:cmpd-loan again.

## Long loans

For a long loan the interest takes most of the early payments. Ana and Tom buy a flat with a loan of 200 000 at 4 % a year for 25 years. Their payment is $\frac{200\,000 \cdot 0.04}{1 - 1.04^{-25}} \approx 12\,802.39$ a year. The interest of the first year is 8000, so only 4802.39 of the first payment pays back the debt. In all they pay $25 \cdot 12\,802.39 \approx 320\,060$, which is 120 060 more than the loan. @fig:gsm-split shows how each payment splits. The debt falls slowly at first: after 15 of the 25 years, 103 838.87 is still owed, more than half of the loan.

::: figure fig:gsm-split {fig=s20-gsm-split width=0.9}
The 25 yearly payments of 12 802.39 on a loan of 200 000 at 4 %. The dark part of each bar is the interest, and the light part pays back the debt. The light parts grow by the factor 1.04 each year, from 4802.39 to about 12 310.
:::

::: check chk:gsm-loans
1. Find the present value of 5000 in 4 years at 3 % a year.
2. Find the present value of 60 payments of 300, one at the end of each month, at 0.5 % a month.
3. A loan of 9000 at 1 % a month is paid back in 24 equal monthly payments. Find the payment and the first row of the repayment table.
4. In Kenji's table, the first part that pays back the debt is 3547.93. Use @prop:gsm-principal to find the part in year 5 without the table.
:::
