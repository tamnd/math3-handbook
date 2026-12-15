---
title: Exercises
---

::: exercise exr:npt-first-terms {level=1}
Write the first five terms of each sequence.

(a) $a_n = 3n - 1$ (b) $b_n = n^2 + 1$ (c) $c_n = (-1)^n n$ (d) $d_n = \frac{1}{n + 1}$
:::

::: exercise exr:npt-find-formula {level=1}
Find a formula for the $n$-th term of each sequence.

(a) $4, 8, 12, 16, \dots$ (b) $10, 7, 4, 1, \dots$ (c) $\frac12, \frac23, \frac34, \frac45, \dots$ (d) $-1, 1, -1, 1, \dots$ (e) $2, 5, 10, 17, 26, \dots$
:::

::: exercise exr:npt-step-formula {level=1}
Tom starts with 7 stamps and buys 5 more each month. Write the first five terms of his sequence of stamps, a formula for the $n$-th term, and the term $a_{50}$.
:::

::: exercise exr:npt-is-term {level=1}
(a) Is 150 a term of $a_n = 4n + 2$? Is 152?

(b) Is 72 a term of $b_n = n^2 - n$? Is 80?
:::

::: exercise exr:npt-table {level=1}
Write the differences and the second differences of $3, 4, 7, 12, 19, 28$. Then find a quadratic formula for the sequence.
:::

::: exercise exr:npt-dots-line {level=1}
Draw the dots of $a_n = 10 - 3n$ for $n = 1, \dots, 5$. On which line do they lie? What is its slope?
:::

::: exercise exr:npt-up-down {level=1}
Which sequences are increasing, which are decreasing, and which are neither?

(a) $5 - 2n$ (b) $\frac{1}{n^2}$ (c) $n^2 - 4n$ (d) $\frac{n - 1}{n}$
:::

::: exercise exr:npt-sticks {level=2}
@fig:npt-sticks shows triangles made of matchsticks. The triangles of side 1, 2, 3 and 4 use 3, 9, 18 and 30 sticks. Find a quadratic formula for the number of sticks in the triangle of side $n$. How many sticks does the triangle of side 10 use?
:::

::: figure fig:npt-sticks {fig=s20-npt-sticks width=0.85}
Triangles of side 1, 2, 3 and 4, made of matchsticks. They use 3, 9, 18 and 30 sticks.
:::

::: exercise exr:npt-three {level=2}
A sequence has a quadratic formula, and $a_1 = 2$, $a_2 = 7$, $a_3 = 16$. Find the formula in two ways: by second differences and by a system of three equations. Then compute $a_{10}$.
:::

::: exercise exr:npt-cubes {level=2}
(a) Write the first six cubes $1, 8, 27, \dots$ and their differences, second differences and third differences.

(b) Prove that the differences of $a_n = n^3$ are $3n^2 + 3n + 1$, and that all its third differences are 6.
:::

::: exercise exr:npt-pancake {level=2}
Straight cuts across a round pancake give at most 2, 4, 7 and 11 pieces for 1, 2, 3 and 4 cuts. Suppose that the second differences stay 1. Find a formula for the most pieces with $n$ cuts, and the value for 10 cuts.
:::

::: exercise exr:npt-hundred {level=2}
Find a formula whose first four terms are $1, 4, 9, 16$ and whose fifth term is 100.
:::

::: exercise exr:npt-big-term {level=2}
Is 990 a term of $a_n = n^2 - 3n$? Is 1000? Give the position of each term that you find.
:::

::: exercise exr:npt-towards-two {level=2}
Let $a_n = \frac{2n + 1}{n + 3}$.

(a) Prove that the sequence is increasing.

(b) Prove that $a_n < 2$ for every $n$.

(c) From which position on is $a_n$ within $0.01$ of 2?
:::

::: exercise exr:npt-ratios {level=2}
Use the ratio test. From which position on is each sequence decreasing?

(a) $\frac{n}{3^n}$ (b) $\frac{2^n}{n!}$, with $n! = 1 \cdot 2 \cdots n$
:::

::: exercise exr:npt-no-quadratic {level=2}
Prove that no formula $pn^2 + qn + r$ gives $2^n$ for every $n \ge 1$. Use @prop:npt-quadratic.
:::

::: exercise exr:npt-third {level=3}
Let $(a_n)$ be a sequence whose third differences are all equal to the number $s$. Prove that $a_n = \frac{s}{6}n^3 + pn^2 + qn + r$ for some numbers $p$, $q$ and $r$.
:::

::: exercise exr:npt-hexagons {level=3}
The centred hexagonal numbers $1, 7, 19, 37, \dots$ count dots in hexagons: one dot in the middle, and then rings of 6, 12, 18, ... dots around it. Prove that hexagon $n$ has $3n^2 - 3n + 1$ dots, for every $n$.
:::

::: exercise exr:npt-sums {level=3}
Let $(a_n)$ have constant differences, and let $S_n = a_1 + a_2 + \dots + a_n$ be the sum of its first $n$ terms. Prove that $(S_n)$ has constant second differences. Use this to find a formula for $1 + 2 + \dots + n$.
:::

## Talk about it

1. A puzzle asks for the next term of $2, 4, 6, \dots$ A friend says 10 and gives a rule that fits. Is the friend wrong? What makes an answer to such a puzzle good?
2. Look up the terms $1, 2, 4, 8, 16, 31$ in the On-Line Encyclopedia of Integer Sequences at oeis.org. Which problems lead to this sequence?
3. Project. Make your own pattern of tiles or dots. Count the first five figures, find a formula with differences, and prove the formula with a picture, as the chessboard colours do for the tiles of this chapter.
