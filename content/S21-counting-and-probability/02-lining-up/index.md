---
title: "Arrangements: permutations and n!"
---

Ten guests come to a dinner. The host puts ten chairs in a row on one side of a long table. In how many different orders can the guests sit? Before you compute, make a guess: is the answer more than a million?

::: figure fig:pmn-opening {fig=s21-pmn-opening width=0.85}
The orders of three guests $A$, $B$ and $C$ on three chairs. The first chair has 3 options, the second chair 2 options and the last chair 1 option. The 6 leaves give the 6 orders.
:::

Start with three guests, as in @fig:pmn-opening. The first chair has 3 options. For each of them, 2 guests are left for the second chair, and then 1 guest is left for the last chair. So there are $3 \cdot 2 \cdot 1 = 6$ orders. With ten guests the same reasoning gives $10 \cdot 9 \cdot 8 \cdots 2 \cdot 1 = 3\,628\,800$ orders. If the guests change their order once each minute, day and night, they need almost 7 years to sit in all the orders.

::: note {for=teachers}
The whole chapter is one application of the multiplication principle of Chapter 1, @thm:mpr-product and @cor:mpr-steps, where the number of options goes down by one at each step. @sec:pmn-orders counts the orders of all the objects of a set. @sec:pmn-factorial gives the factorial, explains why $0! = 1$, and treats a block of people who sit together. @sec:pmn-some counts the lists of some of the objects. @sec:pmn-repeats counts the words from letters that repeat, such as BANANA, by labels on the equal letters. @sec:pmn-circle counts seatings at a round table by fixing one person. The idea of @sec:pmn-repeats, to count each object several times and then divide, is the idea of Chapter 3. Spend time on it.
:::

## Goals

After this chapter you can:

1. count the orders of $n$ different objects and compute with the factorial $n!$;
2. count the lists of $k$ different objects chosen from $n$ objects, in order;
3. count the words made from letters that repeat;
4. count the seatings of people at a round table;
5. use blocks for objects that must stay together, and say when a count must be divided.

## What you need

From Chapter 1 you need the [[multiplication-principle]] for many steps, @cor:mpr-steps, the [[addition-principle]], and [[letter-string|strings]]. Lists in dictionary order, from @sec:mpr-lists, help you to check a count on a small case.
