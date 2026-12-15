---
title: Summary
---

- A permutation of a finite set is a bijection from the set to itself (@def:permutation), and a set of $n$ elements has $n!$ of them (@thm:count-permutations). The injections from a $k$-set to an $n$-set, or the arrangements of $k$ out of $n$, number $n^{\underline{k}} = n (n-1) \cdots (n-k+1)$ (@def:falling-factorial, @thm:count-injections).
- A program lists the permutations in lexicographic order: find the last ascent, swap with the last larger entry, reverse the tail (@alg:next-permutation).
- A $k$-subset of an $n$-set is a $k$-combination (@def:combination), and there are $\binom{n}{k} = n^{\underline{k}}/k! = n!/(k!(n-k)!)$ of them (@thm:count-combinations). The proof double counts the pairs (arrangement, set of its letters). Lattice paths to $(m, n)$ number $\binom{m+n}{m}$.
- Selections with repetition are multisets (@def:multiset-selection). Stars and bars count the $k$-multisets on $n$ elements, and the nonnegative solutions of $x_1 + \dots + x_n = k$, as $\binom{n+k-1}{k}$ (@thm:stars-and-bars); the positive solutions number $\binom{k-1}{n-1}$.
- Words with $k_i$ copies of letter $i$ number $\binom{n}{k_1, \dots, k_m} = n!/(k_1! \cdots k_m!)$ (@def:multinomial-coefficient, @thm:multinomial-count), and these numbers are the coefficients of the multinomial theorem.
- The division rule: if a set of $N$ objects falls into classes of equal size $d$, there are $N/d$ classes (@prop:sel-division-rule). So $n$ people sit at a round table in $(n-1)!$ ways. Division fails when the classes differ in size, as for necklaces, and Burnside's lemma repairs it.
- The twelvefold way sorts the counts of $k$ balls into $n$ boxes by three questions. Are the balls different? Are the boxes different? May a box hold any number of balls, at most one, or at least one?

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $n^{\underline{k}}$ | the falling factorial $n (n-1) \cdots (n-k+1)$, with $k$ factors | @sec:arrangements |
| $n!$ | the factorial of $n$, the product of the numbers 1 to $n$, with $0! = 1$ | @sec:arrangements |
| $\binom{n}{k}$ | the binomial coefficient $n$ choose $k$, the number of $k$-subsets of an $n$-set | @sec:selections |
| $\binom{n}{k_1, \dots, k_m}$ | the multinomial coefficient $n!/(k_1! \cdots k_m!)$ | @sec:multinomial-coefficients |
