---
title: Summary
---

- For $\sigma > 1$ the logarithm of $L(s, \chi)$ is the sum of $\frac{\chi(p)^k}{k p^{ks}}$, and the terms with $k \ge 2$ add to at most $\frac12$ (@lem:anpr-log-l).
- If $L(1, \chi) \ne 0$ for all $\chi \ne \chi_0$ modulo $q$, then each class prime to $q$ contains infinitely many primes (@prop:anpr-reduction).
- The product of all $L(s, \chi)$ is at least 1 for $s > 1$, so $L(1, \chi) \ne 0$ for complex $\chi$ (@prop:anpr-complex).
- For real $\chi$ the numbers $r(n) = \sum_{d \mid n} \chi(d)$ are $\ge 0$, and $\ge 1$ at squares (@lem:anpr-positive). This gives $L(1, \chi) \ge \frac{c}{\sqrt q \log q}$ with an effective $c$ (@thm:anpr-lower-bound), and so $L(1, \chi) \ne 0$ always (@thm:anpr-nonvanishing).
- The sum of $\frac{\log p}{p}$ over a class is $\frac{\log x}{\varphi(q)} + O_q(1)$ (@thm:anpr-dirichlet), and the sum of $\frac1p$ has a constant $B(q, a)$ (@cor:anpr-mertens).
- $L(1 + it, \chi) \ne 0$ (@thm:anpr-line), and so all classes prime to $q$ have the same share of the primes in the limit (@thm:anpr-prime-number).
- The squares of primes are only in classes of squares, with the size $\frac{\sqrt x}{\log x}$ (@prop:anpr-squares). This is the source of Chebyshev's bias.
- There are primes with any given Legendre symbols (@prop:anpr-prescribed-symbols), and a number that is a square modulo almost all primes is a square (@cor:anpr-squares).
- A sieve counts the classes and finds all changes of the leader (@alg:anpr-class-count, @alg:anpr-race).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\pi(x; q, a)$, $\theta(x; q, a)$, $\psi(x; q, a)$ | the counting functions of the primes in the class a modulo q | @sec:anpr-opening |
| $r(n)$ | the sum of a real character over the divisors of n | @sec:anpr-real |
| $B(q, a)$ | the constant in the sum of 1/p over a class | @sec:anpr-dirichlet |
| $\Pi(x; q, a)$ | the prime powers in a class, with the weights 1/k | @sec:anpr-races |
| $N_q(a)$ | the number of square roots of a modulo q | @sec:anpr-races |
