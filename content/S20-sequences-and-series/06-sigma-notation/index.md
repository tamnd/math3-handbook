---
title: "Sigma notation"
---

Tom wants to write down the sum of the first 20 square numbers, $1 + 4 + 9 + 16 + \dots + 400$. If he writes all the terms, the sum fills two lines. If he writes only a few of them and three dots, the reader must guess the rule. Mathematicians write this sum in one short line, as $\sum_{k=1}^{20} k^2$. The line gives every term, and it is exact. What do its parts mean, and how do we compute with it?

::: figure fig:sig-opening {fig=s20-sig-opening width=0.9}
The squares $1, 4, 9, \dots, 400$ as 20 bars. The bar at the position $k$ has the height $k^2$. The sign $\sum_{k=1}^{20} k^2$ says in one line: add the heights of all 20 bars.
:::

In @fig:sig-opening each bar is one term, and the sign $\sum$ adds them all. In this chapter we learn to read and write sums with this sign. We count the terms of a sum, we change the letter that counts, and we prove rules that let us compute a long sum from a few short ones. At the end we meet sums in which almost all the terms cancel.

::: note {for=teachers}
@sec:sig-symbol introduces the sign $\sum$ and the index of summation, and practises the change between a sum with three dots and a sum with the sign. @sec:sig-counting counts the terms, defines the empty sum and shows how to shift and reverse the index. @sec:sig-rules proves the rules for a constant, a factor, a sum of two sums and a split range, and warns that a sum of products is not a product of sums. @sec:sig-known collects the sums of Chapters 3 to 5 in the new notation and combines them with the rules. @sec:sig-telescoping proves that a sum of differences telescopes, and shows that sums and differences undo each other. The usual errors are a wrong count of terms after a shift and an index letter that stays outside the sum. Ask students to write out the first two terms and the last term of every sum before they compute.
:::

## Goals

After this chapter you can:

1. read a sum written with the sign $\sum$, and write a sum with three dots in this form;
2. count the terms of a sum, and change its index of summation by a shift or a reversal;
3. use the rules for constants, factors, sums and split ranges to compute sums from known ones;
4. find a telescoping sum and compute it by cancelling its terms.

## What you need

From Chapter 1 you need a [[number-sequence|sequence]], its [[sequence-term|terms]], the formula for the [[nth-term]] and the [[difference-sequence|sequence of differences]]. From Chapter 2 you need an [[arithmetic-sequence]] and the count of its terms in @prop:ari-count. From Chapter 3 you need the [[sum-of-first-terms|sum of the first n terms]], the [[arithmetic-series|arithmetic series]] and the formulas of @prop:gau-first-n and @prop:gau-odd. From S18 you need the sum of powers in @prop:cmpd-sum.
