---
title: Dividing by a decimal
---

Hops on a number line work well for easy numbers. But how do we find $4.2 \div 0.06$? In this section you learn to change a division by a decimal into a division by a whole number.

## Change the unit

Lan has a ribbon of 1.2 m. She cuts pieces of 0.3 m. How many pieces does she get? Look at @fig:ddiv-units. The scale over the ribbon is in metres. The scale under the ribbon is in centimetres.

::: figure fig:ddiv-units {fig=s6-ddiv-units width=1}
A ribbon of 1.2 m cut into pieces of 0.3 m. The scale over it is in metres, and the scale under it is in centimetres.
:::

In metres, the question is $1.2 \div 0.3$. In centimetres, the ribbon is 120 cm and each piece is 30 cm, so the question is $120 \div 30$. The ribbon and the pieces do not change, so both questions have the same answer: 4 pieces.

To change metres to centimetres, we multiply by 100. We multiplied both numbers by 100, and the answer did not change.

::: proposition prop:ddiv-scale-both (Multiply both numbers)
If we multiply both numbers of a division by the same number, which is not 0, the answer does not change. In symbols, for numbers $a$ and $b$ with $b$ not 0, and $k$ not 0:
$$(a \times k) \div (b \times k) = a \div b.$$
:::

::: proof (Why it works)
The division $a \div b$ asks how many $b$ fit in $a$. Measure both $a$ and $b$ with a new unit that is $k$ times smaller. Each length is now $k$ times as many units, as 1.2 m is 120 cm in @fig:ddiv-units. But the lengths themselves do not change, so the same number of pieces of length $b$ fit in $a$. You can also check with a multiplication. If $a \div b = q$, then $q \times b = a$. Multiply both sides by $k$: $q \times (b \times k) = a \times k$. So $(a \times k) \div (b \times k) = q$ too.
:::

## Make the divisor a whole number

Now we can divide by any decimal. Multiply both numbers by 10, 100 or 1000, so that the number that we divide by is a whole number. You learned in Chapter 2 that this moves each digit 1, 2 or 3 places to the left. Look at @fig:ddiv-scale-chain.

::: figure fig:ddiv-scale-chain {fig=s6-ddiv-scale-chain width=1}
The division $4.2 \div 0.06$ in two steps. Multiply both numbers by 10 to get $42 \div 0.6$. Multiply both by 10 again to get $420 \div 6 = 70$.
:::

So $4.2 \div 0.06 = 420 \div 6 = 70$. Check: $70 \times 0.06 = 4.2$.

To divide by a decimal, use these steps.

1. Count the decimal places of the number that you divide by. 0.06 has 2 places.
2. Multiply both numbers by 10 for each place: here by 100.
3. Divide by the whole number that you get.
4. Check with a multiplication.

::: example ex:ddiv-tenths-divisor (Divide by tenths)
Find $7.5 \div 1.5$. The divisor has 1 decimal place, so multiply both numbers by 10: $75 \div 15 = 5$. Check: $5 \times 1.5 = 7.5$.
:::

::: example ex:ddiv-long-scaled (A longer division)
Find $9.36 \div 0.4$. Multiply both numbers by 10: $93.6 \div 4$. Long division gives 23.4. Check: $23.4 \times 0.4 = 9.36$.
:::

::: example ex:ddiv-whole-by-decimal (A whole number divided by a decimal)
Find $3 \div 0.25$. Multiply both numbers by 100: $300 \div 25 = 12$. So 12 quarters of a litre fit in 3 L. This agrees with S5: there are 4 quarters in 1, so there are 12 quarters in 3.
:::

::: pitfall pit:ddiv-scale-one (Multiply both numbers)
Ben finds $4.2 \div 0.06$ like this: "0.06 times 100 is 6, and $4.2 \div 6 = 0.7$." He multiplied only one number. Then the question changes: he divided by 6, which is 100 times bigger than 0.06, so his answer is 100 times too small. Check: $0.7 \times 0.06 = 0.042$, not 4.2. Always multiply both numbers by the same number.
:::

::: check chk:ddiv-scale-both
1. Find $2.4 \div 0.6$ and $0.56 \div 0.08$.
2. Find $5 \div 0.02$. Say by what you multiply both numbers.
3. Find $13.5 \div 0.9$. Check with a multiplication.
:::
