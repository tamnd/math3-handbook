---
title: Sequences of real numbers
---

A sequence of real numbers is a function from the positive integers to $\mathbb{R}$ (F1, Chapter 5). We write $a_n$ for its value at $n$, call $a_n$ the $n$-th term and $n$ its index, and write the whole sequence as $(a_n)$ or $(a_n)_{n \ge 1}$. Sometimes the index starts at 0, as in $(r^n)_{n \ge 0}$; nothing in this chapter depends on where it starts.

## Three ways to give a sequence

A sequence can be given by a formula for its $n$-th term, by a rule that makes each term from the ones before it, or by a description.

::: example ex:seq-first-terms (First terms)
1. The formula $a_n = (n + 1)/n$ gives $2, \tfrac32, \tfrac43, \tfrac54, \dots$.
2. The formula $b_n = (-1)^n$ gives $-1, 1, -1, 1, \dots$. The sequence has infinitely many terms but only two values.
3. The rule $c_1 = 1$, $c_{n+1} = \tfrac12 (c_n + 2/c_n)$ gives $1, \tfrac32, \tfrac{17}{12}, \tfrac{577}{408}, \dots$. These are Heron's approximations to $\sqrt{2}$, which Chapter 3 studies: $\tfrac{577}{408} = 1.4142156\dots$ is already correct to five decimals.
4. The description "$d_n$ is $\sqrt{2}$ cut off after $n$ decimals" gives $1.4, 1.41, 1.414, 1.4142, \dots$. We know each term, but no formula in $n$.
:::

A rule of the third kind is a recursion, and F1, Chapter 7 shows that it defines exactly one sequence. A recursion can be easy to state and hard to solve: Exercise @exr:seq-golden-ratio and the last exercise of the chapter are of this kind.

## Two pictures

@fig:seq-sequence-plot draws the sequence $a_n = 1 + (-1)^{n+1}/n$ in two ways. On the number line you see where the terms are, and that they crowd round 1. In the plot of the points $(n, a_n)$ you also see in which order they come. Most figures of this chapter are plots of the second kind.

::: pitfall pit:seq-not-a-set
A sequence is not the set of its values. The sequence $(-1)^n$ has the set of values $\{-1, 1\}$, and so has the sequence $-1, 1, 1, 1, \dots$; they are different sequences, and only the second one settles down. A sequence keeps the order of its terms and may repeat them.
:::

## Tails

Whether a sequence settles down depends only on its late terms. For an index $N$, the **tail** of $(a_n)$ from $N$ is the sequence $a_N, a_{N+1}, a_{N+2}, \dots$. If two sequences agree from some index on, they have the same tails from there. The next section defines limits so that they depend only on tails. Then you may change, add or delete finitely many terms of a sequence without changing its limit (@rem:seq-tails).

::: check chk:seq-sequences
1. Write the first five terms of $a_n = (-1)^n n/(n + 1)$.
2. Let $c_1 = 2$ and $c_{n+1} = c_n^2 - 2 c_n + 2$. Find $c_2$, $c_3$ and $c_{10}$.
3. Give two different sequences with the same set of values $\{0, 1\}$.
:::
