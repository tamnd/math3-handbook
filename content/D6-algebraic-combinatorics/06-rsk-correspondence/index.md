---
title: "The RSK correspondence"
---

A permutation of $n$ letters and a pair of standard tableaux of the same shape with $n$ cells look like different things. There are $n!$ permutations, and Chapter 1 proved with the up and down operators that there are also $n!$ pairs (@cor:ptab-sum-squares). This chapter gives a bijection between them. It puts the letters of the permutation one after another into a tableau by a simple rule, and a second tableau records where the tableau grows. The same rule works for words and for matrices with entries in $\mathbb{N}$. Then the bijection proves the Cauchy identity with no algebra, and its tableaux measure the longest increasing subsequences of the word. @fig:rskc-pairs shows the six permutations of three letters with their pairs.

::: figure fig:rskc-pairs {fig=d6-rskc-pairs width=0.97}
The six permutations $w$ of $1, 2, 3$, each with its pair of standard tableaux $P$ and $Q$. The six pairs are different, and together they are all pairs of standard tableaux of the same shape with three cells. The pair has $P = Q$ exactly for the four permutations $123$, $132$, $213$ and $321$, which are the involutions.
:::

## Goals

After this chapter you can:

- insert a letter into a semistandard tableau, undo the insertion, and compute the pair $(P(w), Q(w))$ of a word;
- pass between a matrix with entries in $\mathbb{N}$, its two-line array and its pair of tableaux, and prove the Cauchy identity and the dual Cauchy identity by these bijections;
- compute the pair of a permutation with a growth diagram, and prove that the inverse permutation exchanges $P$ and $Q$;
- read off the longest increasing and decreasing subsequences of a word, and their unions, from the shape of $P(w)$;
- count the permutations with no long increasing subsequence by a determinant of Bessel functions.

## Prerequisites

From Chapter 1 you need [[young-lattice|Young's lattice]] (@def:ptab-young-lattice, @prop:ptab-chains), [[horizontal-strip|horizontal strips]] (@def:ptab-skew-diagram, @lem:ptab-strips) and the count of involutions by tableaux (@thm:ptab-involutions). From Chapter 2 you need the exponential specialization (@def:symf-ex, @prop:symf-exponential). From Chapter 4 you need [[schur-function|Schur functions]] (@def:schf-schur), the Cauchy identity (@thm:schf-cauchy), the dual Cauchy identity (@eq:schf-dual-cauchy) and the formula of Jacobi and Trudi (@thm:schf-jacobi-trudi). From Chapter 5 you need the descents of a standard tableau (@def:qsym-tableau-descent) and the expansion of a Schur function into fundamental quasisymmetric functions (@thm:qsym-schur). From D2 you need [[semistandard-tableau|semistandard tableaux]] (@def:lgv-semistandard-tableau), [[descent-of-permutation|descent sets]] and the major index (@def:pst-descent, @def:pst-major-index). From D1 you need the theorem of Erdős and Szekeres (@thm:erdos-szekeres) and patience sorting (@alg:patience-sorting). From A8 you need [[standard-young-tableau|standard Young tableaux]] (@def:ytab-standard) and the hook length formula (@thm:ytab-hook-length). From A2 you need the formula of Cauchy and Binet (@cor:wedge-cauchy-binet).
