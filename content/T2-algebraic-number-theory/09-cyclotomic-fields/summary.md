---
title: Summary
---

- For odd $p$ the number $x^p + y^p$ is the product of the $p$ factors $x + \zeta^i y$ (@eq:cyfd-factor).
- The ring of integers of $\mathbb{Q}(\zeta_n)$ is $\mathbb{Z}[\zeta_n]$ for every $n$ (@thm:cyfd-integers). @eq:cyfd-discriminant gives the discriminant, and for $n \not\equiv 2 \pmod 4$ the ramified primes are the primes that divide $n$ (@cor:cyfd-ramified).
- For $n = p^am$ with $p \nmid m$ the prime $p$ has $e = \varphi(p^a)$, and $f$ is the order of $p$ modulo $m$ (@prop:cyfd-splitting). In a subfield one calculates in a quotient group (@prop:cyfd-subfield).
- Every unit of $\mathbb{Z}[\zeta_p]$ is a power of $\zeta_p$ times a real unit (@lem:cyfd-kummer-units).
- The prime $p$ is regular if the class group of $\mathbb{Q}(\zeta_p)$ has no element of order $p$ (@def:cyfd-regular). Then an ideal with a principal $p$-th power is principal (@lem:cyfd-regular).
- $\mathbb{Z}[\zeta_3]$ and $\mathbb{Z}[\zeta_5]$ are Euclidean (@prop:cyfd-euclidean). $\mathbb{Z}[\zeta_{23}]$ has no unique factorization (@prop:cyfd-twenty-three).
- If $p$ is regular, then $x^p + y^p = z^p$ has no solution with $p \nmid xyz$ (@thm:cyfd-first-case).
- The equation $x^3 + y^3 = uz^3$ with a unit $u$ has no solution in $\mathbb{Z}[\zeta_3]$ with $xyz \neq 0$ (@thm:cyfd-three).
- Stated without proof: $p$ is regular exactly when it divides no numerator of $B_2, \dots, B_{p-3}$ (@thm:cyfd-criterion). For regular $p$ also the second case is true (@thm:cyfd-regular-flt).
- For $p \equiv 1 \pmod 3$ the curve $x^3 + y^3 = 1$ has $p - 2 + A$ points over $\mathbb{F}_p$, where $4p = A^2 + 27B^2$ and $A \equiv 1 \pmod 3$ (@thm:cyfd-cubic-count).
- Stickelberger's theorem gives principal products of conjugate ideals for every $p$ (@thm:cyfd-stickelberger, stated).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\zeta_n$, $\zeta$ | the root of unity $e^{2\pi i/n}$, and $\zeta_p$ for the odd prime $p$ of the text | @sec:cyfd-opening |
| $\lambda$ | the prime element $1 - \zeta$ over $p$ | @sec:cyfd-integers |
| $\sigma_a$ | the automorphism $\zeta_n \mapsto \zeta_n^a$ | @sec:cyfd-splitting |
| $\omega$ | the root of unity $\zeta_3$ | @sec:cyfd-exponent-three |
| $B_k$ | the Bernoulli number with index $k$ | @sec:cyfd-criterion |
| $\chi_0$ | the trivial character of $\mathbb{F}_p^\times$ | @sec:cyfd-jacobi |
| $g(\chi)$ | the Gauss sum of a character $\chi$ | @sec:cyfd-jacobi |
| $J(\chi, \psi)$ | the Jacobi sum of $\chi$ and $\psi$ | @sec:cyfd-jacobi |
| $C_i$ | the classes of order $1$ or $p$ on which $\sigma_a$ is multiplication by $a^i$ | @sec:cyfd-after |
