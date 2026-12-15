---
title: Summary
---

- A partition of $[n]$ into $k$ blocks splits $[n]$ into $k$ nonempty sets with no order (@def:set-partition). Their number is the Stirling number of the second kind $S(n, k)$ (@def:stirling-second), and $S(n, k) = k \, S(n - 1, k) + S(n - 1, k - 1)$ (@thm:stirling-second-recurrence). The surjections from $[n]$ onto $[k]$ number $k! \, S(n, k)$.
- Powers turn into falling factorials with these numbers: $x^n = \sum_k S(n, k) \, x^{\underline{k}}$ (@prop:powers-by-falling-factorials). With the hockey stick this gives the sums of powers.
- The Bell number $B_n$ counts all partitions of $[n]$, and so all equivalence relations on $[n]$ (@def:bell-number). It satisfies $B_{n+1} = \sum_k \binom{n}{k} B_k$ (@prop:ptn-bell-recurrence), and the Bell triangle computes it with additions only (@prop:ptn-bell-triangle).
- Each permutation of a finite set splits the set into cycles, and its cycle decomposition is unique up to the order of the cycles and their rotations (@def:cycle-decomposition, @thm:cycle-decomposition-unique). The lengths of the cycles form the cycle type, an integer partition of $n$.
- The Stirling number of the first kind $c(n, k)$ counts the permutations of $[n]$ with $k$ cycles (@def:stirling-first). It satisfies $c(n, k) = (n - 1) \, c(n - 1, k) + c(n - 1, k - 1)$ (@thm:stirling-first-recurrence), and the rows add up to $n!$.
- The rising factorial $x^{\overline{n}} = x (x + 1) \cdots (x + n - 1)$ (@def:rising-factorial) expands as $\sum_k c(n, k) \, x^k$ (@prop:ptn-rising-expansion). With signs, the two kinds of Stirling numbers are inverse to each other (@rem:ptn-two-kinds).
- The partitions of $n$ into exactly $k$ parts number $p_k(n)$, with $p_k(n) = p_{k-1}(n - 1) + p_k(n - k)$ (@prop:ptn-parts-recurrence). The conjugate partition $\lambda'$ reflects the Ferrers diagram (@def:conjugate-partition). Conjugation is a bijection that swaps the number of parts with the largest part (@thm:conjugate-partition).
- With $k$ balls and $n$ identical boxes the counts are $S(k, n)$, $\sum_{j \le n} S(k, j)$, $p_n(k)$ and $\sum_{j \le n} p_j(k)$ (@prop:ptn-identical-boxes). These complete the twelvefold way. Divide a count for labelled boxes by $n!$ only when each placement comes from $n!$ functions (@pit:ptn-divide).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $S(n, k)$ | the Stirling number of the second kind, the number of partitions of an n-set into k blocks, as S(n, k) | @sec:set-partitions |
| $B_n$ | the Bell number, the number of partitions of an n-set | @sec:bell-numbers |
| $c(n, k)$ | the number of permutations of [n] with k cycles, as c(n, k) | @sec:permutation-cycles |
| $x^{\overline{n}}$ | the rising factorial, the product of the n factors x, x + 1, up to x + n - 1 | @sec:permutation-cycles |
| $p_k(n)$ | the number of partitions of n into exactly k parts | @sec:partitions-by-parts |
| $\lambda'$ | the conjugate of the partition $\lambda$ | @sec:partitions-by-parts |
