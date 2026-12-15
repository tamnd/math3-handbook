---
title: The same ratio every time
---

Mai makes lemonade. For each 2 lemons she uses 5 cups of water. For a party she makes more: 4 lemons with 10 cups, 6 lemons with 15 cups, 10 lemons with 25 cups. The lemonade tastes the same each time, because each mix has the ratio $2 : 5$. Two quantities that keep one ratio like this have a name.

## Proportional quantities

::: definition def:prp-proportional (Proportional relationship) {lean="none: school name for y = k x; the proposition of section 2 states the content"}
Two quantities $x$ and $y$ are in a **proportional relationship** when all the pairs of values that belong together are equivalent ratios $y : x$. We also say that $y$ is proportional to $x$, or that $x$ and $y$ are proportional.
:::

A ratio table is the place to test this. Put the values of $x$ in one row and the values of $y$ in the other row. The quantities are proportional when every column is in the same ratio. With @prop:eqr-values, you can test this with one division in each column: the value $y \div x$ must be the same in every column. @fig:prp-table tests the apples of the opening.

::: figure fig:prp-table {fig=s9-prp-table width=1}
A ratio table for the price of apples. Under each column is the value of the ratio, price divided by mass. It is 4 in every column, so the price is proportional to the mass.
:::

::: example ex:prp-lemonade (Is the lemonade proportional?)
Mai's table has the pairs (lemons, cups of water) $(2, 5)$, $(4, 10)$, $(6, 15)$ and $(10, 25)$. Is the water proportional to the lemons?

The values $y \div x$ are $5 \div 2 = 2.5$, $10 \div 4 = 2.5$, $15 \div 6 = 2.5$ and $25 \div 10 = 2.5$. They are all equal, so yes. There are 2.5 cups of water for each lemon.
:::

## A non-example

Leo is 5 years old, and his brother Ben is 8. When Leo is 10, Ben is 13. When Leo is 20, Ben is 23. Both ages grow. Are they proportional? @fig:prp-not-table makes the test.

::: figure fig:prp-not-table {fig=s9-prp-not-table width=1}
The ages of Leo and Ben. The values of Ben's age divided by Leo's age are 1.6, 1.3 and 1.15. They are not equal, so the ages are not proportional. What stays the same is the difference: Ben is always 3 years older.
:::

The values are not equal, so the ages are not proportional. Both ages grow, but not in one ratio. When Leo's age doubles from 5 to 10, Ben's age does not double: it goes from 8 to 13. So "both grow" is not enough for a proportional relationship.

## Multiply one, multiply the other

::: proposition prop:prp-times (Multiply both by the same number)
Let $y$ be proportional to $x$, with values that are not 0. If a value of $x$ is multiplied by a number $n$ larger than 0, then the value of $y$ that belongs to it is multiplied by $n$ too. In particular, if $x$ doubles, $y$ doubles.
:::

::: proof
Let $(x_1, y_1)$ be a pair, and let $(n \times x_1, y_2)$ be the pair whose first value is $n \times x_1$. By @prop:eqr-same-mix, the ratio $y_1 : x_1$ is equivalent to $n \times y_1 : n \times x_1$. The relationship is proportional, so $y_2 : n \times x_1$ is equivalent to $y_1 : x_1$ too. Two equivalent ratios with the same second term $n \times x_1$ have the same first term, because their values $\tfrac{y_2}{n \times x_1}$ and $\tfrac{n \times y_1}{n \times x_1}$ are equal (@prop:eqr-values). So $y_2 = n \times y_1$.
:::

This gives a quick test. If you double one quantity and the other does not double, the two are not proportional. Leo's age doubles from 5 to 10, but Ben's age goes from 8 to 13, not to 16.

::: pitfall pit:prp-both-grow (Both grow does not mean proportional)
A taxi asks 5 to start, and 2 for each kilometre. Leo says: "The longer the ride, the more I pay, so the price is proportional to the distance." But 1 km costs 7 and 2 km cost 9. The distance doubles and the price does not double. The price is not proportional to the distance.
:::

::: check chk:prp-same-ratio
1. Is $y$ proportional to $x$? Pairs $(x, y)$: $(3, 12)$, $(5, 20)$, $(8, 32)$.
2. Is $y$ proportional to $x$? Pairs $(x, y)$: $(2, 7)$, $(4, 14)$, $(6, 20)$.
3. A car uses 6 L of fuel for each 100 km, at a steady [[rate]]. Make a ratio table for 100, 200 and 300 km, and test it. Find the fuel for 250 km.
:::
