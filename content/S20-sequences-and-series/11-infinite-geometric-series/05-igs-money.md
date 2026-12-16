---
title: "Payments for ever"
---

In Chapter 5 we found the present value of $n$ equal payments (@thm:gsm-present). Now the payments never stop.

## The present value of a perpetuity

::: definition def:igs-perpetuity (Perpetuity)
A **perpetuity** is a payment $P$ at the end of each period, for ever.
:::

::: theorem thm:igs-perpetuity (The value of a perpetuity)
At the rate $i > 0$ for one period, a perpetuity of $P$ each period has the present value $\frac{P}{i}$.
:::

::: proof
The payment at the end of period $k$ has the present value $P(1 + i)^{-k}$ (@def:gsm-present-value). The present values form a geometric series with the first term $\frac{P}{1 + i}$ and the ratio $\frac{1}{1 + i}$, which lies between 0 and 1. By @thm:igs-sum the sum is
$$ \frac{P/(1 + i)}{1 - \frac{1}{1 + i}} = \frac{P/(1 + i)}{i/(1 + i)} = \frac{P}{i}. $$
:::

The present value of the first $n$ payments is $\frac{P}{i}\left(1 - (1 + i)^{-n}\right)$ (@thm:gsm-present). It is less than $\frac{P}{i}$ and gets as close to it as we wish. The far payments add almost nothing, because their present values are tiny (@fig:igs-perpetuity).

::: figure fig:igs-perpetuity {fig=s20-igs-perpetuity width=0.95}
A perpetuity of 100 a year at 5 %. (a) The present values of the payments of years 1 to 40, as bars; they shrink by the factor $\frac{1}{1.05}$ each year. (b) The sums of the bars: after 40 years they reach about 1716, and they approach the dashed line at 2000.
:::

There is a second way to see $\frac{P}{i}$. Put $\frac{P}{i}$ in a fund at the rate $i$. After one period the interest is $\frac{P}{i} \cdot i = P$. Pay it out, and the fund holds $\frac{P}{i}$ again. So the fund pays $P$ each period for ever and never shrinks.

::: example ex:igs-prize (A prize for ever)
A school wants a prize of 600 each year for ever. At 4 % a year the school needs a fund of $\frac{600}{0.04} = 15\,000$. A prize for only 30 years would need $600 \cdot \frac{1 - 1.04^{-30}}{0.04} \approx 10\,375$, about two thirds as much.
:::

If the payments grow by the factor $1 + g$ each period, the ratio of the series is $\frac{1 + g}{1 + i}$. For $g < i$ this ratio is less than 1, and @thm:igs-sum gives the present value $\frac{P}{i - g}$ (@exr:igs-growing). For $g \ge i$ the ratio is at least 1 and the series has no sum.

## Bonds with no end date

A government can borrow with a bond. The buyer pays now, and the government pays a fixed interest each year. Most bonds have a date when the government pays the loan back, but some have none. In Britain such undated bonds were called consols. The 4 % Consolidated Loan was first issued in 1927, partly to pay off bonds of the First World War. In 2014 it was one of eight undated government bonds still in issue, and the oldest of them went back to bonds first issued in 1752 [@hmtreasury2014]. The government repaid the 4 % loan in 2015 [@hmtreasury2014], and the last undated bonds on 5 July 2015 [@dmo2015].

::: example ex:igs-consol (The price of an undated bond)
A bond pays 4 each year, for ever, for each 100 of its face value. If buyers can get 5 % a year elsewhere, the bond is worth $\frac{4}{0.05} = 80$. If the rate falls to 3 %, it is worth $\frac{4}{0.03} \approx 133.33$. When the rates go up, the price of the bond goes down.
:::

The model treats the bond as a perpetuity. A real undated bond could be repaid, so its price also depended on the chance of repayment.

## The multiplier

A town spends 100 000 to build a road, and pays it as wages. The workers spend part of their new income in local shops, the shop owners spend part of their new income, and so on. Suppose that each person spends the same fraction $c$ of new income, with $0 < c < 1$.

::: proposition prop:igs-multiplier (The multiplier)
A first spending $X$ starts rounds of spending, and each round is the fraction $c$ of the round before, with $0 < c < 1$. Then all the rounds together are $\frac{X}{1 - c}$. The number $k = \frac{1}{1 - c}$ is the multiplier.
:::

::: proof
The rounds are $X, cX, c^2X, \dots$, a geometric series with the ratio $c$. By @thm:igs-sum the sum is $\frac{X}{1 - c}$. @fig:igs-multiplier shows the rounds for $X = 100\,000$ and $c = 0.8$.
:::

::: figure fig:igs-multiplier {fig=s20-igs-multiplier width=0.9}
The rounds of spending for $X = 100\,000$ and $c = 0.8$, in thousands. (a) Each round is a bar, 0.8 times the bar before. (b) The bars stacked one on top of the next. After ten rounds they reach about 446 000, and the whole stack approaches 500 000.
:::

For $c = 0.8$ the multiplier is $\frac{1}{0.2} = 5$, and the road starts a total spending of 500 000. For $c = 0.5$ it is only 2. In 1936 Keynes wrote that the multiplier was first brought into economic theory by R. F. Kahn [@keynes1936, Chapter 10], in an article of 1931 [@kahn1931]. In Keynes's notation $1 - \frac1k$ is the fraction spent, which is $c$ here [@keynes1936, Chapter 10]. The model is simple: in a real town people also save, pay taxes and buy goods from outside, so each round is smaller and the rounds take time.

## Looking back and ahead

This is the last chapter of the book. @fig:igs-map shows how the chapters build on each other. Chapters 1 to 3 found rules for sequences and sums, from patterns to Gauss's sum. Chapters 4 and 5 multiplied instead of added, for growth, savings and loans. Chapters 6 to 9 gave the tools of sigma notation, recursion and induction, and used them for sums of powers. Chapters 10 and 11 let the number of terms grow without end.

::: figure fig:igs-map {fig=s20-igs-map width=1}
The eleven chapters of the book as boxes. An arrow goes from a chapter to a later chapter that uses it. The paths meet in Chapter 11.
:::

The ideas go on in later books. S21 Counting and Probability works with chances, and geometric series already find some of them. Two players toss a coin in turn, and the first to get heads wins. The first player wins at toss 1, 3, 5, ..., so with the chance $\frac12 + \frac18 + \frac{1}{32} + \dots = \frac{1/2}{3/4} = \frac23$. S23 Vectors and Complex Numbers multiplies a sum by its ratio, as in Chapter 5, to show that the roots of unity add to 0. N1 Calculus studies limits of all kinds of sequences and series, finds areas under curves as Archimedes did, and treats $1 + x + x^2 + \dots = \frac{1}{1 - x}$ as a function of $x$.

::: check chk:igs-money
1. Find the present value of 250 a year for ever at 4 % a year.
2. A perpetuity at 6 % a year has the present value 5000. Find the yearly payment.
3. With $c = 0.75$, find the multiplier and the total spending from a first spending of 40 000.
:::
