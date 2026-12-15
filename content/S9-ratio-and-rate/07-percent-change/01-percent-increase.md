---
title: Percent increase
---

A town had 6000 people. Ten years later it has 15 % more people. How many people does it have now? The old number is the whole, 100 %. The increase is 15 % of it, and the new number is the old number and the increase together.

## Two steps

::: definition def:pch-increase (Percent increase) {lean="none: the name of a change; the proposition of this section states the fact about the numbers"}
A quantity has a **percent increase** of $p$ %, or goes up by $p$ %, when the amount that it grows is $p$ % of its old value. The old value is the whole of the change.
:::

So the two steps are: find $p$ % of the old value, and add it to the old value. For the town, 15 % of 6000 is $0.15 \times 6000 = 900$, and the town now has $6000 + 900 = 6900$ people.

@fig:pch-increase shows another increase, 60 up by 15 %, in two ways.

::: figure fig:pch-increase {fig=s9-pch-increase width=1}
60 goes up by 15 %. (a) Two steps: the increase is 15 % of 60, which is 9, and the new value is $60 + 9 = 69$. The bar grows from 100 % to 115 %. (b) One step: on a double number line, 100 % is over 60, so 115 % is over $1.15 \times 60 = 69$.
:::

## One step with a multiplier

Panel (b) of @fig:pch-increase shows that the new value is 115 % of the old value. So you can find it with one multiplication.

::: definition def:pch-multiplier (Multiplier) {lean="none: the name of a number in a computation; the proposition states the fact"}
The **multiplier** of a change is the number that you multiply the old value by to get the new value.
:::

::: proposition prop:pch-increase (The multiplier of an increase)
A quantity $x$ goes up by $p$ %. Then its new value is $\left(1 + \tfrac{p}{100}\right) \times x$. So the multiplier of an increase of $p$ % is $1 + \tfrac{p}{100}$.
:::

::: proof
The increase is $p$ % of $x$, which is $\tfrac{p}{100} \times x$ by @prop:pct-of. The new value is the old value and the increase together: $x + \tfrac{p}{100} \times x$. By the distributive law, $1 \times x + \tfrac{p}{100} \times x = \left(1 + \tfrac{p}{100}\right) \times x$.
:::

The multiplier of an increase of 15 % is $1 + 0.15 = 1.15$. The multiplier of an increase of 25 % is 1.25, and of 100 % is 2: a quantity that goes up by 100 % doubles. An increase can be more than 100 %. A plant that grows from 4 cm to 14 cm has gone up by 250 %, with the multiplier 3.5.

::: example ex:pch-salary (A wage that goes up)
Mai earns 1500 in a month. Her wage goes up by 4 %. What is her new wage?

The multiplier is $1 + 0.04 = 1.04$. Her new wage is $1.04 \times 1500 = 1560$. Check with two steps: 4 % of 1500 is 60, and $1500 + 60 = 1560$.
:::

::: example ex:pch-train (A longer train)
A train has 8 coaches of 25 m each. The company makes the train 50 % longer. How long is the new train?

The old train is $8 \times 25 = 200$ m long. The multiplier is 1.5, so the new train is $1.5 \times 200 = 300$ m long. That is 4 more coaches of 25 m.
:::

::: pitfall pit:pch-multiplier-p (The multiplier is not $\tfrac{p}{100}$)
Leo wants to increase 60 by 15 %, and he works out $0.15 \times 60 = 9$. He stops there and says that the new value is 9. But 9 is the increase, not the new value. The multiplier $0.15$ gives the part that is added. The multiplier $1.15$ gives the whole new value. A check of size helps: after an increase, the new value must be larger than the old one.
:::

::: check chk:pch-increase
1. Increase 250 by 12 %, in two steps and in one step.
2. Write the multiplier of an increase of 8 %, of 40 % and of 150 %.
3. A school had 640 learners, and the number went up by 5 %. How many learners does it have now?
:::
