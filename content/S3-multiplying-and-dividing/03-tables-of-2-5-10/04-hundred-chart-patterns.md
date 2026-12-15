---
title: Patterns on the hundred chart
---

Colour the products of a table on a hundred chart, and you see a pattern. @fig:tab-chart shows the three tables. In (a), the twos fill every second square. In (b), the fives make two columns, under 5 and under 10. In (c), the tens make one column at the right end.

::: figure fig:tab-chart {fig=s3-tab-chart width=1}
The tables on a hundred chart, from 1 to 100: (a) counting in twos; (b) counting in fives; (c) counting in tens.
:::

::: proposition prop:tab-last-digits (The last digit tells)
The products of 10 end in 0. The products of 5 end in 0 or 5. The products of 2 end in 0, 2, 4, 6 or 8.
:::

::: proof (Why it works)
Each row of the hundred chart has 10 squares. So a step of 10 goes straight down the chart, and the ones digit stays 0. A step of 5 goes half a row, so the ones digit goes 5, 0, 5, 0. A step of 2 jumps over one square, so the ones digit goes 2, 4, 6, 8, 0 again and again.
:::

::: example ex:tab-is-it-five (In the table of 5?)
Is 45 in the table of 5? It ends in 5, so yes: count in fives to 45, and you make 9 steps, so $9 \times 5 = 45$. Is 52 in the table of 5? It ends in 2, so no.
:::

::: pitfall pit:tab-first-digit (Look at the last digit)
Ben says: "27 starts with 2, so it is in the table of 2." But the first digit does not tell. Look at the last digit: 27 ends in 7, so counting in twos jumps over it: 24, 26, 28.
:::

## Game: Table bingo

A game for two or more players. Each player draws a card of 3 rows of 3 squares and writes 9 different numbers from the tables of 2, 5 and 10 in it. Roll two dice. The first die is the number of steps. The second die picks the table: 1 or 2 means 2, 3 or 4 means 5, and 5 or 6 means 10. Say the product. A player who has it on the card crosses it out. The first player with a full row wins. @fig:tab-game shows a card and one roll.

::: figure fig:tab-game {fig=s3-tab-game width=1}
Table bingo: (a) the roll 3 and 5 means $3 \times 10 = 30$; (b) Lan's card, with 30 crossed out.
:::

::: check chk:tab-patterns
1. Which of these numbers are in the table of 10: 40, 45, 100?
2. Which of these numbers are in the table of 5: 15, 22, 35?
3. Is 18 in the table of 2? Count in twos to see how many steps.
:::
