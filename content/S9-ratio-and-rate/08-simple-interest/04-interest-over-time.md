---
title: Interest over time
---

Not every loan runs for a whole number of years. A shop may lend for 6 months, and a bank may pay interest for 3 months. The rate is still a rate for one year. So you write the time as a part of a year.

## Months

A year has 12 months. So 6 months is $\tfrac{6}{12} = \tfrac{1}{2}$ of a year, and 3 months is $\tfrac{3}{12} = \tfrac{1}{4}$ of a year. @fig:sint-months shows the interest on 1200 at 10 % a year, month by month.

::: figure fig:sint-months {fig=s9-sint-months width=1}
The interest on 1200 at 10 % a year. 12 months earn 120, so 1 month earns 10 and 6 months earn 60.
:::

The interest for 12 months is 10 % of 1200, which is 120. The interest is proportional to the time (@prop:sint-proportional). So 1 month earns $120 \div 12 = 10$, and 6 months earn $6 \times 10 = 60$.

::: proposition prop:sint-months (Interest for months)
The simple interest on a principal $P$ at $r$ % a year for $m$ months is $P \times \tfrac{r}{100} \times \tfrac{m}{12}$.
:::

::: proof
$m$ months are $\tfrac{m}{12}$ of a year. Put $t = \tfrac{m}{12}$ in @prop:sint-formula.
:::

::: example ex:sint-three-months (A short loan)
A shop lends 3000 at 4 % a year for 3 months. What is the interest?

$I = 3000 \times \tfrac{4}{100} \times \tfrac{3}{12} = 120 \times \tfrac{1}{4} = 30$.
:::

::: pitfall pit:sint-months-as-years (Months are not years)
Leo finds the interest on 3000 at 4 % for 3 months as $3000 \times \tfrac{4}{100} \times 3 = 360$. He used 3 as the time, but the time is 3 months, not 3 years. The right interest is 30. A check of size helps: a loan for less than a year costs less than the interest for one year, which is 120.
:::

## The graph of simple interest

@fig:sint-graph shows Mai's 2000 at 5 % a year for 5 years, on two graphs. The first graph shows the interest. The second graph shows the amount in the bank.

::: figure fig:sint-graph {fig=s9-sint-graph width=1}
2000 at 5 % a year. (a) The interest against the time: the points lie on a line through 0, and each year adds 100. (b) The amount against the time: the points lie on a line that starts at 2000, not at 0.
:::

The interest is $100 \times t$, so it is proportional to the time. Its points lie on a line through 0. The amount is $2000 + 100 \times t$. Its points also lie on a straight line, because each year adds the same 100. But the line starts at 2000. The amount is not proportional to the time: in 2 years the amount is 2200, not twice the amount after 1 year.

::: example ex:sint-two-savers (Two savers on one graph)
Mai saves 2000 at 5 % a year. Leo saves 1500 at 10 % a year. After how many years do they have the same amount?

Mai's amount grows by 100 a year, and Leo's grows by 150 a year. Leo starts 500 behind and gains $150 - 100 = 50$ each year. So their amounts are equal after $500 \div 50 = 10$ years. Then each has $2000 + 10 \times 100 = 3000$.
:::

::: check chk:sint-time
1. Find the simple interest on 2400 at 5 % a year for 6 months.
2. Find the simple interest on 6000 at 3 % a year for 8 months.
3. A sum of 1000 at 6 % a year earns simple interest. Write the amount after 1, 2, 3 and 4 years. Is the amount proportional to the time?
:::
