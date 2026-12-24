---
title: Summary
---

- An odd prime is a sum of two squares exactly when it is $\equiv 1 \pmod 4$ (@thm:sqs-two-squares-prime). One proof uses Thue's lemma (@thm:sqs-thue) and a square root of $-1$; Zagier's proof uses one involution (@prop:sqs-zagier-involution).
- The Brahmagupta-Fibonacci identity (@prop:sqs-brahmagupta) gives the criterion: $n$ is a sum of two squares exactly when each prime $q \equiv 3 \pmod 4$ divides it to an even power (@thm:sqs-two-squares). The number of representations is $r_2(n) = 4 \sum_{d \mid n} \chi(d)$ (@prop:sqs-r2).
- The Gaussian integers have division with remainder (@prop:sqs-gaussian-division), Euclid's algorithm and unique factorization. Their primes are $1 + i$, the primes $q \equiv 3 \pmod 4$, and the factors $a \pm bi$ of the primes $p \equiv 1 \pmod 4$ (@thm:sqs-gaussian-primes). A gcd of $p$ and $a + i$ writes $p$ as $x^2 + y^2$ fast (@alg:sqs-two-squares).
- Every nonnegative integer is a sum of four squares (@thm:sqs-four-squares), by Euler's identity (@prop:sqs-euler-identity) and descent. The numbers $4^a(8b + 7)$ are not sums of three squares (@prop:sqs-three-squares-obstruction), and all others are (@prop:sqs-three-squares).
- In Waring's problem, $g(2) = 4$, $g(3) = 9$ and $g(4) = 19$, and $g(k)$ is finite for every $k$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $r_2(n)$ | the number of pairs of integers $(x, y)$ with $x^2 + y^2 = n$ | @sec:sqs-two-all |
| $\chi(d)$ | 0 for even $d$, 1 for $d \equiv 1 \pmod 4$ and $-1$ for $d \equiv 3 \pmod 4$ | @sec:sqs-two-all |
| $\mathbb{Z}[i]$ | the ring of the Gaussian integers $a + bi$ | @sec:sqs-gaussian |
| $N(\alpha)$ | the norm $a^2 + b^2$ of a Gaussian integer $a + bi$ | @sec:sqs-gaussian |
| $r_4(n)$ | the number of quadruples of integers whose squares sum to $n$ | @sec:sqs-four |
| $g(k)$ | the least $s$ such that every positive integer is a sum of $s$ powers of exponent $k$ | @sec:sqs-three-waring |
