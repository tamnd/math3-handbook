---
title: "Sums of squares and cubes"
---

At a market, Kenji sees a pyramid of oranges. The top layer has one orange. The layer under it is a square of 2 by 2 oranges, the next a square of 3 by 3, and the bottom layer is a square of 10 by 10. How many oranges are in the pyramid? Kenji can add $1 + 4 + 9 + \dots + 100$ layer by layer. But a seller with a pyramid of 30 layers wants a faster way, and so do we.

::: figure fig:sqc-opening {fig=s20-sqc-opening width=0.7}
A pyramid of oranges with 10 layers, seen from the side. The layer number $k$ from the top is a square of $k$ by $k$ oranges, so it holds $k^2$ oranges. The counts of the layers are 1, 4, 9, and so on up to 100.
:::

In Chapter 3 we found the sum $1 + 2 + \dots + n$, and in Chapter 6 we wrote such sums with the sign $\sum$. In this chapter we find the sum of the first $n$ squares, $\sum_{k=1}^{n} k^2$, and the sum of the first $n$ cubes, $\sum_{k=1}^{n} k^3$. We guess the formulas from tables and pictures, and then we prove them in several ways: by induction, by a telescoping sum, and by pictures that count the same thing twice. At the end we count piles of balls with a triangle as the base.

::: note {for=teachers}
@sec:sqc-squares-guess finds the formula for $\sum k^2$ from a table of ratios and from the table of differences, and repeats that a table is not a proof. @sec:sqc-squares-proof defines the square pyramidal numbers and proves the formula twice, by induction and with three turned triangles of numbers. @sec:sqc-telescoping derives the formula from the telescoping sum of $(k + 1)^3 - k^3$, and compares the sum with the volume of a pyramid. @sec:sqc-cubes proves that the sum of the first $n$ cubes is the square of the triangle number $T_n$, with rows of odd numbers, by induction and with a square cut into L-shapes. @sec:sqc-mixed combines the formulas with the rules of Chapter 6 and counts tetrahedral numbers. The usual errors are to take a few rows of a table as a proof and to use the cube rule for other numbers. Let students check each formula for $n = 1, 2, 3$ before they use it.
:::

## Goals

After this chapter you can:

1. compute $\sum_{k=1}^{n} k^2$ and $\sum_{k=1}^{n} k^3$ from their formulas, for a full range and for a part of a range;
2. prove these formulas by induction, by a telescoping sum and with pictures;
3. combine them with the rules for sums to compute sums of quadratic and cubic terms;
4. count balls in piles with a square base and with a triangle base.

## What you need

From S8 you need the [[square-number|square numbers]] and the [[triangle-number|triangle numbers]]. From S15 you need the [[square-of-sum|square of a sum]] and the [[cube-of-sum|cube of a sum]], $(k + 1)^3 = k^3 + 3k^2 + 3k + 1$. From Chapter 1 you need the [[difference-sequence|sequence of differences]] and the [[second-differences|second differences]]. From Chapter 3 you need $T_n = \frac{n(n + 1)}{2}$ from @prop:gau-first-n and the sum of the odd numbers from @prop:gau-odd. From Chapter 6 you need [[sigma-notation]], the sum rules of @sec:sig-rules and the [[telescoping-sum|telescoping sums]] of @thm:sig-telescope. From Chapter 8 you need [[mathematical-induction|proof by induction]].
