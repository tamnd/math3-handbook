---
title: "The same step: arithmetic sequences"
---

A theatre has 30 rows of seats. Row 1, at the front, has 20 seats, and each row has 2 seats more than the row in front of it. How many seats does row 30 have? Is there a row with exactly 50 seats? Is there a row with 51 seats?

::: figure fig:ari-opening {fig=s20-ari-opening width=1}
The first five rows of the theatre, seen from above. Each row has one seat more on each side than the row in front of it, so the rows have 20, 22, 24, 26 and 28 seats.
:::

You could count up row by row: 20, 22, 24, and so on, 29 times. But a shorter way exists. To go from row 1 to row 30 we take 29 steps, and each step adds 2 seats. So row 30 has $20 + 29 \cdot 2 = 78$ seats. In this chapter we study sequences like this one, where each term is the term before plus the same number. They are the simplest sequences after the constant ones, and they are everywhere: in seats, stairs, calendars, fences and savings with simple interest.

::: note {for=teachers}
@sec:ari-same-step defines an arithmetic sequence by its step rule, tests it with the sequence of differences, and warns that a few equal differences do not prove anything. @sec:ari-nth-term proves the formula $a_n = a_1 + (n - 1)d$ and uses it to find terms, to test numbers, and to count the terms of a list. The count $\frac{q - p}{d} + 1$ is the main place where students lose one. @sec:ari-graphs proves that a sequence is arithmetic exactly when $a_n = pn + q$, so its dots lie on a line with slope $d$. @sec:ari-middle proves that each term is the mean of its neighbours, and that $a_m + a_n = a_p + a_q$ when $m + n = p + q$. This last fact prepares the sums of Chapter 3. @sec:ari-uses applies the ideas to cups, simple interest, calendars and remainders. Every statement has a proof, and the proofs use only the algebra of S14 and S15.
:::

## Goals

After this chapter you can:

1. decide whether a sequence is arithmetic, and find its common difference;
2. find any term of an arithmetic sequence from its first term and its common difference, or from two of its terms;
3. decide whether a number is a term, and count the terms of a list such as $13, 17, 21, \dots, 405$ without the error of one;
4. describe an arithmetic sequence as a linear function of $n$, and read $d$ as the slope of its graph;
5. use the fact that each term is the mean of its neighbours, and insert numbers between two numbers to make an arithmetic sequence;
6. model stacks, stairs, calendars and simple interest with arithmetic sequences.

## What you need

From Chapter 1 you need [[number-sequence|sequences]], their [[sequence-term|terms]] $a_1, a_2, a_3, \dots$, the formula for the [[nth-term]], and the [[difference-sequence|sequence of differences]]. From S8 you need the [[step-rule|step rule]] and the [[general-rule|general rule]] of a pattern, and the [[mean]] of two numbers. From S14 you need the [[linear-function|linear function]] $f(x) = mx + b$ and the [[slope-of-line|slope]] of a line. From S9 you need [[simple-interest|simple interest]]. From S15 you need to solve linear and quadratic equations.
