---
title: "The domino principle: proof by induction"
---

Stand a long row of dominoes on a table, close enough that each one hits the next when it falls. Push the first one. Does every domino fall, even in a row that never ends? You do not need to watch each domino. Two facts are enough: the first domino falls, and every falling domino knocks over the one after it.

::: figure fig:dmn-opening {fig=s20-dmn-opening width=1}
A row of dominoes. A push starts the first one. Each domino that falls hits the next one, so the fall goes along the whole row.
:::

In earlier chapters we found many formulas from a table: the sum of the odd numbers, the sum of a geometric series, the terms of a rule. A table checks a few cases, and a formula speaks about all whole numbers. This chapter gives a method that checks all of them with two steps, as the dominoes in @fig:dmn-opening do. The method is proof by induction.

::: note {for=teachers}
@sec:dmn-patterns shows patterns that hold for 40 cases or for 5 cases and then fail, so that students feel the need for a proof. @sec:dmn-principle states the principle, names the base case, the induction step and the induction hypothesis, and gives a fixed form for the written proof. @sec:dmn-sums proves sum formulas and a formula for a recursive rule. @sec:dmn-divisibility proves divisibility facts and inequalities, some from a start other than 1. @sec:dmn-pitfalls shows wrong proofs and gives a stronger form of the principle. The usual errors are an induction step that uses the statement for $n + 1$ before it proves it, and a forgotten base case. Ask students to write "Assume" and "We must show" on two separate lines in each step.
:::

## Goals

After this chapter you can:

1. explain why a table of cases does not prove a statement about all whole numbers;
2. state the principle of induction and name its two steps;
3. prove sum formulas, divisibility facts and inequalities by induction;
4. start an induction at a number other than 1 when the statement needs it;
5. find the error in a wrong proof by induction.

## What you need

From S11 you need a [[counterexample]], and from S16 the habit of a proof in which each line has a reason, as in a two-column proof. From Chapter 3 you need the sum $1 + 2 + \dots + n = \frac{n(n + 1)}{2}$ of @thm:gau-sum, and from Chapter 5 the sum of a geometric series of @thm:gsm-sum. From Chapter 6 you need [[sigma-notation]], and from Chapter 7 the [[fibonacci-sequence]] and its [[recursive-rule]]. From S10 you need the [[factorization-into-primes|prime factorization]] of a whole number.
