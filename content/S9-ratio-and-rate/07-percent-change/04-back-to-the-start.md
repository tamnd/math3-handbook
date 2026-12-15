---
title: Back to the start
---

After a rise of 20 %, a ticket costs 90. What did it cost before the rise? Here you know the new value and the percent, and you look for the old value. The old value is the whole, and it is the unknown.

## Divide by the multiplier

@fig:pch-back puts the percents of the old price over the prices. 100 % is over the old price, which you do not know. 120 % is over 90.

::: figure fig:pch-back {fig=s9-pch-back width=1}
The step back from a new price. The new price, 90, is 120 % of the old price. So 20 % is over $90 \div 6 = 15$, and 100 % is over $5 \times 15 = 75$.
:::

120 % is 6 steps of 20 %. So one step of 20 % is over $90 \div 6 = 15$, and 100 % is 5 steps: $5 \times 15 = 75$. The old price was 75. Check: 20 % of 75 is 15, and $75 + 15 = 90$.

::: proposition prop:pch-back (The value before a change)
A quantity changes with the multiplier $m$, and $m$ is not 0. If its new value is $y$, then its old value is $y \div m$.
:::

::: proof
Let $x$ be the old value. Then $y = m \times x$. Divide both sides by $m$: $x = y \div m$.
:::

This is @prop:pct-whole again: the new value is $(100 \times m)$ % of the old value, and the old value is the whole. For the ticket, $m = 1.2$ and $90 \div 1.2 = 75$.

::: example ex:pch-back-sale (The price before a sale)
In a sale with 25 % off, a lamp costs 45. What was the price before the sale?

The multiplier is $1 - 0.25 = 0.75$. The old price is $45 \div 0.75 = 60$. Check: 25 % of 60 is 15, and $60 - 15 = 45$.
:::

::: example ex:pch-back-tax (A price with a tax)
A shop adds a tax of 10 % to each price. With the tax, a chair costs 132. What is the price without the tax?

The multiplier is 1.1. The price without the tax is $132 \div 1.1 = 120$. The tax is $132 - 120 = 12$, which is 10 % of 120.
:::

::: pitfall pit:pch-back-wrong (Do not take the percent of the new value)
The ticket costs 90 after a rise of 20 %. Leo takes 20 % off 90: $90 - 18 = 72$. But 72 is wrong. The rise was 20 % of the old price, not of 90. The step from 90 back to 72 uses 90 as the whole, so it is a decrease of 20 % of a larger whole. Check: 20 % of 72 is less than 15, so 72 up by 20 % is less than $72 + 15 = 87$, and not 90. To go back, divide by the multiplier.
:::

A step back undoes the change. The multiplier $m$ takes the old value to the new value, and the division by $m$ takes the new value back to the old value. So a step back from a change is not a change by the same percent in the other direction. To undo a rise of 20 %, you divide by 1.2. That is a multiplication by $\tfrac{1}{1.2} = \tfrac{5}{6}$, which is a decrease of $\tfrac{1}{6}$, about 16.7 %.

::: check chk:pch-back
1. After a rise of 25 %, a bag of flour has a mass of 1.5 kg. What was its mass before?
2. After a discount of 40 %, a jacket costs 72. What was the price before the discount?
3. A town grew by 8 % to 5400 people. How many people did it have before?
:::
