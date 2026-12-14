---
title: Series of numbers
---

Add $\tfrac12$, then $\tfrac14$, then $\tfrac18$, and keep going. After ten terms the total is $0.9990234375$, and no number of terms takes it past 1. Now add $1$, then $\tfrac12$, then $\tfrac13$, then $\tfrac14$. These terms shrink too, but the total passes 2 after four terms, 3 after eleven, and 10 after 12367. @fig:ser-partial-sums draws the two running totals as staircases. The first staircase levels off under the line at height 1. The second keeps climbing, with smaller and smaller steps, past every height.

::: figure fig:ser-partial-sums {fig=n1-partial-sums width=1}
The partial sums $s_n$ of two series as staircases: the step at $n$ has height $s_n$, and the rise to the next step is the next term. (a) For $\tfrac12 + \tfrac14 + \tfrac18 + \dots$ each rise is half of the gap that is left to 1, and the stairs level off at 1. (b) For $1 + \tfrac12 + \tfrac13 + \dots$ the rises shrink to 0, but the stairs pass every height.
:::

An infinite sum has no meaning until we give it one. This chapter gives it the meaning that the pictures suggest: the sum of a series is the limit of its staircase of partial sums, when that limit exists. So a series is a sequence in disguise, and the tools of Chapters 2 and 3 apply to it. With them we prove tests that decide whether a series converges without computing its sum: comparison with a series we know, the ratio of one term to the next, and the signs of the terms. We also find how many terms a computer must add to get the sum to a given accuracy. The last two sections show that order matters. Some series give a different sum when we add the same terms in another order, and we find out which series are safe to reorder and to multiply.

## Goals

After this chapter you can:

- compute the sum of a geometric series and of a telescoping series, and prove from the definition that a series converges or diverges;
- prove that the harmonic series diverges, and decide for which $p$ the series $\sum 1/n^p$ converges;
- choose and apply the comparison, limit comparison, condensation, ratio and root tests;
- prove the alternating series test and use its bound to sum a series to a given accuracy;
- explain the difference between absolute and conditional convergence, and rearrange a conditionally convergent series to get another sum;
- multiply two absolutely convergent series by the Cauchy product.

## Prerequisites

You need the limit of a sequence with $\varepsilon$ and $N$ (@def:sequence-limit) and the rules for limits of sums and products (@thm:limit-algebra) from Chapter 2, with the limits $r^n \to 0$ for $|r| < 1$ (@prop:geometric-sequence-limit). From Chapter 3 you need two facts about completeness: a bounded monotone sequence converges (@thm:monotone-convergence), and a sequence converges exactly when it is a Cauchy sequence (@thm:cauchy-criterion). The triangle inequality $|x + y| \le |x| + |y|$ of Chapter 1 (@thm:reals-triangle) appears in many proofs. The functions $\ln$, $\exp$ and $\sin$ appear only in examples, each marked; Chapter 16 defines them.
