---
title: Rules for adding
---

Counters and number lines work well for small numbers. But what is $-348 + 275$, or $-46.8 + (-19.5)$? Nobody wants to draw 348 counters. We need rules that work for any two numbers. The counters tell us what the rules must be.

## Two numbers with the same sign

When both numbers are positive, you add as before: $3 + 5 = 8$. When both numbers are negative, the moves both go left. @fig:iad-same-signs shows $3 + 5$ and $-3 + (-5)$ as two moves each from 0. In both, the size of the sum is $3 + 5 = 8$. Only the direction is different.

::: figure fig:iad-same-signs {fig=s10-iad-same-signs width=1}
Two numbers with the same sign. (a) From 0, the moves $+3$ and $+5$ end at $8$, so $3 + 5 = 8$. (b) From 0, the moves $-3$ and $-5$ end at $-8$, so $-3 + (-5) = -8$.
:::

::: proposition prop:iad-same-signs (Adding two numbers with the same sign)
To add two negative numbers, add their [[absolute-value-as-distance|absolute values]] and make the result negative. For example, $-3 + (-5) = -(3 + 5) = -8$.
:::

::: proof
Think of counters. The number $-3$ is 3 negative counters, and $-5$ is 5 negative counters. Together they are $3 + 5 = 8$ negative counters. There are no positive counters, so there are no [[zero-pair|zero pairs]] to take out. Eight negative counters are worth $-8$. The same reasoning works for any two negative numbers: the counters of the two groups all have the same kind, and their number is the sum of the two sizes.
:::

For fractions and decimals, counters are less handy, but the moves work in the same way. Two moves to the left, of sizes 1.5 and 2.25, take you $1.5 + 2.25 = 3.75$ units to the left. So $-1.5 + (-2.25) = -3.75$.

## Two numbers with different signs

When the two numbers have different signs, zero pairs appear. @fig:iad-diff-signs shows two cases. In $8 + (-3)$, there are 3 zero pairs, and 5 positive counters are left. In $6 + (-9)$, there are 6 zero pairs, and 3 negative counters are left.

::: figure fig:iad-diff-signs {fig=s10-iad-diff-signs width=1}
Two numbers with different signs. (a) $8 + (-3)$: three zero pairs, and 5 positive counters left, so the sum is 5. (b) $6 + (-9)$: six zero pairs, and 3 negative counters left, so the sum is $-3$.
:::

::: proposition prop:iad-different-signs (Adding two numbers with different signs)
To add a positive number and a negative number, subtract the smaller absolute value from the larger one. The sum has the sign of the number with the larger absolute value. If the two absolute values are equal, the sum is 0.
:::

::: proof
Show the two numbers with counters, one group of positive counters and one group of negative counters. Each counter of the smaller group makes a zero pair with a counter of the larger group. So the number of zero pairs is the smaller size. The counters that are left all come from the larger group, so they have its kind. Their number is the larger size minus the smaller size. If the two sizes are equal, every counter is in a zero pair, and the sum is 0.
:::

::: example ex:iad-rules (Using the rules)
1. $-7 + 4$: different signs. $7 - 4 = 3$, and $-7$ has the larger absolute value, so the sum is $-3$.
2. $8 + (-3)$: different signs. $8 - 3 = 5$, and $8$ has the larger absolute value, so the sum is $5$.
3. $-348 + 275$: different signs. $348 - 275 = 73$, and $-348$ has the larger absolute value, so the sum is $-73$.
4. $-46.8 + (-19.5)$: same signs. $46.8 + 19.5 = 66.3$, so the sum is $-66.3$.
5. $\tfrac{2}{3} + (-\tfrac{1}{4})$: different signs. $\tfrac{2}{3} - \tfrac{1}{4} = \tfrac{8}{12} - \tfrac{3}{12} = \tfrac{5}{12}$, and $\tfrac{2}{3}$ has the larger absolute value, so the sum is $\tfrac{5}{12}$.
:::

::: example ex:iad-rules-non (A non-example)
Leo writes $-7 + 4 = -11$. He added the absolute values, as for two numbers with the same sign. But $-7$ and $4$ have different signs, so four zero pairs cancel. A quick test shows the error: adding a positive number must give a larger number, by @prop:iad-direction, and $-11$ is smaller than $-7$.
:::

## A method for any two numbers

The two rules together give one method.

::: example ex:iad-method (Adding any two numbers)
Find $-15 + 23$.

Step 1. Look at the signs. One number is negative and one is positive, so use the rule for different signs.

Step 2. Find the absolute values. $\lvert -15 \rvert = 15$ and $\lvert 23 \rvert = 23$.

Step 3. Subtract the smaller absolute value from the larger. $23 - 15 = 8$.

Step 4. Give the result the sign of the number with the larger absolute value. That is $23$, which is positive. So $-15 + 23 = 8$.

Step 5. Check with a move. From $-15$, a move of 23 units to the right passes 0 after 15 units, and goes 8 units more. It ends at 8.
:::

::: pitfall pit:iad-sign-larger (The sign of the larger absolute value)
In a sum of two numbers with different signs, the sign of the result is the sign of the number with the larger absolute value. It is not the sign of the first number, and it is not the sign of the larger number. In $-15 + 23$, the first number is negative, but the sum is positive.
:::

::: check chk:iad-rules-for-adding
1. Find $-9 + (-6)$, $-9 + 6$, $9 + (-6)$ and $-6 + 9$.
2. Find $-125 + 80$ and $-3.6 + (-4.5)$.
3. Find $-\tfrac{3}{4} + \tfrac{1}{2}$.
4. Mai says: "The sum of two negative numbers is always negative, and the sum of two positive numbers is always positive." Is she right? What can you say about the sum of a positive and a negative number?
:::
