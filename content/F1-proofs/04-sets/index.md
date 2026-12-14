---
title: Sets
---

Write down the numbers that divide 12: they are 1, 2, 3, 4, 6 and 12. Now write down the numbers that divide 18: they are 1, 2, 3, 6, 9 and 18. Each list is one object with six members, and we can compare the two objects. Four numbers, 1, 2, 3 and 6, are on both lists. They are the common divisors of 12 and 18, and the largest of them, 6, is the greatest common divisor. @fig:sets-opening puts the two lists in two overlapping circles, with the common numbers in the shaded overlap.

::: figure fig:sets-opening {fig=f1-sets-opening width=0.6}
The divisors of 12 (the set $A$) and the divisors of 18 (the set $B$). The shaded overlap holds the numbers in both sets, $\{1, 2, 3, 6\}$: these are the divisors of 6.
:::

A collection of objects that we treat as one object is a set. Sets are the common language of mathematics. A line in the plane is a set of points, the solutions of an equation form a set, and in the next two chapters a function and a relation will be sets of pairs. This chapter gives you the words and the symbols of this language: elements, subsets, unions, intersections, differences and complements. It also gives you one method of proof that you will use for the rest of this book. To show that two sets are equal, you take an element of one and show that it is in the other, and then you do the same in the other direction. Each step of such a proof uses the logic of Chapters 1 to 3: "and", "or", "not", "if, then" and the quantifiers. The chapter ends with a warning. Not every collection that we can describe is a set, and Bertrand Russell found in 1901 a description that gives a contradiction.

## Goals

After this chapter you can:

- write a set by a list of its elements and by a property, and decide whether an object is an element of a set;
- tell the difference between "is an element of" and "is a subset of";
- prove that one set is a subset of another, and prove that two sets are equal by showing two inclusions;
- compute unions, intersections, differences and complements, and draw them in Venn diagrams;
- prove laws of sets, such as the distributive laws and De Morgan's laws, from the laws of logic;
- compute the union and the intersection of an infinite family of intervals;
- list the subsets of a small set, and count the subsets and the ordered pairs of finite sets;
- explain Russell's paradox and how mathematics avoids it.

## Prerequisites

You need the logic of Chapter 1: the connectives "and", "or" and "not", the implication "if $P$ then $Q$", the biconditional "$P$ if and only if $Q$", and De Morgan's laws for statements. From Chapter 2 you need the quantifiers "for all" and "there exists" and the negation of quantified statements. From Chapter 3 you need direct proofs, proofs by contradiction and counterexamples. From school you need the integers, the rational and the real numbers, the intervals of the number line, and the solution sets of equations.
