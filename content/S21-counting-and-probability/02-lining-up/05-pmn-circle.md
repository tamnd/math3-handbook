---
title: "Round tables"
---

Four friends, $A$, $B$, $C$ and $D$, sit at a round table with 4 seats. Only the order around the table matters to them: who sits on the left and who sits on the right of each person. If all of them move one seat in the same direction, the seating does not change.

So two seatings are the same if one is a turn of the other. In how many different ways can the four friends sit?

## Fix one person

Turn each seating so that $A$ sits in the top seat. Each seating has exactly one such turn. Then $B$, $C$ and $D$ fill the other three seats, clockwise from $A$, in any order. So there are $3! = 6$ seatings, as @fig:pmn-circle shows.

::: figure fig:pmn-circle {fig=s21-pmn-circle width=1}
The 6 different seatings of four friends at a round table. In each seating, $A$ sits at the top, and the other three friends sit clockwise from $A$ in one of $3! = 6$ orders.
:::

::: theorem thm:pmn-circle (Seatings at a round table)
Let $n \ge 1$. There are $n$ people and a round table with $n$ seats, and two seatings that differ by a turn of the table are the same. Then there are $(n - 1)!$ different seatings.
:::

::: proof
Choose one person $P$. Each seating has exactly one turn that puts $P$ in the top seat, so we can count the seatings with $P$ at the top. Read the other $n - 1$ people clockwise from $P$. This gives an arrangement of the $n - 1$ people, and each arrangement gives exactly one seating. By @thm:pmn-orders there are $(n - 1)!$ arrangements.
:::

There is a second way to see the count. Number the seats from 1 to $n$. Then there are $n!$ seatings in a row of numbered seats. Each round seating gives exactly $n$ of them, one for each turn of the table. So there are $\frac{n!}{n} = (n - 1)!$ round seatings. This is the idea of @sec:pmn-repeats again: count each object several times, then divide.

::: example ex:pmn-round-ten (Ten guests at a round table)
The ten guests of the start of the chapter now sit at a round table with ten seats. By @thm:pmn-circle there are $9! = 362\,880$ different seatings. This is $\frac{1}{10}$ of the 3 628 800 orders in a row.
:::

::: example ex:pmn-couples (Couples side by side)
Three couples sit at a round table with 6 seats, and each couple sits side by side. In how many ways can they sit?

Tie each couple into one block. The 3 blocks sit around the table in $(3 - 1)! = 2$ orders. For each of these orders, each couple can sit in 2 orders inside its block. So there are $2 \cdot 2 \cdot 2 \cdot 2 = 16$ seatings.
:::

::: pitfall pit:pmn-necklace (A necklace can be turned over)
Five different beads are on a necklace. Kai counts $(5 - 1)! = 24$ necklaces. But a necklace can also be turned over, and this changes clockwise into counterclockwise. A seating at a table cannot be turned over. For 3 or more beads, each necklace appears twice among the 24 orders, so there are $\frac{24}{2} = 12$ necklaces. Always ask which moves give the same object.
:::

::: check chk:pmn-circle
1. In how many ways can 6 people sit at a round table with 6 seats?
2. Five people sit at a round table with 5 seats, and Ann sits next to Ben. How many seatings are there?
3. How many different necklaces can you make with 6 different beads?
4. The seats of a round table have numbers from 1 to $n$, and the number of the seat matters. Why are there now $n!$ seatings?
:::
