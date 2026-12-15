---
title: The laws of adding
---

Leo looks at his bank account for one week. On Monday he gets 12 for helping a neighbour. On Tuesday he pays 5 for a book, and on Wednesday 8 for a ticket. On Thursday he gets 3 back from a friend, and on Friday he pays 6 for lunch. He started the week at 0. Where is his account now? He could add the numbers one by one. Is there a faster way?

## The order and the grouping do not matter

For numbers that are 0 or more, you know two laws of addition. The commutative law says $a + b = b + a$: the order does not matter. The associative law says $(a + b) + c = a + (b + c)$: the grouping does not matter. Do these laws still hold when some of the numbers are negative? @fig:iad-swap tests the first law with $-2 + 5$ and $5 + (-2)$.

::: figure fig:iad-swap {fig=s10-iad-swap width=1}
The order of adding. (a) From 0, the move $-2$ and then the move $+5$ end at 3. (b) From 0, the move $+5$ and then the move $-2$ end at 3 too. So $-2 + 5 = 5 + (-2)$.
:::

::: proposition prop:iad-laws (The laws of addition for all numbers)
For all numbers $a$, $b$ and $c$, positive, negative or 0:

1. $a + b = b + a$ (the commutative law);
2. $(a + b) + c = a + (b + c)$ (the associative law);
3. $a + 0 = a$.
:::

::: proof
Think of integers as groups of counters. The sum $a + b$ is the group that you get when you put the counters of $a$ and the counters of $b$ together. Putting $b$ in with $a$ gives the same pile as putting $a$ in with $b$. So $a + b = b + a$. For three numbers, you put three groups together. It does not matter which two you join first, because the final pile has the same counters. So $(a + b) + c = a + (b + c)$. Adding 0 means adding no counters, so $a + 0 = a$. For fractions and decimals, use the moves: the end of a chain of moves depends only on how far right and how far left you go in total.
:::

The laws say that a sum of many numbers has one value, whatever the order and the grouping. So we can write $-2 + 5 + (-4)$ with no brackets for the grouping, and we can add its numbers in any order.

::: example ex:iad-laws (Using the laws to add fast)
1. $-37 + 59 + 37$. Put the opposites together: $-37 + 37 = 0$. So the sum is $0 + 59 = 59$.
2. $-6 + 13 + (-4)$. Put the negative numbers together: $-6 + (-4) = -10$. Then $-10 + 13 = 3$.
3. $2.5 + (-7) + 7.5$. Put $2.5$ and $7.5$ together: $10$. Then $10 + (-7) = 3$.
:::

::: example ex:iad-laws-non (A non-example)
Leo moves the numbers of $8 + (-3)$ around, and writes $3 + (-8)$. This is not the same sum: $8 + (-3) = 5$, but $3 + (-8) = -5$. He moved the minus sign from one number to the other. A sign belongs to its number. When you change the order, each number keeps its own sign: $8 + (-3) = -3 + 8$.
:::

## Collecting the positive and the negative numbers

The laws give a fast method for a long sum. Collect all the positive numbers, collect all the negative numbers, add each group, and then add the two results. @fig:iad-chain shows Leo's week as a chain of moves from 0.

::: figure fig:iad-chain {fig=s10-iad-chain width=1}
Leo's account for one week, as moves from 0, stacked from the bottom up: $+12$, $-5$, $-8$, $+3$ and $-6$. The last move ends at $-4$.
:::

::: example ex:iad-collect (A week of money)
Find $12 + (-5) + (-8) + 3 + (-6)$.

Step 1. Collect the positive numbers. $12 + 3 = 15$.

Step 2. Collect the negative numbers. $-5 + (-8) + (-6) = -19$, by the rule for the same signs.

Step 3. Add the two results. $15 + (-19)$ has different signs. $19 - 15 = 4$, and $-19$ has the larger absolute value. So the sum is $-4$.

Step 4. Answer the question. Leo's account is at $-4$: he owes 4. @fig:iad-chain shows the same end.
:::

With this method, only one step needs the rule for different signs. Each group has numbers of one sign, which are easy to add.

::: example ex:iad-scores (Scores in a quiz)
In a quiz, a right answer scores $+4$, a wrong answer scores $-1$ and no answer scores 0. Mai's answers score $4$, $-1$, $4$, $0$, $-1$, $-1$, $4$, $-1$. Her positive scores make $4 + 4 + 4 = 12$. Her negative scores make $-1 + (-1) + (-1) + (-1) = -4$. Her total is $12 + (-4) = 8$.
:::

::: pitfall pit:iad-lose-sign (Each number keeps its sign)
When you rearrange a long sum, copy each number with its own sign. It helps to circle the negative numbers first, then to cross out each number when you put it into a group. Count the numbers in your groups at the end: the count must equal the count of the numbers in the sum.
:::

::: check chk:iad-laws-of-adding
1. Find $-45 + 18 + 45$ in your head.
2. Find $-3 + 8 + (-7) + 2 + (-5)$ by collecting the positive and the negative numbers.
3. A lift starts at floor 0. It moves $+6$, $-4$, $-5$, $+2$ and $-3$ floors. Where does it end?
4. Is $-9 + 4$ the same as $4 + (-9)$? Is it the same as $9 + (-4)$? Explain.
:::
