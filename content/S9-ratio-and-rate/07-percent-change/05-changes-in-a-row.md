---
title: Changes in a row
---

A jacket costs 200. The shop puts the price up by 10 %. A month later it takes 10 % off the new price. Is the jacket back at 200? Many people think so. @fig:pch-row shows the two changes.

::: figure fig:pch-row {fig=s9-pch-row width=1}
Up by 10 % and then down by 10 %. The first change is 10 % of 200, which is 20, so the price goes to 220. The second change is 10 % of 220, which is 22, so the price goes to 198. The second whole is larger, so the second change is larger.
:::

The price goes up to $1.1 \times 200 = 220$. Then it goes down by 10 % of 220, which is 22, to $220 - 22 = 198$. The two changes have the same percent, but they do not have the same whole. So they do not cancel.

## Multipliers multiply

::: proposition prop:pch-row (Two changes in a row)
A quantity changes with the multiplier $m$, and then the new value changes with the multiplier $n$. Then the two changes together have the multiplier $m \times n$.
:::

::: proof
Let $x$ be the first value. After the first change, the value is $m \times x$. After the second change, it is $n \times (m \times x)$. By the laws of multiplication, $n \times (m \times x) = (m \times n) \times x$.
:::

For the jacket, the multiplier of the two changes is $1.1 \times 0.9 = 0.99$. So the last price is 99 % of the first price, $0.99 \times 200 = 198$. The two changes together are a decrease of 1 %.

::: example ex:pch-two-rises (Two rises)
The rent of a flat was 800. It went up by 5 % one year and by 10 % the next year. What is the rent now, and what is the percent change over the two years?

The multiplier is $1.05 \times 1.1 = 1.155$. The rent is now $1.155 \times 800 = 924$. The percent change is $1.155 - 1 = 0.155$, so 15.5 %. That is more than $5 + 10 = 15$ %, because the second rise is 10 % of a larger rent.
:::

So you cannot add the percents of changes in a row. Each change has its own whole, the value right before it. The product of the multipliers uses the right whole for each change.

## Up and down by the same percent

::: proposition prop:pch-up-down (Up and then down by the same percent)
A quantity goes up by $p$ % and then down by $p$ %, with $p$ at most 100. Then the two changes together are a decrease of $\tfrac{p^2}{100}$ %. The same is true when the decrease comes first.
:::

::: proof
Let $r = \tfrac{p}{100}$. The multipliers are $1 + r$ and $1 - r$. By @prop:pch-row, the two changes have the multiplier $(1 + r) \times (1 - r) = 1 - r + r - r^2 = 1 - r^2$. So the value goes down by the part $r^2 = \tfrac{p^2}{100^2}$ of itself, which is $\tfrac{p^2}{100}$ %. The product $(1 - r) \times (1 + r)$ is the same number, so the order does not matter.
:::

For $p = 10$, the loss is $\tfrac{100}{100} = 1$ %, as with the jacket. For $p = 50$, the loss is $\tfrac{2500}{100} = 25$ %: a price of 100 goes up to 150 and then down to 75. @fig:pch-square shows the product $(1 + r) \times (1 - r)$ as an area.

::: figure fig:pch-square {fig=s9-pch-square width=1}
The area picture of $(1 + r) \times (1 - r)$. A unit square loses a strip of width $r$ and gains a strip of width $r$ on the other side. The new strip is shorter, $1 - r$ and not 1, so the rectangle misses the corner square $r \times r = r^2$.
:::

## The order does not matter

The product $m \times n$ is equal to $n \times m$. So two changes in a row give the same result in either order. @fig:pch-order shows a price of 100 that goes up by 20 % and down by 50 %, in both orders.

::: figure fig:pch-order {fig=s9-pch-order width=1}
Two changes in two orders. Top: up 20 % to 120, then down 50 % to 60. Bottom: down 50 % to 50, then up 20 % to 60. Both end at 60, because $1.2 \times 0.5 = 0.5 \times 1.2 = 0.6$.
:::

::: example ex:pch-sale-tax (A discount and a tax)
A shop takes 20 % off a price of 150, and then adds a tax of 10 %. A customer asks for the tax first and the discount after. Does she pay less?

No. The multiplier is $0.8 \times 1.1 = 0.88$ in one order and $1.1 \times 0.8 = 0.88$ in the other. She pays $0.88 \times 150 = 132$ either way.
:::

::: pitfall pit:pch-add-percents (Do not add the percents of a row of changes)
A price goes down by 30 % and then by another 20 %. Leo says that it went down by 50 % in all. But the multiplier is $0.7 \times 0.8 = 0.56$, so the price went down by 44 %. The second discount is 20 % of a smaller price.
:::

::: check chk:pch-row
1. A price of 500 goes up by 20 % and then down by 20 %. Find the last price and the percent change in all.
2. Find one multiplier for a rise of 10 % and then another rise of 10 %. What is the percent change in all?
3. A shop takes 10 % off and then 10 % off again. Is that the same as 20 % off? Give a reason.
:::
