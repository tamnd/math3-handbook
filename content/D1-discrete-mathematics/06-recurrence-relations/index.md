---
title: Recurrences
---

Three discs of different sizes sit on a peg, the largest at the bottom. You must move them to a second peg, one disc at a time, and you may never put a disc on a smaller one. A third peg is free for help. How many moves do you need? And how many with 64 discs? You do not need to try all ways of moving. With $n$ discs you must first clear the top $n - 1$ discs away from the largest, then move the largest, then bring the $n - 1$ discs back on top of it. So the count for $n$ discs comes from the count for $n - 1$ discs.

::: figure fig:rec-hanoi {fig=d1-hanoi width=0.9}
The towers of Hanoi with three discs. The first three moves carry the top two discs to peg 2, move 4 carries the largest disc to peg 3, and the last three moves carry the two discs onto it.
:::

A rule that gives each term of a sequence from the terms before it is a recurrence. You met recurrences in F1 Chapter 7 as [[recursive-definition|recursive definitions]], with the [[fibonacci-number|Fibonacci numbers]] as the main example. There, induction proved facts about a sequence once you had a guess. This chapter finds the formulas without a guess, for the large class of linear recurrences with constant coefficients. The method turns a question about sequences into a question about the roots of a polynomial. It explains why the Fibonacci numbers grow like powers of the golden ratio $(1 + \sqrt{5})/2$, and it gives a fast way to compute them.

## Goals

After this chapter you can:

- set up a recurrence for a counting problem by cutting the objects of size $n$ into smaller ones;
- solve a linear recurrence with constant coefficients from the roots of its characteristic polynomial, when the roots are distinct and when some are repeated;
- solve a linear recurrence with an extra term, as one particular solution plus the solutions of the recurrence without the term;
- prove Binet's formula for the Fibonacci numbers, and use it to estimate their size and the quotients $F_{n+1}/F_n$;
- compute $F_n$ for large $n$ with about $\log_2 n$ steps by fast doubling, and say where floating point arithmetic fails;
- change some recurrences that are not linear into linear ones by a substitution.

## Prerequisites

You need [[recursive-definition|recursive definitions]], [[strong-induction|strong induction]] and the [[fibonacci-number|Fibonacci numbers]] of F1 Chapter 7, with the exercises on Fibonacci identities there. You need the counting of Chapters 1 and 2: the [[sum-rule|sum rule]], [[word|words]] and [[binomial-coefficient|binomial coefficients]]. From school algebra you need polynomials, their roots and the quadratic formula. Section 2 meets complex roots once, in an example, and the rest of the chapter uses real numbers.
