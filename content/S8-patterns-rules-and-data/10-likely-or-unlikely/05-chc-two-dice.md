---
title: The sums of two dice
---

Roll two dice and add the numbers. The sum can be any number from 2 to 12. Are all the sums equally likely? Ben thinks so: "There are 11 sums, so each has a chance of 1 in 11."

To find out, count the ways the two dice can fall. The first die has 6 ways, and for each of them the second die has 6 ways. So there are $6 \times 6 = 36$ ways, and they are equally likely. @fig:chc-table shows all 36 of them with their sums.

::: figure fig:chc-table {fig=s8-chc-table width=0.55}
The 36 ways two dice can fall, with their sums. The 6 ways to make 7 are filled.
:::

The sum 7 comes in 6 ways: $1 + 6$, $2 + 5$, $3 + 4$, $4 + 3$, $5 + 2$ and $6 + 1$. So its chance is 6 in 36, which is $\frac{1}{6}$. The sum 2 comes in only 1 way, $1 + 1$, so its chance is 1 in 36. The sum 12 also comes in 1 way.

| Sum | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Ways | 1 | 2 | 3 | 4 | 5 | 6 | 5 | 4 | 3 | 2 | 1 |

::: pitfall pit:chc-eleven (Eleven sums are not equally likely)
Ben counted the sums, not the ways the dice fall. The 11 sums are not equally likely, so you cannot count them to find a chance. Count the 36 ways of the two dice. Note that $3 + 4$ and $4 + 3$ are two different ways: the first die can show 3, or it can show 4.
:::

::: check chk:chc-two-dice
1. In how many ways can two dice make the sum 9? What is its chance?
2. Which is more likely with two dice: a sum of 4 or a sum of 10?
3. What is the chance that two dice show the same number?
:::

## Game: The race of the sums

For 2 to 4 players, with two dice, 11 counters and a board of 11 lanes for the sums 2 to 12, each 5 steps long, as in @fig:chc-race.

1. Each player chooses some of the horses 2 to 12, so that each player has the same number of horses. Put the other horses aside.
2. Take turns to roll the two dice. The horse of the sum moves one step, whoever owns it.
3. The first horse to pass the finish line wins the race for its owner.

::: figure fig:chc-race {fig=s8-chc-race width=0.66}
The race of the sums after some rolls. Horse 7 is in front, and horses 2 and 12 have not moved yet.
:::

Play a few races. Which horses win most often? Before the next race, choose your horses with the table of ways.
