---
title: "Can an infinite sum be finite?"
---

Lan stands 1 m from a wall. She walks half of the distance, $\frac12$ m. Then she walks half of what is left, $\frac14$ m, then half of the rest again, and so on. After each step a gap is left, so the list of steps never ends. How far does Lan walk in total? Each step adds a positive length, and there are infinitely many steps. Can the total be a finite number?

::: figure fig:inf-opening {fig=s20-inf-opening width=0.38}
A square of area 1. Half of it is dark, then half of the rest, then half of the rest again. The pieces $\frac12, \frac14, \frac18, \dots$ fill more and more of the square, and a smaller gap is left each time.
:::

The picture in @fig:inf-opening suggests the answer 1. But we cannot add infinitely many numbers one after another, because the work never ends. This chapter gives a meaning to an endless sum. We add the first $n$ terms, and then we ask where these finite sums go when $n$ grows. Some endless sums have a value, some grow beyond every number, and some jump between values without end.

::: note {for=teachers}
@sec:inf-zeno starts from the puzzles of Zeno and asks what an endless sum means. @sec:inf-partial-sums defines an infinite series, its partial sums and its sum, with a tolerance in the style of the settling sequences of Chapter 1. @sec:inf-without-bound shows series whose partial sums pass every number, among them the harmonic series. @sec:inf-no-sum shows a series whose partial sums jump, and proves that the terms of a series with a sum get small. @sec:inf-compare shows that positive terms with bounded partial sums give a sum, and compares series. This book does not define limits in general; N1 Calculus does. The usual error is the belief that terms which get small always give a sum. Ask students to write the partial sums $S_1, S_2, S_3$ of each new series before they guess.
:::

## Goals

After this chapter you can:

1. write the partial sums of an infinite series and find a formula for them in simple cases;
2. state what it means that a series has a sum, and check it with a tolerance;
3. prove that a series has no sum when its partial sums pass every number or jump between two values;
4. prove with the grouping of Oresme that the harmonic series has no sum;
5. use the size of the terms and a comparison with a known series to decide if a series has a sum.

## What you need

From Chapter 1 you need a [[number-sequence]], its [[sequence-term|terms]], an [[increasing-sequence]] and the idea of terms that settle near a number. From Chapter 3 you need the [[sum-of-first-terms|sum of the first $n$ terms]]. From Chapter 4 you need a [[geometric-sequence]] and its [[common-ratio]], and from Chapter 5 the [[geometric-sum]] of @thm:gsm-sum. From Chapter 6 you need [[sigma-notation]] and the [[telescoping-sum]], and from Chapter 8 [[mathematical-induction]]. From S10 you need the [[absolute-value-as-distance|absolute value]] as a distance, and from S18 the [[number-e]] and the [[natural-log|natural logarithm]].
