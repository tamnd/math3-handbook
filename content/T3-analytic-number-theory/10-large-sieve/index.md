---
title: The large sieve
---

Take a sum with 100 terms, $S(\alpha) = \sum_{n \le 100} a_n \, e(n\alpha)$, where $e(x) = e^{2\pi i x}$. @fig:anls-opening shows its absolute value for $a_n = \Lambda(n)$. The peaks stand at fractions with small denominators, and we marked the 32 points $\frac aq$ with $q \le 10$ and $\gcd(a, q) = 1$.

::: figure fig:anls-opening {fig=t3-anls-opening width=0.98}
The absolute value of $\sum_{n \le 100} \Lambda(n) e(n\alpha)$ for $0 \le \alpha \le 1$. The dots mark the 32 fractions with denominators up to 10. The number at a peak is its fraction.
:::

At one point a sum with $N$ terms can be as large as the trivial bound permits. This chapter asks how large the sum can be at many points together. The answer is a single inequality of two lines, and it knows nothing about primes. The coefficients $a_n$ are arbitrary, and only the distance between the points enters.

The inequality has many uses. It bounds the number of primes in a short interval and the number of twin primes. It controls all characters to all moduli $q \le Q$ at the same time. It gives the mean square of $\zeta(\frac12 + it)$, and it shows that a prime with a large least quadratic nonresidue is an exception.

## Goals

After this chapter you can:

- prove the large sieve inequality with the constant $N + \frac1\delta$, and move a bound from a matrix to its transpose;
- turn the inequality into a sieve, and bound the primes in an interval and the twin primes;
- state and prove the inequality for characters, and its bilinear form with a maximum;
- find the mean square of a Dirichlet polynomial and of $\zeta(\frac12 + it)$;
- compute the best constant for given points, and compare it with the theorem.

## Prerequisites

From Chapter 1 we use the theorem on mean values (@thm:ands-mean-value) and Mertens' second formula (@thm:ands-mertens), from Chapter 2 a finite sum for $\zeta(s)$ (@lem:anzf-approximation), and from Chapter 4 characters and Gauss sums (@thm:anch-orthogonality and @thm:anch-gauss-sum). Section 10.3 needs the largest value of a quadratic form (@prop:rayleigh-quotient-extremum) and the series for the cotangent (@prop:ent-cotangent). Section 10.4 needs the Chinese remainder theorem (@thm:zn-crt-map).

As before, $\lVert x \rVert$ is the distance from the real number $x$ to the nearest integer. A sum $\sum^*_{a \bmod q}$ runs over the classes modulo $q$ that are coprime to $q$, and $\sum^*_{\chi \bmod q}$ runs over the primitive characters modulo $q$.
