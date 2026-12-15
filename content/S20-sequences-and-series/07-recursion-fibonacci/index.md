---
title: "Each term from the one before: recursion and the Fibonacci numbers"
---

A farmer puts one pair of newborn rabbits in a field with a wall around it. A pair of rabbits is old enough to have young after one month. From then on, each pair has one new pair every month, and no rabbit dies. How many pairs are in the field after one year?

::: figure fig:rcs-opening {fig=s20-rcs-opening width=0.85}
The pairs of rabbits in the first six months. An open dot is a young pair and a full dot is an adult pair. Each adult pair has a young pair in the next month, and each young pair becomes adult. The counts are 1, 1, 2, 3, 5, 8.
:::

In @fig:rcs-opening we can count the pairs month by month, but the picture soon gets too big. There is a better way. Each month, the number of pairs comes from the numbers of the two months before. With this rule we can go on as far as we like. In this chapter we study sequences that are given in this way, by a first term and a rule for the next term. The most famous of them is the sequence of the rabbits, the Fibonacci numbers.

::: note {for=teachers}
@sec:rcs-rules defines a recursive rule and an explicit formula, and proves that two sequences with the same start and the same rule are equal. This short argument is the seed of the proofs by induction of Chapter 8. @sec:rcs-rabbits sets up the Fibonacci sequence from the rabbits of Leonardo of Pisa. @sec:rcs-counting counts ways to climb stairs and to tile a strip, and finds the Fibonacci numbers again. @sec:rcs-patterns proves sum rules by telescoping and studies even terms and a puzzle with a missing square. @sec:rcs-golden finds the golden ratio as the limit of the ratios and proves the formula of Binet. The usual errors are a rule with no start, a two step rule with only one start term, and a guess from five terms that is taken as a proof. Let students compute terms by hand or in a spreadsheet column before they look for formulas.
:::

## Goals

After this chapter you can:

1. give a sequence by a recursive rule, compute its terms, and prove an explicit formula from the start and the rule;
2. compute the Fibonacci numbers and find them in counting problems with stairs, tiles and rhythms;
3. prove sum rules for the Fibonacci numbers with telescoping sums;
4. explain why the ratios of neighbour Fibonacci numbers approach the golden ratio, and use the formula of Binet.

## What you need

From Chapter 1 you need a [[number-sequence|sequence]], its [[sequence-term|terms]] and the formula for the [[nth-term]]. From Chapter 2 you need an [[arithmetic-sequence]] and @prop:ari-nth. From Chapter 6 you need [[sigma-notation]] and the [[telescoping-sum|telescoping sums]] of @thm:sig-telescope. From S17 you need the [[function-iterate|iterates]] of a function, its [[fixed-point-of-function|fixed points]] and @thm:fcomp-linear-iterate. From S15 you need the quadratic formula, @thm:qf-formula.
