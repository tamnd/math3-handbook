---
title: Summary
---

- A $q$-analogue is an expression in $q$ that gives a classical number at $q = 1$. The $q$-integer is $[n]_q = 1 + q + \dots + q^{n-1}$, and the $q$-factorial $[n]_q! = [1]_q [2]_q \cdots [n]_q$ is the inversion polynomial of $S_n$.
- The Gaussian binomial coefficient $\binom{n}{k}_q = [n]_q!/([k]_q! \, [n - k]_q!)$ counts the words of $W(n, k)$ by their inversions. So it is a polynomial with nonnegative integer coefficients.
- It satisfies the two $q$-Pascal rules $\binom{n}{k}_q = \binom{n-1}{k-1}_q + q^k \binom{n-1}{k}_q = \binom{n-1}{k}_q + q^{n-k} \binom{n-1}{k-1}_q$, and its coefficients are symmetric and unimodal.
- A word is a path in a box, and its inversions are the cells above the path. So $\binom{n}{k}_q$ counts the partitions in the box $(n - k) \times k$ by their size, and its limit is $1/(q)_k$.
- The $q$-Vandermonde identity cuts a word in two, and the crossing inversions give the power of $q$.
- Over the field $\mathbb{F}_p$, the number of invertible $n \times n$ matrices is $p^{\binom{n}{2}} (p - 1)^n [n]_p!$, and the number of subspaces of dimension $k$ of $\mathbb{F}_p^n$ is $\binom{n}{k}_p$.
- The reduced echelon forms with fixed pivots have $p^{|\lambda|}$ members, for the partition $\lambda$ of the pivots. This splits the subspaces into cells, one for each partition in the box.
- The $q$-binomial theorem: $\prod_{i<n} (1 + q^i x) = \sum_k q^{\binom{k}{2}} \binom{n}{k}_q x^k$. Its limits are Euler's two products, which count the partitions by their number of parts.
- The maximal chains of subspaces of $\mathbb{F}_p^n$ number $[n]_p!$, as the orderings of $[n]$ number $n!$. The $q$-multinomial coefficient counts the chains with given steps.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $[n]_q$ | the $q$-integer $1 + q + \dots + q^{n - 1}$ | @sec:qan-integers |
| $[n]_q!$ | the $q$-factorial $[1]_q [2]_q \cdots [n]_q$ | @sec:qan-integers |
| $\binom{n}{k}_q$ | the Gaussian binomial coefficient | @sec:qan-gaussian-binomial |
| $\binom{n}{k_1, \dots, k_r}_q$ | the $q$-multinomial coefficient | @sec:qan-chains |
