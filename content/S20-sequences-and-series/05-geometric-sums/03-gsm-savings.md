---
title: "Saving with equal payments"
---

Sara's plan of the opening question pays in the same amount at the end of each month. In S18 you found the value of such a plan with one payment a year (@prop:cmpd-savings). Here we give the plans a name, let the period be any length, and let the payments start at once or grow.

## Annuities

::: definition def:gsm-annuity (Annuity)
An **annuity** is a sequence of equal payments, made at equal steps of time. The time from one payment to the next is the period, and the interest is added once in each period, at the rate $i$ for one period. Unless we say otherwise, each payment is made at the end of its period.
:::

A plan that saves 100 each month is an annuity, and so are the payments of a loan, of a rent and of a pension. The period can be a month, a quarter, a year or any other time. The rate $i$ must be the rate for one period: 0.4 % a month for Sara.

::: theorem thm:gsm-annuity (The value of an annuity)
An annuity has $n$ payments $P$, at the rate $i > 0$ for one period. Right after the last payment, the payments and their interest add up to
$$ A = P \cdot \frac{(1 + i)^n - 1}{i}. $$
:::

::: proof
The proof of @prop:cmpd-savings works for any period. The payment $k$ earns interest for $n - k$ periods, so it grows to $P(1 + i)^{n-k}$. These values form a geometric series with $n$ terms, the first term $P$ and the ratio $1 + i$. By @thm:gsm-sum the sum is $P \cdot \frac{(1 + i)^n - 1}{(1 + i) - 1}$, and $(1 + i) - 1 = i$.
:::

For Sara, $P = 100$, $i = 0.004$ and $n = 120$. So the plan holds
$$ A = 100 \cdot \frac{1.004^{120} - 1}{0.004} \approx 100 \cdot 153.632 = 15\,363.20. $$
She paid in 12 000, so 3363.20 is interest. The fraction $\frac{(1 + i)^n - 1}{i}$ is the value of an annuity of 1. Banks once printed it in tables; today a calculator gives it.

::: example ex:gsm-goal (Saving for a goal)
Minh wants 8000 in 3 years for a car. His bank pays 0.3 % a month. How much must he save at the end of each month?

He makes $n = 36$ payments at $i = 0.003$. By @thm:gsm-annuity, $P \cdot \frac{1.003^{36} - 1}{0.003} = 8000$. The fraction is about 37.9559, so $P \approx \frac{8000}{37.9559} \approx 210.77$. In all he pays in $36 \cdot 210.77 = 7587.72$, and the interest gives the rest.
:::

Some plans take each payment at the start of its period. Then each payment grows for one period more, so the value at the end of the last period is $(1 + i)$ times the value of @thm:gsm-annuity. You met this result as @exr:cmpd-start-of-year in S18. If Sara pays at the start of each month, she has $1.004 \cdot 15\,363.20 \approx 15\,424.65$ at the end of month 120.

## Payments that grow

Many people raise their savings when their pay goes up. Then the payments are no longer equal, but they still form a geometric sequence.

::: theorem thm:gsm-growing (Payments that grow by a fixed rate)
At the end of each period, for $n$ periods, a payment is made. The first payment is $D$, and each payment is $1 + g$ times the payment before it. The rate is $i > 0$ for one period, and $g \ne i$. Right after the last payment the plan holds
$$ A = D \cdot \frac{(1 + i)^n - (1 + g)^n}{i - g}. $$
:::

::: proof
Payment $k$ is $D(1 + g)^{k-1}$, and it grows for $n - k$ periods to $D(1 + g)^{k-1}(1 + i)^{n-k}$. Take $D(1 + i)^{n-1}$ out of each term, and put $q = \frac{1 + g}{1 + i}$. Then
$$ A = D(1 + i)^{n-1}\left(1 + q + q^2 + \dots + q^{n-1}\right). $$
Since $g \ne i$, $q \ne 1$, and @thm:gsm-sum gives $A = D(1 + i)^{n-1} \cdot \frac{q^n - 1}{q - 1}$. Now $(1 + i)^{n-1}\left(q^n - 1\right) = \frac{(1 + g)^n - (1 + i)^n}{1 + i}$ and $q - 1 = \frac{g - i}{1 + i}$. Divide, and the factors $1 + i$ cancel.
:::

::: example ex:gsm-growing (A plan that grows by 3 % a year)
Lan saves 1200 at the end of the first year, and each year she saves 3 % more than the year before. Her account pays 5 % a year. After 20 years she has
$$ 1200 \cdot \frac{1.05^{20} - 1.03^{20}}{0.05 - 0.03} \approx 50\,831.19. $$
She paid in $1200 \cdot \frac{1.03^{20} - 1}{0.03} \approx 32\,244.45$, by @thm:gsm-sum. With 1200 each year and no raise she would have only 39 679.14.
:::

## Start early

Time does more work than the payments. Ana saves 2000 at the end of each year from age 25 to age 34, then she stops and leaves the money in the account. Tom starts at age 35 and saves 2000 at the end of each year up to age 64. Both earn 6 % a year. Who has more at 65?

Ana makes 10 payments, and by @thm:gsm-annuity they are worth $2000 \cdot \frac{1.06^{10} - 1}{0.06} \approx 26\,361.59$ at 35. This sum then grows for 30 more years, to $26\,361.59 \cdot 1.06^{30} \approx 151\,407.56$. Tom makes 30 payments, worth $2000 \cdot \frac{1.06^{30} - 1}{0.06} \approx 158\,116.37$ at 65. Ana paid in 20 000 and Tom paid in 60 000, but they end with almost the same amount, as @fig:gsm-early shows.

::: figure fig:gsm-early {fig=s20-gsm-early width=0.9}
The accounts of Ana and Tom from age 25 to 65, one dot for each year, at 6 % a year. Ana pays in 2000 a year for 10 years and then stops. Tom pays in 2000 a year for 30 years. At 65 Ana has 151 407.56 and Tom has 158 116.37.
:::

::: check chk:gsm-savings
1. Find the value of an annuity of 250 a quarter for 5 years, at 1 % a quarter, right after the last payment.
2. How much must you save at the end of each year for 10 years, at 4 % a year, to have 30 000?
3. In @thm:gsm-growing, why must we have $g \ne i$? Find the value of the plan when $g = i$.
:::
