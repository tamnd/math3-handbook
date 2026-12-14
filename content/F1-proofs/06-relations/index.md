---
title: Relations, equivalence and order
---

At 10 o'clock a friend says that she will call you in 4 hours. You know that the call comes at 2 o'clock, not at 14 o'clock. A clock treats 14 and 2 as the same hour, and also 26 and $-10$. @fig:clock-mod-12 winds the integers round the face of a clock. All the numbers that land on one place form one "hour".

::: figure fig:clock-mod-12 {fig=f1-clock-mod-12 width=0.4}
The integers wound round a clock with the hours 0 to 11. The numbers 2, 14, 26 and $-10$ land on the same place, because they differ by multiples of 12.
:::

The clock compares two integers and answers yes or no: do they land on the same place? Such a comparison is a relation. Relations are everywhere in mathematics: "$a < b$", "$a$ divides $b$", "the set $S$ is a subset of $T$", "the two triangles are similar". In this chapter a relation is a set of pairs, in the same way as a function was a set of pairs in Chapter 5. We study two kinds of relations in detail. An equivalence relation says when two objects are "the same for our purpose", like 14 and 2 on the clock. It cuts a set into classes, and the classes become the elements of a new set. An order relation says when one object comes "before" another, like $\leq$ for numbers or $\subseteq$ for sets. It leads to upper bounds and least upper bounds, which the volume on calculus uses to describe the real numbers.

## Goals

After this chapter you can:

- write a relation as a set of pairs, as a table of zeros and ones and as a directed graph;
- decide whether a relation is reflexive, symmetric, antisymmetric or transitive, with a proof or a counterexample;
- prove that a relation is an equivalence relation and find its equivalence classes;
- pass between equivalence relations and partitions of a set;
- check that a rule on a quotient set is well defined, and build the integers from pairs of natural numbers;
- draw the Hasse diagram of a finite partial order;
- find the upper bounds, the least upper bound, the maximal elements and the greatest element of a set in a partial order.

## Prerequisites

You need the sets of Chapter 4, in particular subsets, the power set (@def:power-set) and the Cartesian product (@def:cartesian-product). From Chapter 5 you need functions (@def:function), their graphs (@def:graph-of-function), and injective, surjective and bijective functions. From Chapters 1 to 3 you need "for all", "there exists", implications and the main kinds of proof. We use the division of integers with a remainder from school, and the words "$a$ divides $b$", written $a \mid b$: there is an integer $k$ with $b = ak$. Chapter 8 proves the facts about division.
