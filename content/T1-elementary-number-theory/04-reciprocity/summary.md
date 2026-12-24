---
title: Summary
---

- For distinct odd primes $p$ and $q$, $\left(\frac{p}{q}\right) \left(\frac{q}{p}\right) = (-1)^{\frac{p-1}{2} \cdot \frac{q-1}{2}}$ (@thm:rcp-reciprocity). The two symbols agree unless $p \equiv q \equiv 3 \pmod 4$. With the supplements for $-1$ and 2, the law computes every Legendre symbol, and whether $a$ is a square modulo $p$ depends only on $p$ modulo $4|a|$.
- Eisenstein's lemma writes $\left(\frac{a}{p}\right)$ for odd $a$ as $(-1)^T$ with $T = \sum_k \lfloor ka/p \rfloor$ (@thm:rcp-eisenstein). The two sums for $p$ and $q$ count the lattice points below and above the diagonal of a rectangle with $\frac{p-1}{2} \cdot \frac{q-1}{2}$ points (@prop:rcp-lattice-count), which proves the law.
- The Gauss sum $g = \sum_a \left(\frac{a}{p}\right) \zeta^a$ has $g^2 = \left(\frac{-1}{p}\right) p$ (@thm:rcp-gauss-sum-square). Raising $g$ to the power $q$ in two ways, with polynomials modulo $q$ and $\Phi_p$, gives a second proof.
- The Jacobi symbol extends the Legendre symbol to odd positive moduli (@def:rcp-jacobi). It obeys the same law (@thm:rcp-jacobi-reciprocity), so @alg:rcp-jacobi computes it, and every Legendre symbol, without factoring, in about as many steps as Euclid's algorithm. A Jacobi symbol 1 does not show that $a$ is a square (@pit:rcp-jacobi-not-square).
- Reciprocity decides which primes divide $n^2 + 1$, $n^2 - 2$ and $n^2 + n + 1$ (@prop:rcp-primes-n2-plus-1), and it gives Pépin's test for the Fermat numbers.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\left(\frac{a}{n}\right)$ | the Jacobi symbol of $a$ modulo an odd positive $n$, the product of the Legendre symbols over the prime factors of $n$ | @sec:rcp-jacobi |
| $\Phi_p(x)$ | the cyclotomic polynomial $1 + x + \dots + x^{p - 1}$ for a prime $p$, whose roots are the $p$-th roots of unity other than 1 | @sec:rcp-gauss-sums |
