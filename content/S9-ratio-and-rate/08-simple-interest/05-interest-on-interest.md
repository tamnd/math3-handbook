---
title: Interest on interest
---

Many banks pay interest in another way. At the end of each year, they add the interest to the principal. The next year, the rate is paid on the new, larger sum. So the interest of the first year also earns interest.

::: definition def:sint-compound (Compound interest) {lean="none: the name of a kind of interest; the proposition of this section states the formula"}
**Compound interest** is interest that is added to the principal at the end of each year, so that the next year's interest is paid on the principal and on the interest so far.
:::

## Year by year

Mai saves $10{,}000$ at 10 % a year, with compound interest. In the first year the interest is 10 % of $10{,}000$, which is 1000, and she has $11{,}000$. In the second year the interest is 10 % of $11{,}000$, which is 1100, and she has $12{,}100$. In the third year the interest is 10 % of $12{,}100$, which is 1210, and she has $13{,}310$. @fig:sint-compound compares this with simple interest.

::: figure fig:sint-compound {fig=s9-sint-compound width=1}
$10{,}000$ at 10 % a year for 3 years. Simple interest (S) adds 1000 each year. Compound interest (C) adds the same 1000 on the principal and also 10 % of the interest so far: 100 in year 2 and 210 in year 3. The dark block is the interest on interest.
:::

Each year, the sum goes up by 10 %. So each year is a [[percent-increase]] with the multiplier 1.1 (@prop:pch-increase), and the years are changes in a row (@prop:pch-row).

::: proposition prop:sint-compound (Compound interest)
A principal $P$ earns compound interest at $r$ % a year. Let $m = 1 + \tfrac{r}{100}$. Then the amount after $t$ whole years is
$$A = P \times \underbrace{m \times m \times \cdots \times m}_{t \text{ factors}},$$
which is written $P \times m^t$ for short.
:::

::: proof
In each year the sum goes up by $r$ % of itself. By @prop:pch-increase, the sum at the end of the year is $m$ times the sum at the start. So after 1 year the amount is $P \times m$, after 2 years it is $P \times m \times m$, and each further year adds one more factor $m$. After $t$ years there are $t$ factors.
:::

For Mai: $10{,}000 \times 1.1 \times 1.1 \times 1.1 = 10{,}000 \times 1.331 = 13{,}310$. The compound interest is $13{,}310 - 10{,}000 = 3310$. With simple interest it would be $3 \times 1000 = 3000$.

::: example ex:sint-compound-small (Three years at 5 %)
Leo saves 8000 at 5 % a year for 3 years. Compare compound interest with simple interest.

The multiplier is 1.05. Compound: $8000 \times 1.05 = 8400$, then $8400 \times 1.05 = 8820$, then $8820 \times 1.05 = 9261$. Simple: the interest is 400 each year, so $8000 + 3 \times 400 = 9200$. Compound interest pays $9261 - 9200 = 61$ more.
:::

## Why compound interest earns more

In the first year, the two kinds of interest are the same. From the second year on, compound interest also pays on the interest so far. @fig:sint-square shows two years as an area.

::: figure fig:sint-square {fig=s9-sint-square width=1}
Two years of compound interest as an area, with $r$ for $\tfrac{r}{100}$ of the principal. The square of side $1 + r$ is made of the principal 1, two strips $r$ (the interest on the principal in each year) and a small square $r \times r$ (the interest on the interest of year 1).
:::

::: proposition prop:sint-two-years (Two years of compound interest)
A principal $P$ earns $r$ % a year for 2 years. Then the compound interest is more than the simple interest by $P \times \left(\tfrac{r}{100}\right)^2$.
:::

::: proof
Let $s = \tfrac{r}{100}$. By @prop:sint-compound, the compound amount is $P \times (1 + s) \times (1 + s)$. By the distributive law, $(1 + s) \times (1 + s) = 1 + s + s + s \times s = 1 + 2 \times s + s^2$. By @prop:sint-formula, the simple amount is $P \times (1 + 2 \times s)$. The difference is $P \times s^2$.
:::

For Mai, $P \times s^2 = 10{,}000 \times 0.1 \times 0.1 = 100$: the dark block of year 2 in @fig:sint-compound. Over more years the gap grows faster. @fig:sint-compare shows 1000 at 10 % for 10 years.

::: figure fig:sint-compare {fig=s9-sint-compare width=1}
1000 at 10 % a year for 10 years. With simple interest the points lie on a line, from 1000 to 2000. With compound interest each point is 1.1 times the one before, so the points bend up. After 10 years the amount is about 2594.
:::

With simple interest, 1000 grows by the same 100 each year. With compound interest, it grows by the same percent each year, so it grows by more each year. Simple interest doubles 1000 in 10 years at 10 %. With compound interest, the amount is about 1949 after 7 years and about 2144 after 8 years, so it doubles in the eighth year.

::: pitfall pit:sint-compound-add (Do not add the rates)
Leo says that 3 years at 10 % compound interest give 30 %. That is the simple interest. The multipliers multiply: $1.1 \times 1.1 \times 1.1 = 1.331$, so the compound interest is 33.1 % of the principal.
:::

::: check chk:sint-compound
1. Find the amount after 2 years on 5000 at 4 % a year, with compound interest and with simple interest.
2. Use @prop:sint-two-years to find the difference in question 1 without the amounts.
3. Is compound interest ever less than simple interest, at the same principal, rate and time? Give a reason.
:::
