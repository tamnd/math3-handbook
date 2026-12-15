---
title: Inclusion and exclusion
---

A class has 30 students. Of them, 18 take French and 15 take German. How many take neither language? The sum $18 + 15 = 33$ is more than the whole class, so it must count some students twice: the students who take both. If 8 students take both, then $33 - 8 = 25$ students take at least one language, and $30 - 25 = 5$ take neither.

::: figure fig:ie-venn-two {fig=d1-venn-two width=0.75}
The class of 30 as a rectangle, with the sets $F$ (French) and $G$ (German) as circles. The sum $\lvert F \rvert + \lvert G \rvert = 18 + 15$ counts the 8 students in the middle twice, once in each circle.
:::

@fig:ie-venn-two shows the count. First we include each set, then we exclude what we counted twice. With three or more sets the same idea goes on: include, exclude, include again, with signs that alternate. This chapter makes the idea into one principle, proves it by a short count, and uses it to answer four classic questions. How many ways can $n$ hats go back to $n$ owners so that nobody gets their own hat? How many functions from an $n$-set onto a $k$-set are there? How many numbers up to $n$ have no common factor with $n$? And how good is the answer when we stop the alternating sum early?

## Goals

After this chapter you can:

- count the elements of a union of two or three sets, and of the part of a set outside them;
- state the principle of inclusion and exclusion for $n$ sets and prove it by counting how often each element is counted;
- count derangements, and see why their proportion among all permutations is close to $1/e$;
- count the surjections from an $n$-set onto a $k$-set, and so find a formula for the Stirling numbers of the second kind;
- prove the product formula for Euler's phi function, and compute its values up to $n$ with a sieve;
- bound a count from above and from below with the first terms of the alternating sum.

## Prerequisites

You need Chapters 1 and 2: the [[sum-rule|sum rule]], [[double-counting|double counting]], the count $n^k$ of functions, the count $n!$ of [[permutation|permutations]] and the [[combination|$k$-subsets]] of an $n$-set. From F1 you need [[union|unions]], [[intersection|intersections]] and [[complement|complements]] of sets, [[surjective]] functions, and the [[binomial-coefficient|binomial coefficients]] and the binomial theorem of F1 Chapter 7. You also need the [[greatest-common-divisor|greatest common divisor]] of F1 Chapter 8, and the [[prime|primes]] and [[euler-phi|Euler's phi function]] of F1 Chapter 9. Section 3 ends with a Link section to N1 that uses the number $e$; the rest of the chapter does not need it.
