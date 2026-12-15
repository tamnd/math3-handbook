---
title: The interest formula
---

Mai leaves her 2000 in the bank for 4 years at 5 % a year. The bank pays her 100 each year. In 4 years it pays her $4 \times 100 = 400$. This kind of interest has a name.

::: definition def:sint-simple (Simple interest) {lean="none: the name of a kind of interest; the proposition of this section states the formula"}
**Simple interest** is interest that is paid only on the principal. Each year the interest is the same: the rate of the principal.
:::

## Two steps

@fig:sint-chain shows the two steps. First find the interest for one year. Then multiply it by the number of years.

::: figure fig:sint-chain {fig=s9-sint-chain width=1}
Simple interest in two steps. The principal 2000 times $\tfrac{5}{100}$ is 100, the interest for 1 year. That times 4 is 400, the interest for 4 years.
:::

When you write the two steps with letters, you get a formula. Let $P$ be the principal, $r$ % the rate for each year, and $t$ the time in years.

::: proposition prop:sint-formula (Simple interest)
A principal $P$ is lent at a simple interest rate of $r$ % a year for $t$ years. Then the interest is
$$I = P \times \frac{r}{100} \times t.$$
The amount at the end, the principal and the interest together, is $A = P + I$.
:::

::: proof
The interest for one year is $r$ % of $P$, which is $P \times \tfrac{r}{100}$ by @prop:pct-of. Simple interest is the same each year, so the interest for $t$ years is $t$ times that: $P \times \tfrac{r}{100} \times t$. At the end, the borrower pays back the principal and the interest, so the amount is $P + I$.
:::

For Mai: $I = 2000 \times \tfrac{5}{100} \times 4 = 400$, and $A = 2000 + 400 = 2400$, the last column of @fig:sint-opening.

::: example ex:sint-leo (Leo pays back his loan)
Leo borrows 500 at 8 % a year for 3 years, with simple interest. What does he pay back in all?

The interest is $I = 500 \times \tfrac{8}{100} \times 3 = 40 \times 3 = 120$. He pays back $A = 500 + 120 = 620$.
:::

::: example ex:sint-half-rate (A rate with a half)
A club saves 4000 at 2.5 % a year for 6 years. What is the simple interest?

The interest for one year is $4000 \times \tfrac{2.5}{100} = 100$. For 6 years it is $6 \times 100 = 600$.
:::

## Proportional to the time and to the principal

The formula is a product. So if the time doubles and the rest stays the same, the interest doubles. If the principal is 3 times as large, the interest is 3 times as large.

::: proposition prop:sint-proportional (Interest is proportional to time)
At a fixed principal and a fixed rate, the simple interest for $t$ years is $k \times t$, where $k = P \times \tfrac{r}{100}$ is the interest for one year. So the interest for any two times is in the same [[ratio]] as the times.
:::

::: proof
By @prop:sint-formula, $I = \left(P \times \tfrac{r}{100}\right) \times t = k \times t$. For two times $t_1$ and $t_2$ the interests are $k \times t_1$ and $k \times t_2$. Their ratio $k \times t_1 : k \times t_2$ is the ratio $t_1 : t_2$, because a ratio does not change when you divide both terms by $k$.
:::

The same proof works for the principal, with $\tfrac{r}{100} \times t$ in place of $k$, and for the rate. So a ratio table or a [[double-number-line]] can find simple interest, as in Chapters 2 and 5.

::: example ex:sint-table (Interest from a known case)
A sum of money earns 150 of simple interest in 2 years. How much does it earn in 5 years at the same rate?

In 1 year it earns $150 \div 2 = 75$. In 5 years it earns $5 \times 75 = 375$.
:::

::: pitfall pit:sint-amount-or-interest (Interest or amount?)
A problem may ask for the interest or for the amount. Leo finds the interest on 500 at 8 % for 3 years, 120. The question asks what he pays back in all, and he answers 120. But he pays back the principal too: $500 + 120 = 620$. Read the question again before you give the answer.
:::

::: check chk:sint-formula
1. Find the simple interest on 1500 at 4 % a year for 5 years, and the amount at the end.
2. A loan of 2400 at 6 % a year runs for 2 years. What is paid back in all?
3. 800 earns 96 of simple interest in 3 years. What does it earn in 7 years at the same rate?
:::
