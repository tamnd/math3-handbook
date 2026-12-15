---
title: "Choosing: combinations"
---

Two clubs have 10 members each. The first club chooses 3 of its members for a committee. The second club chooses a president, a secretary and a treasurer, three different people. Do the two clubs have the same number of choices?

::: figure fig:cmb-opening {fig=s21-cmb-opening width=0.9}
On the left, the $3! = 6$ lists of the three people $A$, $B$ and $C$ as president, secretary and treasurer. On the right, the one committee $\{A, B, C\}$. All six lists give the same committee.
:::

The second club fills three posts in order, so by Chapter 2 it has $10 \cdot 9 \cdot 8 = 720$ choices. The first club does not put its committee in order. Each committee of three people appears in the list of 720 exactly $3! = 6$ times, as @fig:cmb-opening shows. So the first club has only $\frac{720}{6} = 120$ choices. This chapter turns this division into a formula, and uses it to count hands of cards, committees and shares of sweets.

::: note {for=teachers}
The hardest step in a counting problem comes before any formula. @sec:cmb-order starts with a test: write two of the objects that you count with the same members in a different order, and decide whether they are the same object. @sec:cmb-formula defines the combinations and the binomial coefficient $\binom{n}{k}$, and proves its formula in two ways: by division, and by a match with strings of Y and N. @sec:cmb-symmetry proves $\binom{n}{k} = \binom{n}{n - k}$ by a match of each selection with the objects that it leaves out. @sec:cmb-mixed combines combinations with the two principles of Chapter 1. @sec:cmb-stars shares equal objects with stars and bars. Let students apply the test aloud on each exercise before they choose a formula.
:::

## Goals

After this chapter you can:

1. decide whether the order matters in a count, with the test of @sec:cmb-order;
2. compute the number $\binom{n}{k}$ of ways to choose $k$ objects from $n$ objects;
3. prove identities of binomial coefficients by a count;
4. combine choices with the multiplication principle and the addition principle;
5. count the ways to share equal objects among people.

## What you need

From Chapter 1 you need the [[multiplication-principle]], the [[addition-principle]] and the [[school-subset|subsets]] of a set. From Chapter 2 you need the [[k-permutation|permutations]] of $k$ objects from $n$ (@thm:pmn-some), the [[n-factorial|factorial]] and the words with repeated letters (@thm:pmn-repeats).
