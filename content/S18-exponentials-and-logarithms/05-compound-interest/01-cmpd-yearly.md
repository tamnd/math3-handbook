---
title: "Interest once a year"
---

In S9 you saved 10 000 at 10 % a year, and the bank added the [[interest]] to the [[principal]] at the end of each year. After three years you had $10\,000 \cdot 1.1^3 = 13\,310$. With the language of Chapter 1, the money grows by a fixed factor. In this section we use this view to answer new questions: how much to save now, and which rate turns one amount into another.

## Compound interest as growth by a factor

From now on we write an [[interest-rate]] as a decimal: 5 % is $r = 0.05$. In one year the amount goes up by $r$ times itself, so it is multiplied by $1 + r$.

::: proposition prop:cmpd-yearly (Interest once a year)
A principal $P$ earns compound interest at the rate $r$ a year, added at the end of each year. After $t$ whole years the amount is
$$ A = P (1 + r)^t. $$
:::

::: proof
Each year multiplies the amount by $1 + r$. So the amount grows by the fixed factor $1 + r$, with the initial value $P$, and @prop:dbl-formula gives $A = P(1 + r)^t$ after $t$ steps.
:::

So the principal is the [[initial-value|initial value]] and $1 + r$ is the [[growth-factor|growth factor]]. Compound interest is [[exponential-growth|exponential growth]] with one step per year. @fig:cmpd-ladder shows the steps for 1000 at 5 %.

::: figure fig:cmpd-ladder {fig=s18-cmpd-ladder width=0.95}
1000 at 5 % a year. (a) Forward in time: each year multiplies the amount by 1.05. (b) Backward in time: each year back divides by 1.05. The amount 1000 now has the value 952.38 one year earlier and 907.03 two years earlier.
:::

## Simple and compound interest in the long run

With simple interest at the rate $r$, the principal earns $Pr$ each year, and the amount after $t$ years is $P(1 + rt)$. This is a linear rule. With compound interest the amount is $P(1 + r)^t$. In Chapter 1 you proved the inequality of Bernoulli, $(1 + r)^t \ge 1 + rt$. It says that compound interest never pays less than simple interest. Its proof gives more.

::: proposition prop:cmpd-beats-simple (Compound interest pays more)
Let $P > 0$ and $r > 0$. For every whole number $t \ge 2$,
$$ P(1 + r)^t > P(1 + rt). $$
For $t = 0$ and $t = 1$ the two amounts are equal.
:::

::: proof
For $t = 0$ both sides are $P$, and for $t = 1$ both sides are $P(1 + r)$. For $t = 2$, $(1 + r)^2 = 1 + 2r + r^2 > 1 + 2r$, since $r^2 > 0$. Suppose that $(1 + r)^t > 1 + rt$ for some $t \ge 2$. Multiply by the positive number $1 + r$:
$$ (1 + r)^{t+1} > (1 + rt)(1 + r) = 1 + r(t + 1) + r^2 t > 1 + r(t + 1). $$
So the inequality goes from each $t$ to $t + 1$, and it holds for every $t \ge 2$. Multiply by $P > 0$.
:::

The gap is small at the start and large later. @fig:cmpd-race shows 1000 at 6 % for 30 years. With simple interest the amount reaches 2800. With compound interest it reaches $1000 \cdot 1.06^{30} \approx 5743.49$, more than twice as much.

::: figure fig:cmpd-race {fig=s18-cmpd-race width=0.85}
1000 at 6 % a year for 30 years. Simple interest gives the line $1000(1 + 0.06t)$, and compound interest gives the points $1000 \cdot 1.06^t$. The shaded gap is the interest on interest. After 30 years it is 2943.49.
:::

## Present value

How much must you save today to have 10 000 in 5 years, at 5 % a year? We need $P$ with $P \cdot 1.05^5 = 10\,000$. We divide:
$$ P = \frac{10\,000}{1.05^5} = 10\,000 \cdot 1.05^{-5} \approx 7835.26. $$
The number $P$ is the present value of 10 000 in 5 years. In general the present value of an amount $A$ in $t$ years is $P = A(1 + r)^{-t}$. The negative exponent runs the clock backwards, as in @sec:dbl-back-in-time.

::: example ex:cmpd-present (Which gift is worth more?)
Lan can get 5000 now or 6000 in 4 years. The bank pays 4 % a year. Which gift is worth more?

The present value of 6000 in 4 years is $6000 \cdot 1.04^{-4} \approx 5128.83$. This is more than 5000, so the later gift is worth more. In other words, 5000 saved now grows to only $5000 \cdot 1.04^4 \approx 5849.29$ in 4 years.
:::

## Which rate?

Which yearly rate doubles a sum in 10 years? We need $(1 + r)^{10} = 2$. The number $1 + r$ is positive, so it is the positive tenth root of 2, which Chapter 2 writes as a power:
$$ 1 + r = 2^{1/10} \approx 1.0718, \qquad r \approx 0.0718. $$
A rate of about 7.18 % doubles the money in 10 years. In the same way, if $P$ grows to $A$ in $t$ years, then $1 + r = \left(\frac{A}{P}\right)^{1/t}$.

::: example ex:cmpd-house (The growth of a price)
A flat cost 80 000 in 2010 and 125 000 in 2022. Suppose that the price grew by the same percent each year. Find this percent.

There are 12 years, so $(1 + r)^{12} = \frac{125\,000}{80\,000} = 1.5625$. Then $1 + r = 1.5625^{1/12} \approx 1.0379$. The price grew by about 3.8 % a year.
:::

::: pitfall pit:cmpd-divide-growth (Do not divide the growth by the years)
"The price grew by 56.25 % in 12 years, so it grew by $\frac{56.25}{12} \approx 4.69$ % each year." This is the rule of simple interest. Check it: $1.0469^{12} \approx 1.73$, not $1.5625$. The yearly factors multiply, so we take a root, not a quotient.
:::

The question "after how many years does the money double?" is harder. We need $t$ in $1.05^t = 2$, and the unknown is in the exponent. For now we can only try values: $1.05^{14} \approx 1.98$ and $1.05^{15} \approx 2.08$, so the money doubles in the fifteenth year. Chapter 9 solves such equations with logarithms.

::: check chk:cmpd-yearly
1. Find the amount after 8 years on 2500 at 3 % a year.
2. Find the present value of 20 000 in 6 years at 5 % a year.
3. A sum grows from 4000 to 5000 in 5 years. Find the yearly rate to two decimal places of a percent.
4. Use @prop:cmpd-beats-simple to explain why the gap in @fig:cmpd-race grows each year.
:::
