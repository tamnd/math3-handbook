---
title: "Link: other sieves"
---

This section is for readers of T9. No later chapter needs it.

## The sieves of Brun and Selberg {#sec:anls-t9-link link=T9}

The sieve of @thm:anls-sieve needs an interval, because $S(\alpha)$ is a sum over an interval of integers. The sieves of T9 start from the inclusion and exclusion of divisors, and they work for every sequence with known counts in the classes 0 modulo $d$: for example $n^2 + 1$, or $p + 2$ for primes $p$.

Brun's sieve cuts the inclusion and exclusion after a fixed number of prime factors. Its first form gave the convergence of the sum of $\frac1p$ over the twin primes. Selberg's sieve replaces $\sum_{d \mid n} \mu(d)$ by a square $\big(\sum_{d \mid n} \lambda_d\big)^2$ with $\lambda_1 = 1$ and $\lambda_d = 0$ for $d > Q$, and it chooses the real numbers $\lambda_d$ so that the sum over $n$ is least. The minimum has the main term $\frac NL$, with the same $L$ as in @eq:anls-sieve. This is no accident. The large sieve and Selberg's sieve are dual to each other in the sense of @lem:anls-duality.

Both sieves lose a factor 2 for the primes, and no sieve of this kind can do better without other information. T9 explains this limit, which is called the parity problem.
