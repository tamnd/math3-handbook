---
title: How to attack a problem
---

Put six points on a circle and join each pair of them by a chord. How many regions do the chords cut the disc into? @fig:atk-opening shows the first six cases. With one point there is one region, and then 2, 4, 8 and 16. Anyone who looks at these five numbers expects 32 next. The sixth circle has 31 regions.

::: figure fig:atk-opening {fig=d11-atk-opening}
The chords between $n$ points on a circle, for $n = 1, 2, \dots, 6$, with no three chords through one point inside. The counts double four times, and then the doubling stops: six points give 31 regions, not 32.
:::

This chapter is about what to do with a problem that you cannot solve at once, which is the usual state at an olympiad. There is no recipe, but there are habits that help, and the chapter shows them at work on real problems. Section 1 reads a problem slowly. Section 2 makes tables and guesses, and shows with the circle that a pattern can fail. Section 3 turns guesses into proofs, among them the balance problem of the International Mathematical Olympiad of 2011. Sections 4 and 5 change the problem: work backwards, count the complement, translate, or ask a more general question. Section 6 is about the written solution.

## Goals

After this chapter you can:

- read a problem and say what is given, what is asked and what form the answer takes;
- compute small cases, put them in a table, and make a guess from the table;
- test a guess before you trust it, and know that a few cases never prove a pattern;
- turn a guess into a proof by induction or by a recursion found in the structure of the problem;
- change a problem: work backwards, count the complement, translate it, and add or drop a condition;
- prove a stronger statement when the weaker one resists induction;
- write a complete solution that gives the answer, shows that it works and shows that nothing else works.

## Prerequisites

You need [[proof-by-induction|proof by induction]] and [[strong-induction|strong induction]] from F1 Chapter 7, with the [[base-case|base case]] and the [[induction-hypothesis|induction hypothesis]], and the [[proof-by-contradiction|proof by contradiction]] of F1 Chapter 3. You need the [[binomial-coefficient|binomial coefficients]] and the [[fibonacci-number|Fibonacci numbers]] of F1 Chapter 7, with the counting of D1 Chapter 2 and the recurrences of D1 Chapter 6. From D1 Chapter 9 you need the language of graphs: vertices, edges and the [[vertex-degree|degree]] of a vertex. Section 2 uses the binary form of a number, the [[base-representation|representation in base 2]] of F1 Chapter 8. One exercise counts regions with Euler's formula, @thm:euler-formula of D1 Chapter 13.
