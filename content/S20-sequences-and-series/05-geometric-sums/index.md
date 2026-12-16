---
title: "Sums of geometric sequences: savings and loans"
---

Sara pays 100 into a savings plan at the end of each month for 10 years. The plan pays 0.4 % a month, and adds the interest at the end of each month. In all she pays in $120 \cdot 100 = 12\,000$. How much does the plan hold after her last payment? Is it 12 000 and a little interest, or more?

::: figure fig:gsm-opening {fig=s20-gsm-opening width=0.9}
Sara's plan during 120 months. The straight line is the money that she paid in, 100 a month. The curve is the amount in the plan. The gap between them is the interest, and it grows faster each year.
:::

@fig:gsm-opening shows the answer: after 10 years the plan holds about 15 363, so 3363 of it is interest. The first payment grew for 119 months, the second for 118 months, and the last one did not grow at all. So the amount is a sum of 120 terms of a geometric sequence. In this chapter we add up geometric sequences of any length and with any ratio. Then we use the sums to save for a goal, to price a loan, to make a repayment table and to compare offers.

::: note {for=teachers}
S18 Chapter 5 proved the sum $1 + m + \dots + m^{n-1}$ and used it for a yearly savings plan and a yearly loan (@prop:cmpd-sum, @prop:cmpd-savings, @prop:cmpd-loan). This chapter builds on those results and does not repeat them. @sec:gsm-formula sums a geometric sequence with any first term and any ratio, starting from an old example in the Rhind papyrus. @sec:gsm-factor turns the sum into the factor rule $x^n - 1 = (x - 1)(x^{n-1} + \dots + 1)$ and uses negative ratios. @sec:gsm-savings defines an annuity and finds its value, also with payments that grow. @sec:gsm-loans defines the present value, finds the payment of a loan and builds a repayment table. @sec:gsm-how-long finds the number of payments with logarithms and compares offers. Two errors are common: a wrong count of the terms, and a yearly rate used for a month. Ask students to write the first term, the last term and the rate for one period before they use a formula.
:::

## Goals

After this chapter you can:

1. find the sum of the first $n$ terms of a geometric sequence, for any ratio;
2. factor $x^n - 1$ and $x^n - y^n$, and use the factors to show that some numbers are not prime;
3. find the value of an annuity, with payments at the end or at the start of each period, and with payments that grow;
4. find the present value of a payment and of an annuity, the payment of a loan, and the rows of a repayment table;
5. find the number of payments that reach a goal or clear a debt, and compare offers by their present values.

## What you need

From Chapter 3 you need the [[sum-of-first-terms|sum of the first n terms]] $S_n$ of a [[number-sequence|sequence]], and the [[arithmetic-series|arithmetic series]]. From Chapter 4 you need [[geometric-sequence|geometric sequences]], with their first term $a$ and their [[common-ratio|common ratio]] $r$, and the formula $a_n = ar^{n-1}$ for the terms. From S18 you need [[compound-interest]] with a [[compounding-period]] and a [[growth-factor]] (S18 Chapter 5), and the [[logarithm]] to solve an [[exponential-equation]] (S18 Chapters 7 and 9).
