---
title: Percent decrease
---

A coat costs 80. In a sale the shop takes 20 % off the price. What does the coat cost in the sale? Here the old price is again the whole, and a part of it is taken away. @fig:pch-decrease shows the change.

::: figure fig:pch-decrease {fig=s9-pch-decrease width=1}
80 goes down by 20 %. The dashed part is 20 % of 80, which is 16, and it is cut away. What is left is 80 % of the bar, which is $80 - 16 = 64$.
:::

## The multiplier of a decrease

::: definition def:pch-decrease (Percent decrease) {lean="none: the name of a change; the proposition of this section states the fact about the numbers"}
A quantity has a **percent decrease** of $p$ %, or goes down by $p$ %, when the amount that it loses is $p$ % of its old value. Here $p$ is at most 100.
:::

::: proposition prop:pch-decrease (The multiplier of a decrease)
A quantity $x$ goes down by $p$ %. Then its new value is $\left(1 - \tfrac{p}{100}\right) \times x$. So the multiplier of a decrease of $p$ % is $1 - \tfrac{p}{100}$.
:::

::: proof
The amount lost is $\tfrac{p}{100} \times x$ by @prop:pct-of. The new value is the old value without the amount lost: $x - \tfrac{p}{100} \times x = \left(1 - \tfrac{p}{100}\right) \times x$, by the distributive law.
:::

So the sale price of the coat is $0.8 \times 80 = 64$. The multiplier of a decrease is less than 1, and the multiplier of an increase is more than 1. @fig:pch-multipliers puts the two kinds of change on one line of percents.

::: figure fig:pch-multipliers {fig=s9-pch-multipliers width=1}
Changes on a line of percents of the old value. A decrease of 20 % goes back from 100 % to 80 %: the multiplier is 0.8. An increase of 35 % goes on from 100 % to 135 %: the multiplier is 1.35.
:::

A decrease of 100 % leaves nothing, because the multiplier is $1 - 1 = 0$. A decrease cannot be more than 100 %, because you cannot take away more than all of a quantity.

## Discounts

A discount is a decrease of a price. A shop that gives a discount of 30 % on a price of 50 takes away 30 % of 50. @fig:pch-discount shows what the customer pays and what she saves.

::: figure fig:pch-discount {fig=s9-pch-discount width=1}
A discount of 30 % on a price of 50. The customer pays 70 % of the price, which is 35. The part from 70 % to 100 % is what she saves, 15.
:::

With the multiplier: she pays $0.7 \times 50 = 35$. With two steps: 30 % of 50 is 15, and $50 - 15 = 35$. The multiplier gives the price to pay at once. The two steps also give the saving.

::: example ex:pch-sale (A sale in a shop)
A shop takes 15 % off every price. A pair of shoes costs 60 and a bag costs 40. What does Mai pay for both in the sale?

The multiplier is $1 - 0.15 = 0.85$. The shoes cost $0.85 \times 60 = 51$ and the bag costs $0.85 \times 40 = 34$. She pays $51 + 34 = 85$. A faster way is to take 15 % off the total: $0.85 \times 100 = 85$. This works because $0.85 \times 60 + 0.85 \times 40 = 0.85 \times (60 + 40)$.
:::

::: example ex:pch-water (A pond in summer)
A pond holds $12{,}000$ L of water. In a hot week it loses 8 % of its water. How much water is left?

The multiplier is $1 - 0.08 = 0.92$. The water left is $0.92 \times 12{,}000 = 11{,}040$ L.
:::

::: pitfall pit:pch-subtract-percent (Do not subtract the percent from the price)
A shirt costs 40, and the discount is 25 %. Leo writes $40 - 25 = 15$. This is wrong, because 25 % is not 25 of the price. It is a quarter of the price, which is 10. The sale price is $40 - 10 = 30$, or $0.75 \times 40 = 30$.
:::

::: check chk:pch-decrease
1. Decrease 360 by 25 %, in two steps and in one step.
2. Write the multiplier of a decrease of 5 %, of 40 % and of 62 %.
3. A bike costs 300, and the shop gives 12 % off. What is the sale price, and what is the saving?
:::
