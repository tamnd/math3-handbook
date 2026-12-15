---
title: "Halving and decay"
---

Cut a square of paper in half, then cut one half in half again, and go on. The pieces have the areas $\frac12, \frac14, \frac18, \dots$ of the square. Each cut multiplies the area by $\frac12$. A factor between 0 and 1 makes a quantity shrink, and the rule of @sec:dbl-growth-factor still works.

## Decay factor

::: definition def:dbl-decay (Decay by a fixed factor)
A quantity with the values $Q_0, Q_1, Q_2, \dots$ decays by the fixed factor $b$, with $0 < b < 1$, when $Q_{n+1} = b \cdot Q_n$ for each $n$. The number $b$ is the **decay factor**. The values are $Q_n = a \cdot b^n$, where $a = Q_0$ is the initial value, and we say that the quantity shows **exponential decay**.
:::

The proof of the formula $Q_n = a \cdot b^n$ is the proof of @prop:dbl-formula, word for word: it does not use $b > 1$. In the same way, a decrease of $p$ % in each step gives the decay factor $1 - \frac{p}{100}$, the multiplier of a [[percent-decrease]].

@fig:dbl-halving shows the halving square. It also shows the doubling sum of @sec:dbl-chessboard in a new form: $\frac12 + \frac14 + \dots + \frac{1}{2^n} = 1 - \frac{1}{2^n}$. @exr:dbl-half-sum asks for a proof.

::: figure fig:dbl-halving {fig=s18-dbl-halving width=0.6}
A unit square cut in half again and again. The pieces have the areas $\frac12, \frac14, \frac18, \frac{1}{16}, \frac{1}{32}$ and $\frac{1}{64}$. The piece that is left after six cuts also has the area $\frac{1}{64}$, so the six pieces fill all of the square except $\frac{1}{64}$.
:::

::: example ex:dbl-medicine
A patient takes 200 mg of a medicine. Each hour the body removes 30 % of the medicine that is in it. How much is left after 1, 2 and 5 hours?

The decay factor is $b = 1 - 0.3 = 0.7$, so after $n$ hours $200 \cdot 0.7^n$ mg are left. After 1 hour this is 140 mg, after 2 hours 98 mg, and after 5 hours $200 \cdot 0.7^5 = 200 \cdot 0.16807 \approx 33.6$ mg. @fig:dbl-medicine shows the amounts.
:::

::: figure fig:dbl-medicine {fig=s18-dbl-medicine width=0.8}
The medicine of @ex:dbl-medicine: $200 \cdot 0.7^n$ mg after $n$ hours, for $n = 0, 1, \dots, 8$. The points come closer and closer to the time axis, but never reach it. The dashed line is the level of 20 mg, which the amount passes between 6 and 7 hours.
:::

## Never zero, but below any level

A quantity that decays by a fixed factor never reaches 0. If $a > 0$ and $b > 0$, then $a \cdot b^n$ is a product of positive numbers, so it is positive. Can it still stay above some level, say above 1 % of the start? For halving, the answer is no.

::: proposition prop:dbl-halving-small (Halving falls below any level)
For every whole number $n \ge 0$ we have $2^n \ge n + 1$, and so $\left(\frac12\right)^n \le \frac{1}{n + 1}$. Given any positive number $\varepsilon$, there is a step $n$ with $\left(\frac12\right)^n < \varepsilon$.
:::

::: proof
By @prop:dbl-sum, $2^n = 1 + \left(1 + 2 + \dots + 2^{n-1}\right)$ for $n \ge 1$. Each of the $n$ terms in the brackets is at least 1, so $2^n \ge 1 + n$. For $n = 0$ both sides are 1. Taking reciprocals of positive numbers turns the inequality around, so $\left(\frac12\right)^n = \frac{1}{2^n} \le \frac{1}{n + 1}$.

Now let $\varepsilon > 0$. Choose a whole number $n$ with $n + 1 > \frac{1}{\varepsilon}$. Then $\frac{1}{n + 1} < \varepsilon$, so $\left(\frac12\right)^n < \varepsilon$.
:::

The bound $\frac{1}{n + 1}$ is weak, but it is enough for the proof. The true values fall much faster: $\left(\frac12\right)^{10} = \frac{1}{1024}$, while the bound gives only $\frac{1}{11}$. @sec:dbl-linear proves the same fact for every decay factor between 0 and 1.

::: pitfall pit:dbl-down-up (Down 20 %, then up 20 %)
A price of 100 falls by 20 % and then rises by 20 %. Is it 100 again? No. The factors are $0.8$ and $1.2$, so the price is $100 \cdot 0.8 \cdot 1.2 = 96$. The rise of 20 % is a rise of 20 % of the lower price 80. To undo a decay factor $b$, multiply by $\frac{1}{b}$: here $\frac{1}{0.8} = 1.25$, a rise of 25 %.
:::

::: check chk:dbl-halving
1. A car loses 15 % of its value each year. Its value now is 12 000. Write its value after $n$ years.
2. Is the row 81, 54, 36, 24 a decay by a fixed factor? Give the rule.
3. After how many halvings is a quantity less than $\frac{1}{1000}$ of its start?
4. A price falls by 50 %. By what percent must it rise to return to its start?
:::
