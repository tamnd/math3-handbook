---
title: Summary
---

- For two sets, $\lvert A \cup B \rvert = \lvert A \rvert + \lvert B \rvert - \lvert A \cap B \rvert$ (@prop:ie-two-sets), and three sets need the triple intersection as well (@prop:ie-three-sets). The intersections must be computed with care: the common multiples of 4 and 6 are the multiples of 12.
- The principle of inclusion and exclusion counts the elements with none of $n$ properties as $\sum_J (-1)^{\lvert J \rvert} \lvert A_J \rvert$ (@thm:inclusion-exclusion). The proof counts each element: one with $m \ge 1$ properties adds $(1 - 1)^m = 0$. When $\lvert A_J \rvert$ depends only on $\lvert J \rvert$, the sum has $n + 1$ terms (@cor:ie-symmetric).
- The derangements of $[n]$, the permutations with no fixed point (@def:derangement), number $D_n = n! \sum_{k=0}^{n} (-1)^k / k!$ (@thm:derangement-count), and $D_n = n D_{n-1} + (-1)^n$. Exactly $\binom{n}{k} D_{n-k}$ permutations have $k$ fixed points. In the Link to N1, $D_n / n!$ tends to $1/e$.
- The surjections from an $n$-set onto a $k$-set number $\operatorname{Sur}(n, k) = \sum_j (-1)^j \binom{k}{j} (k-j)^n$ (@def:surjection-count, @thm:surjection-count), and $\operatorname{Sur}(n, k) = k! \, S(n, k)$, where $S(n, k)$ counts the partitions into $k$ nonempty blocks (@prop:ie-stirling-formula).
- Euler's totient $\varphi(n)$ counts the $m \in [n]$ with $\gcd(m, n) = 1$ (@def:euler-totient), and $\varphi(n) = n \prod_{p \mid n} (1 - 1/p)$ over the primes of $n$ (@thm:totient-formula). A sieve computes $\varphi(m)$ for all $m \le n$ at once (@alg:totient-sieve).
- If the alternating sum stops after the term $(-1)^t S_t$, it is an upper bound for an even $t$ and a lower bound for an odd $t$ (@thm:bonferroni). The case $t = 1$ is the union bound.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $D_n$ | the number of derangements of $[n]$ | @sec:derangements |
| $\operatorname{Sur}(n, k)$ | the number of surjections from an $n$-set onto a $k$-set | @sec:surjections |
| $\varphi(n)$ | Euler's totient, the number of $m \in [n]$ with $\gcd(m, n) = 1$ | @sec:euler-totient |
