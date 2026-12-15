---
title: Summary
---

- No map from a set of $n + 1$ elements to a set of $n$ elements is injective (@thm:pigeonhole). The proof sums the sizes of the fibers by the sum rule. The principle proves that two objects share a box without saying which.
- When $m$ objects go into $n$ boxes, some box holds at least $\lceil m/n \rceil$ of them (@thm:pigeonhole-general), and the bound is sharp. This is the fact that some number is at least the average (@prop:pig-average), for integers.
- The art is the choice of boxes. Remainders give a block with sum divisible by $n$ (@prop:pig-block-sum). Odd parts give a divisor pair among $n + 1$ numbers from $\{1, \dots, 2n\}$ (@prop:divisor-pair). Small squares give two close points (@ex:pig-square-points).
- For each real $\alpha$ and $n \ge 1$ there are $1 \le q \le n$ and $p$ with $\lvert q\alpha - p \rvert \le 1/(n + 1)$ (@thm:dirichlet-approximation). So an irrational number has infinitely many fractions $p/q$ within $1/q^2$ (@cor:pig-dirichlet-infinite), and a rational number has only finitely many.
- Every sequence of $rs + 1$ distinct numbers has an increasing subsequence of length $r + 1$ or a decreasing one of length $s + 1$ (@thm:erdos-szekeres). The proof gives each term a pair of lengths as a label, and blocks of decreasing runs show that $rs$ terms are not enough.
- Patience sorting finds a longest increasing subsequence in time $O(N \log N)$: the number of piles is its length (@alg:patience-sorting, @prop:patience-sorting). A random permutation of $N$ numbers has one of length about $2\sqrt{N}$, while the theorem guarantees only $\sqrt{N}$.
- If infinitely many objects go into finitely many boxes, some box holds infinitely many (@thm:pigeonhole-infinite). Used again and again, this gives every real sequence a monotone subsequence (@prop:pig-infinite-monotone), the pattern of the infinite Ramsey theorem of Chapter 14.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\lceil x \rceil$ | the ceiling of $x$, the least integer at least $x$ | @sec:general-form |
| $\lfloor x \rfloor$ | the floor of $x$, the largest integer at most $x$ | @sec:dirichlet-approximation |
