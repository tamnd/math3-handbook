---
title: How many handshakes?
---

Five friends meet. Each friend shakes hands once with each of the others. How many handshakes are there?

Try small numbers first. Draw each person as a dot, and each handshake as a line between two dots, as in @fig:pzr-hands. Then put the results in a table.

::: figure fig:pzr-hands {fig=s8-pzr-hands width=0.9}
A line for each handshake. 2 people make 1 handshake, 3 make 3, 4 make 6 and 5 make 10.
:::

| People | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- |
| Handshakes | 1 | 3 | 6 | 10 | 15 |

The handshakes are the triangle numbers of @sec:grw-square-triangle. A new person shakes hands with all the people already there. So the 6th person adds 5 handshakes, and $10 + 5 = 15$. For a large group, a rule with a letter is faster.

::: proposition prop:pzr-hands (The handshake rule)
When $n$ people each shake hands once with each of the others, there are $n \times (n - 1) \div 2$ handshakes.
:::

::: proof
Each of the $n$ people shakes $n - 1$ hands. This gives $n \times (n - 1)$ shakes of a hand. But each handshake has two hands in it, so we counted each handshake twice. Halve it.
:::

::: example ex:pzr-class (A class of 30)
In a class of 30 children, there are $30 \times 29 \div 2 = 435$ handshakes. Check the rule with 5 people: $5 \times 4 \div 2 = 10$, as in @fig:pzr-hands.
:::

::: pitfall pit:pzr-twice (Each handshake counted twice)
Ben says, "5 people each shake 4 hands, so there are 20 handshakes." But when Kim shakes hands with Lan, that is one handshake, and Ben counted it for Kim and again for Lan. Halve the 20 to get 10.
:::

::: check chk:pzr-handshakes
1. How many handshakes do 10 people make?
2. In a football league of 8 teams, each team plays each other team once. How many games are there?
3. A group made 21 handshakes. How many people were there?
:::
