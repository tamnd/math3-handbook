---
title: "The addition principle"
---

The multiplication principle counts choices made one after the other: this, and then that. Many counts ask for this or that instead. Then we split the objects into groups, count each group and add.

## Cases that do not overlap

::: theorem thm:mpr-addition (The addition principle)
A set of objects is split into groups so that each object is in exactly one group. If the groups have $a_1, a_2, \dots, a_k$ objects, then the set has $a_1 + a_2 + \dots + a_k$ objects.
:::

::: proof
Count the objects group by group. Each object is counted in its own group and in no other group, so each object is counted exactly once.
:::

This rule is the **addition principle**. Its condition is that each object is in exactly one group. The groups must not overlap, and together they must contain all the objects. We call such groups the cases of the count.

::: example ex:mpr-even (Even numbers of three different digits)
We finish the count of @pit:mpr-depends. Split the even numbers from 100 to 999 with three different digits into two cases by the last digit.

- The last digit is 0. The first digit has 9 options, from 1 to 9, and the middle digit has 8 options. This case has $9 \cdot 8 = 72$ numbers.
- The last digit is 2, 4, 6 or 8. This step has 4 options. The first digit is not 0 and not the last digit, so it has 8 options. The middle digit differs from both, so it has 8 options. This case has $4 \cdot 8 \cdot 8 = 256$ numbers.

Each even number is in exactly one case, so by the addition principle there are $72 + 256 = 328$ numbers.
:::

In each case of @ex:mpr-even the multiplication principle works, because inside a case the number of options does not depend on the earlier steps. This is the usual pattern: split into cases, multiply inside each case, then add the cases.

## Roads on a map

A map of roads, as in @fig:mpr-roads, often needs both principles.

::: figure fig:mpr-roads {fig=s21-mpr-roads width=0.8}
Three roads go from the town $A$ to the town $B$, and two roads go from $B$ to $C$. Two more roads go from $A$ to $C$ directly.
:::

::: example ex:mpr-roads (Routes from A to C)
In @fig:mpr-roads, how many routes go from $A$ to $C$ without a return to a town?

A route either passes through $B$ or goes directly. Through $B$, the multiplication principle gives $3 \cdot 2 = 6$ routes. Directly, there are 2 routes. No route is of both kinds, so there are $6 + 2 = 8$ routes.
:::

::: example ex:mpr-plates (Car plates)
In one country, a car plate has either 2 letters followed by 3 digits, as AB 123, or 3 letters followed by 2 digits, as ABC 12. There are 26 letters. How many plates are there?

The first kind has $26^2 \cdot 10^3 = 676\,000$ plates. The second kind has $26^3 \cdot 10^2 = 1\,757\,600$ plates. A plate of the first kind has a digit in the third place, and a plate of the second kind has a letter there, so no plate is of both kinds. The total is $676\,000 + 1\,757\,600 = 2\,433\,600$.
:::

::: pitfall pit:mpr-overlap (Groups that overlap)
"How many numbers from 1 to 20 are even or divisible by 3? There are 10 even numbers and 6 multiples of 3, so 16." But 6, 12 and 18 are in both groups, and they are counted twice. The correct count is $16 - 3 = 13$. The addition principle needs groups that do not overlap. Chapter 6 counts groups that overlap.
:::

::: check chk:mpr-addition
1. A student chooses one book from 6 novels, 4 books of poems and 5 books of history. In how many ways can she choose?
2. In @fig:mpr-roads, a new road is built from $B$ to $C$. How many routes go from $A$ to $C$ now?
3. How many numbers from 10 to 99 have two different digits? Count them with the multiplication principle, and again as all numbers of two digits less those with equal digits.
4. How many odd numbers from 100 to 999 have three different digits?
:::
