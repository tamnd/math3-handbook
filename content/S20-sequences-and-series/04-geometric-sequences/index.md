---
title: "The same factor: geometric sequences"
---

A ball falls from a height of 2 m. After each bounce it rises to $\frac34$ of the height it fell from. How high does it rise after the 10th bounce? After which bounce does it rise less than 1 cm? Does it ever stop bouncing?

::: figure fig:gsq-opening {fig=s20-gsq-opening width=0.8}
The ball of the opening question. It falls from 2 m and then rises to 1.5 m, 1.125 m, 0.84 m and 0.63 m. Each height is $\frac34$ of the height before it.
:::

The heights are $2, 1.5, 1.125, 0.84375, \dots$ metres. Their differences are not equal, so they do not form an arithmetic sequence. But each height is the one before times the same number $\frac34$. After 10 bounces the ball rises to $2 \cdot \left(\frac34\right)^{10} \approx 0.113$ m. In this chapter we study sequences in which each term is the term before times the same factor. They describe bounces, paper sizes, musical notes and savings.

::: note {for=teachers}
S18 met growth by a fixed factor, with positive values. This chapter makes the idea a sequence, with any first term and any ratio except 0. The main tools are $a_n = a_1 r^{n-1}$, logarithms for the first term past a level, and the inequality of Bernoulli for the size of $r^n$. The fact that $r^n$ gets close to 0 for $|r| < 1$ returns in Chapters 10 and 11. Sums of geometric sequences wait for Chapter 5.
:::

## Goals

After this chapter you can:

1. decide whether a sequence is geometric, and find its common ratio;
2. find any term of a geometric sequence from its first term and its ratio, or from two of its terms;
3. decide whether a number is a term, and use logarithms to find the first term above or below a level;
4. describe how the terms behave for each kind of ratio: positive or negative, larger or smaller than 1 in size;
5. use the fact that the square of each term is the product of its neighbours, and insert geometric means between two numbers;
6. model paper sizes, musical scales, bounces and compound interest with geometric sequences.

## What you need

From Chapter 1 you need [[number-sequence|sequences]], their [[sequence-term|terms]] $a_1, a_2, a_3, \dots$, the [[nth-term|formula for the n-th term]], and [[increasing-sequence|increasing]] and [[decreasing-sequence|decreasing]] sequences. From Chapter 2 you need the [[arithmetic-sequence|arithmetic sequence]] and its [[common-difference|common difference]]. From S18 you need the [[growth-factor|growth factor]], [[exponential-growth|exponential growth]] and [[exponential-decay|decay]], the inequality of Bernoulli (@prop:dbl-bernoulli) and the [[logarithm]]. From S17 you need the [[geometric-mean|geometric mean]], and from S15 the fact that the mean of two positive numbers is at least their geometric mean (@prop:mm-mean).
