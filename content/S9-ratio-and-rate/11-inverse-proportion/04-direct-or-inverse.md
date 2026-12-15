---
title: Direct or inverse?
---

A baker sells bread rolls. Ten rolls cost 30, and 20 rolls cost 60. A teacher puts 30 learners into teams. Ten teams have 3 learners each, and 15 teams have 2 learners each. In both stories one quantity goes from 10 to a larger number. In the first story the other quantity grows too. In the second story it gets smaller. How do you decide which kind of story you have? Look at a table, and test what stays the same.

## Two tests

From Chapter 9 you know the test for direct [[proportion]]: the [[ratio]] $y \div x$ is the same for all the pairs. From @sec:constant-product you know the test for inverse proportion: the product $x \times y$ is the same for all the pairs. @fig:ivp-tests shows the two tests on three tables.

::: figure fig:ivp-tests {fig=s9-ivp-tests width=1}
Two tests on three tables. (a) $y \div x$ is 3 for each pair: the quantities are proportional. (b) $x \times y$ is 36 for each pair: the quantities are inversely proportional. (c) $x \times y$ is 9, 14 and 12, and $y \div x$ changes too: the quantities are neither.
:::

::: example ex:ivp-test-steps (Test a table)
Decide if $x$ and $y$ are directly proportional, inversely proportional or neither.

| $x$ | 3 | 5 | 6 | 10 |
| --- | --- | --- | --- | --- |
| $y$ | 20 | 12 | 10 | 6 |

Step 1. Look at the direction. As $x$ grows, $y$ gets smaller. So the quantities cannot be directly proportional.

Step 2. Compute the product for each column: $3 \times 20 = 60$, $5 \times 12 = 60$, $6 \times 10 = 60$ and $10 \times 6 = 60$.

Step 3. All the products are 60. So $x$ and $y$ are inversely proportional with constant product 60.
:::

Step 1 is a quick first look. It can rule out one kind, but it cannot prove the other kind. Step 2 is the test that decides.

::: proposition prop:ivp-not-both (Never both)
Two quantities whose values change cannot be both directly proportional and inversely proportional.
:::

::: proof
Take two pairs of values, $(x, y)$ and $(x', y')$, with $x'$ larger than $x$. If the quantities are directly proportional, $x' = n \times x$ for a number $n$ larger than 1, and then $y' = n \times y$, so $y'$ is larger than $y$. If they are inversely proportional, then by @prop:ivp-double-half $y' = y \div n$, so $y'$ is smaller than $y$. A number cannot be both larger and smaller than $y$. So the two kinds cannot hold at the same time.
:::

## Speed and time

For a trip of fixed length, the speed and the time are inversely proportional. The distance is the product: distance = speed × time. This is the [[speed]] of Chapter 4, read in a new way.

For a fixed time, the story changes. A car drives for 2 hours. At 50 km/h it goes 100 km, and at 80 km/h it goes 160 km. Now the speed and the distance are directly proportional, with ratio 2, the time. The same three quantities give an inverse proportion or a direct proportion. It depends on which quantity stays the same.

::: example ex:ivp-speed-fixed (Which quantity is fixed?)
1. A runner runs 10 km. Her speed and her time are inversely proportional, because the distance is fixed.
2. A runner runs for 1 hour. Her speed and the distance are directly proportional, because the time is fixed.
3. A runner runs at 12 km/h. The time and the distance are directly proportional, because the speed is fixed.
:::

## Shares and the size of a share

A prize of 600 is shared fairly. The number of winners and the size of each share are inversely proportional with constant product 600. Two winners get 300 each, 3 winners get 200 each, and 5 winners get 120 each.

If each winner gets the same fixed amount, say 50, then the story is direct. The number of winners and the money paid out together are directly proportional: 2 winners cost 100, 3 winners cost 150. Again, ask what is fixed: the total, or the size of a share.

## Stories that are neither

Many stories are neither direct nor inverse. Here are three.

::: example ex:ivp-neither (Neither direct nor inverse)
1. A taxi costs 30 to start and 10 for each kilometre. The cost of 1 km is 40 and the cost of 2 km is 50. The ratios $40 \div 1$ and $50 \div 2$ differ, and the products $1 \times 40$ and $2 \times 50$ differ too.
2. A child's age and height: they grow together, but the height does not double when the age doubles.
3. The water left in the tank of @fig:ivp-tank: it goes down as the time grows, but the product is not the same.
:::

::: pitfall pit:ivp-direction-only (Deciding by the direction)
Ravi sees the table $x = 1, 2, 4$ and $y = 9, 7, 3$. He says: "As $x$ grows, $y$ goes down, so they are inversely proportional." But $1 \times 9 = 9$, $2 \times 7 = 14$ and $4 \times 3 = 12$. The products are not the same. "More means less" is a hint, not a test. Always compute the products.
:::

::: check chk:ivp-direct-inverse
For each table, decide if $x$ and $y$ are directly proportional, inversely proportional or neither. Give the constant if there is one.

1. $x$: 2, 4, 5; $y$: 10, 5, 4.
2. $x$: 2, 4, 5; $y$: 6, 12, 15.
3. $x$: 2, 4, 5; $y$: 12, 8, 6.
4. A pool is filled by hoses that are all the same. Are the number of hoses and the time to fill the pool directly proportional, inversely proportional or neither? What do you assume?
:::
