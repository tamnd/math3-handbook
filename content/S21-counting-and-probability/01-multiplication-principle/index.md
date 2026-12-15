---
title: "Make a list, then multiply: the multiplication principle"
---

A small café offers a meal of three courses. There are 2 starters, soup or salad. There are 3 main dishes, fish, chicken or rice. There are 2 desserts, fruit or cake. A meal is one starter, one main dish and one dessert. How many different meals can you order?

::: figure fig:mpr-opening {fig=s21-mpr-opening width=1}
The tree of the meals. The first branches give the starter, the next branches the main dish, and the last branches the dessert. Each path from the root to a leaf is one meal, and there are 12 leaves.
:::

You can list the meals, as the tree in @fig:mpr-opening does. Each path from the left to the right is one meal. The tree has 2 branches at the start, 3 branches after each starter and 2 branches after each main dish. So it has $2 \cdot 3 = 6$ paths after two courses and $6 \cdot 2 = 12$ leaves at the end. In this chapter we turn this observation into a rule, and we use it to count objects that are much too many to list, such as the passwords of 8 characters.

::: note {for=teachers}
@sec:mpr-lists asks for careful lists in a fixed order, with trees and tables from S13. @sec:mpr-product states and proves the multiplication principle, first for two stages with a rectangle of dots and then for any number of stages. @sec:mpr-addition gives the addition principle and splits a count into cases. @sec:mpr-words counts strings and subsets, and proves that a set of $n$ elements has $2^n$ subsets by a match with strings of Y and N. This match is the first of many in the book. The usual mistake of the chapter is to multiply when the number of choices at a stage depends on an earlier choice. Ask students to say "for each first choice, there are ... second choices" aloud before they multiply.
:::

## Goals

After this chapter you can:

1. make a list of all the objects of a small count, in an order that misses none and repeats none;
2. count the outcomes of choices made one after the other with the multiplication principle;
3. split a count into cases that do not overlap, and add the cases;
4. count the strings of a given length from a given set of symbols;
5. count the subsets of a finite set.

## What you need

From S13, Chapter 9, you need the [[tree-diagram|tree diagrams]] and the [[table-of-outcomes|tables of outcomes]] of a [[two-stage-experiment]]. From S15, Chapter 1, you need [[power|powers]] such as $2^{10}$ and $10^6$. From S11, Chapter 5, you need sets written with braces, as $\{2, 4, 6\}$. Proofs by induction from S20, Chapter 8, appear once.
