---
title: Summary
---

1. At the start of the chapter, a club of 10 could choose a committee of 3 in 120 ways, and three officers in 720 ways. Each committee gives $3! = 6$ lists of officers.
2. Before you count, write two objects with the same members in a different order. If they are the same object, the order does not matter.
3. A combination of $k$ objects from a set of $n$ objects is a subset with $k$ elements. There are $\binom{n}{k} = \frac{n!}{k! \, (n - k)!}$ of them (@thm:cmb-formula). There are $\binom{52}{5} = 2\,598\,960$ hands of 5 cards.
4. The subsets of $k$ elements match the strings of $k$ letters Y and $n - k$ letters N. A string of $n$ letters with $k$ letters Y is fixed by the places of the Y.
5. To choose $k$ objects is to leave out $n - k$ objects, so $\binom{n}{k} = \binom{n}{n - k}$ (@thm:cmb-symmetry). Also $\binom{n}{0} + \dots + \binom{n}{n} = 2^n$ (@cor:cmb-sum).
6. Combine the choices with the multiplication principle and the addition principle. Count the same set in two ways to prove an identity, as in @prop:cmb-chair.
7. Stars and bars: $n$ equal objects go to $k$ people in $\binom{n + k - 1}{k - 1}$ ways (@thm:cmb-stars), and in $\binom{n - 1}{k - 1}$ ways if each person gets at least one (@cor:cmb-stars-positive).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\binom{n}{k}$ | the binomial coefficient "$n$ choose $k$", the number of subsets of $k$ elements of a set of $n$ elements | @sec:cmb-formula |
