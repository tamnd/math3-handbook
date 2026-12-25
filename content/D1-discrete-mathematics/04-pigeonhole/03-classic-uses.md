---
title: Classic uses
---

This section collects four classic uses of the principle. Each one shows a different choice of boxes: remainders of partial sums, sums of subsets, odd parts of numbers, and small squares.

## Sums divisible by $n$

::: proposition prop:pig-block-sum (A block with sum divisible by n)
Let $a_1, \dots, a_n$ be integers. Then there are indices $0 \le i < j \le n$ such that the block sum $a_{i+1} + a_{i+2} + \dots + a_j$ is divisible by $n$.
:::

::: proof
Let $s_0 = 0$ and $s_k = a_1 + \dots + a_k$ for $1 \le k \le n$. These are $n + 1$ integers, and there are $n$ remainders on division by $n$. By @ex:pig-remainders two of them, $s_i$ and $s_j$ with $i < j$, have a difference divisible by $n$. The difference is $s_j - s_i = a_{i+1} + \dots + a_j$.
:::

::: lean prop:pig-block-sum
:::

For $3, 5, 1, 4, 2$ and $n = 5$ the partial sums are $0, 3, 8, 9, 13, 15$, with remainders $0, 3, 3, 4, 3, 0$. The pair $s_1, s_2$ gives the block $a_2 = 5$, and the pair $s_0, s_5$ gives the whole sum 15. The proof does not choose the boxes for the numbers $a_k$ themselves, which could all have the remainder 1. It chooses them for the partial sums, and this is the idea.

::: example ex:pig-equal-sums (Two subsets with equal sums)
Choose 10 different numbers from $\{1, 2, \dots, 100\}$. Then two disjoint nonempty subsets of the chosen numbers have the same sum. The objects are the $2^{10} - 1 = 1023$ nonempty subsets of the 10 numbers. The sum of such a subset is at least 1 and at most $91 + 92 + \dots + 100 = 955$, so there are at most 955 boxes. Two different subsets $S$ and $T$ have the same sum. Remove their common elements: $S \setminus T$ and $T \setminus S$ are disjoint and still have equal sums. They are not both empty, since $S \ne T$, and a set of positive numbers with the same sum as a nonempty set is not empty. So both are nonempty.
:::

## A divisor among $n + 1$ numbers

P. Erdős liked to ask young students the following question, and the answer is a model of a well chosen set of boxes [@aigner2018].

::: proposition prop:divisor-pair (A divisor pair)
Among any $n + 1$ numbers from $\{1, 2, \dots, 2n\}$, one divides another.
:::

::: proof
Each positive integer $x$ can be written in exactly one way as $x = m \cdot 2^k$ with $m$ odd and $k \ge 0$: divide by 2 until the result is odd. Call $m$ the odd part of $x$. For $x \le 2n$ the odd part is one of the $n$ odd numbers $1, 3, \dots, 2n - 1$. These are the boxes. Among $n + 1$ numbers, two have the same odd part $m$, say $x = m 2^k$ and $y = m 2^l$ with $k < l$. Then $y = 2^{l - k} x$, so $x$ divides $y$.
:::

::: lean prop:divisor-pair
:::

@fig:divisor-chains shows the ten boxes for $n = 10$. Inside a box the numbers form a chain, in which each number divides the next, so any two numbers of one box form a divisor pair. The bound is sharp. The $n$ numbers $n + 1, n + 2, \dots, 2n$ contain no divisor pair, since $2x > 2n$ for each of them, so no one of them divides a larger one. They lie in $n$ different boxes, one in each.

::: figure fig:divisor-chains {fig=d1-divisor-chains width=0.95}
The numbers from 1 to 20, sorted by their odd part $m$. Column $m$ holds $m, 2m, 4m, \dots$ up to 20, and each number divides all numbers above it. Eleven numbers from 1 to 20 put two in one column.
:::

The `examples/D1/lis` package has a function `DivisorPair` that finds the pair by this proof, with one pass over the numbers and a table of odd parts. Its test checks it on 2000 random sets.

## Points in a square

F1 Chapter 10 cut a square of side 2 into four squares of side 1 and found, among five points, two at distance at most $\sqrt{2}$. The same cut works with more pieces.

::: example ex:pig-square-points (Points in a square)
Put $n^2 + 1$ points into a square of side 1. Then two of them are at distance at most $\sqrt{2}/n$. Cut the square into $n^2$ small squares of side $1/n$, by $n - 1$ vertical and $n - 1$ horizontal lines. A point on a cutting line lies in two or four small squares; put it into any one of them. Then $n^2 + 1$ points in $n^2$ small squares put two points in one small square. Two points of a square of side $1/n$ are at distance at most its diagonal, $\sqrt{2}/n$.
:::

@fig:square-points shows the case $n = 3$. The bound $\sqrt{2}/n$ is not the best possible for every $n$, but it has the right order: $n^2$ points at the centres of the small squares are at distance at least $1/n$ from each other.

::: figure fig:square-points {fig=d1-square-points width=0.5}
Ten points in a unit square cut into nine squares of side $1/3$. Two of the points share the shaded square, so their distance is at most $\sqrt{2}/3 \approx 0.47$.
:::

::: check chk:pig-classic
1. Find a block with sum divisible by 4 in $1, 1, 1, 1$, and in $2, 3, 2, 3$.
2. Give 10 numbers from $\{1, \dots, 20\}$ with no divisor pair, other than $11, 12, \dots, 20$.
3. How many points in a square of side 1 force two at distance at most $0.15$, by @ex:pig-square-points?
:::
