---
title: Remainders from the tables
---

To find $29 \div 6$, you do not need 29 counters. Count in sixes on a number line, as in @fig:rem-line: 6, 12, 18, 24. The next step would be 30, which is past 29. So 4 steps fit, and from 24 to 29 is 5 more. That gives $29 \div 6 = 4 \text{ r } 5$.

::: figure fig:rem-line {fig=s3-rem-line width=1}
$29 \div 6$: 4 hops of 6 reach 24, and 5 more reach 29.
:::

::: proposition prop:rem-tables (The biggest fact that fits)
To divide by a number, find the biggest product in its table that is not more than the number you share. Its other factor is the answer, and the difference is the remainder.
:::

::: proof (Why it works)
The product is the number of things in the full groups. A bigger product of the table is too many. So the full groups use the biggest product that fits, and what is left is the difference.
:::

::: example ex:rem-legs (Legs of tables)
Ben has 30 table legs, and each table needs 4. $7 \times 4 = 28$, and $8 \times 4 = 32$ is too many. So $30 \div 4 = 7 \text{ r } 2$: he can make 7 tables, and 2 legs are left.
:::

::: pitfall pit:rem-past-the-number (Do not go past the number)
For $29 \div 6$, Kim takes $5 \times 6 = 30$, because 30 is near 29. But 30 is more than 29, so 5 full groups of 6 do not fit. Take $4 \times 6 = 24$.
:::

## Game: Leftover race

A game for two players, with a die, a pile of cards from 10 to 30, and a track from 0 to 15. Each player has a counter on 0. On your turn, take a card and roll the die. Divide the number on the card by the number on the die, and move your counter forward by the remainder. A roll of 1 gives no remainder, so it is a lost turn. The first player to reach 15 wins. @fig:rem-game shows one turn.

::: figure fig:rem-game {fig=s3-rem-game width=0.95}
Leftover race: the card 23 and the die 4 give $23 \div 4 = 5 \text{ r } 3$, so Lan moves 3.
:::

::: check chk:rem-tables
1. Find $25 \div 3$ and $25 \div 7$.
2. Find $40 \div 9$ and $50 \div 8$.
3. What is the biggest remainder that you can get in the Leftover race?
:::
