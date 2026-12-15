---
title: A percent of a quantity
---

A bag holds 240 g of rice, and Mai cooks 30 % of it. How many grams does she cook? The answer is a part of a whole that you know. The percent bar shows the part, the whole and the percents in one picture.

## The percent bar

::: definition def:pct-percent-bar (Percent bar) {lean="none: the name of a picture; the propositions of this chapter state the facts about the numbers"}
A **percent bar** is a bar for a whole, with a double number line along it. The percents from 0 % to 100 % are over the bar, and the amounts from 0 to the whole are under the bar. The part is shaded from 0 to its percent.
:::

A percent bar is a double number line, so the rules of @sec:two-scales hold. 0 % is over 0, 100 % is over the whole, and equal steps of percent are over equal steps of amount. @fig:pct-bar shows the bag of rice.

::: figure fig:pct-bar {fig=s9-pct-bar width=1}
The percent bar for a bag of 240 g of rice. 100 % is over 240 g. 10 % is a tenth of the bar, over 24 g. The shaded part is 30 %, three steps of 10 %, over 72 g.
:::

10 % is a tenth of the whole, so 10 % of 240 g is $240 \div 10 = 24$ g. 30 % is 3 steps of 10 %, so it is $3 \times 24 = 72$ g. Mai cooks 72 g of rice.

## In steps

Steps of 10 %, 5 % and 1 % reach any whole percent. 10 % is the whole divided by 10, 5 % is half of 10 %, and 1 % is the whole divided by 100. @fig:pct-steps finds 35 % of 60 in this way.

::: figure fig:pct-steps {fig=s9-pct-steps width=1}
35 % of 60 in steps. 10 % of 60 is 6, so 30 % is 18. 5 % is half of 10 %, which is 3. So 35 % is $18 + 3 = 21$.
:::

The steps use @prop:dnl-add: a step of 30 % and a step of 5 % end to end are over 18 and 3, so 35 % is over $18 + 3 = 21$. The steps also give a check of size: 35 % is a little more than a third, and 21 is a little more than a third of 60.

::: example ex:pct-steps-tip (A part of a price)
A coat costs 80. A shop gives back 15 % of the price as a gift card. What is the gift card worth?

10 % of 80 is 8. 5 % is half of that, 4. So 15 % is $8 + 4 = 12$. The gift card is worth 12.
:::

::: example ex:pct-steps-one (Steps of 1 %)
Find 23 % of 300 kg.

1 % of 300 kg is $300 \div 100 = 3$ kg. 10 % is 30 kg, so 20 % is 60 kg. 3 % is $3 \times 3 = 9$ kg. So 23 % is $60 + 9 = 69$ kg.
:::

## With one multiplication

The steps work, but a rule is faster when the numbers are awkward.

::: proposition prop:pct-of (A percent of a quantity)
$p\,\%$ of a quantity $x$ is $\tfrac{p}{100} \times x$.
:::

::: proof
Draw the percent bar of $x$. It is a double number line with the known pair 100 over $x$. By @prop:dnl-same-ratio, the amount under the percent $p$ is $\tfrac{x}{100} \times p$. This is the same number as $\tfrac{p}{100} \times x$, because both are $p \times x \div 100$.
:::

So 30 % of 240 g is $\tfrac{30}{100} \times 240 = 0.3 \times 240 = 72$ g, the same as the steps gave. With a decimal: 17 % of 450 g is $0.17 \times 450 = 76.5$ g.

::: example ex:pct-over-100 (More than the whole)
A plant was 40 cm tall. Now it is 125 % of that height. How tall is it now?

125 % of 40 cm is $1.25 \times 40 = 50$ cm. The percent is more than 100, so the answer is more than 40 cm, as it should be.
:::

## A percent swap

Here is a fact that makes some problems easy. What is 8 % of 50? Look at it the other way: what is 50 % of 8? Half of 8 is 4. @fig:pct-swap shows that the two answers are the same.

::: figure fig:pct-swap {fig=s9-pct-swap width=1}
Two percent bars with the same part. Top: the whole is 50, and 8 % of it is 4. Bottom: the whole is 8, and 50 % of it is 4.
:::

::: proposition prop:pct-swap (Swapping the percent and the quantity)
For all numbers $p$ and $x$, $p\,\%$ of $x$ is equal to $x\,\%$ of $p$.
:::

::: proof
By @prop:pct-of, $p\,\%$ of $x$ is $\tfrac{p}{100} \times x = \tfrac{p \times x}{100}$, and $x\,\%$ of $p$ is $\tfrac{x}{100} \times p = \tfrac{x \times p}{100}$. The products $p \times x$ and $x \times p$ are equal, so the two numbers are equal.
:::

So 4 % of 75 is 75 % of 4, which is 3. And 12 % of 25 is 25 % of 12, a quarter of 12, which is 3.

::: pitfall pit:pct-not-subtract (A percent is not a number to subtract)
Leo wants 20 % of 60 and writes $60 - 20 = 40$. This is wrong. A percent is a ratio to 100, not an amount of the quantity. 20 % of 60 is $\tfrac{20}{100} \times 60 = 12$. If he wants the part that is left after 20 % is taken away, it is $60 - 12 = 48$, which is 80 % of 60.
:::

::: check chk:pct-of
1. Find 10 %, 5 % and 15 % of 140.
2. Find 36 % of 250 m.
3. Use the swap to find 16 % of 50.
4. A box of tiles has a mass of 12 kg. What is 150 % of that mass?
:::
