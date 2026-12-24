---
title: Summary
---

- A finite field has $p^n$ elements, where $p$ is its characteristic and $n$ its degree over $\mathbb{F}_p$ (@prop:fld-finite-field-size). If $f$ is irreducible of degree $n$ over $\mathbb{F}_p$, then $\mathbb{F}_p[x]/(f)$ is a field with $p^n$ elements, such as $\mathbb{F}_8 = \mathbb{F}_2[x]/(x^3 + x + 1)$ (@ex:ffld-f8) and $\mathbb{F}_9 = \mathbb{F}_3[i]$ (@ex:ffld-f9). $\mathbb{F}_4$ is not $\mathbb{Z}/4$ (@pit:ffld-not-zmod).
- Every element of a field with $q$ elements satisfies $a^q = a$, and $x^q - x = \prod_a (x - a)$ (@prop:ffld-roots-xq). For each prime power $q$ a field with $q$ elements exists (@thm:ffld-existence), and any two are isomorphic (@thm:ffld-uniqueness).
- The group $\mathbb{F}_q^\times$ is cyclic, with $\varphi(q - 1)$ generators, and $a$ is a generator exactly when $a^{(q-1)/\ell} \neq 1$ for every prime $\ell \mid q - 1$ (@prop:ffld-generators). The exponent $\operatorname{ind}_g(a)$ is the discrete logarithm (@def:ffld-generator). In $\mathbb{F}_{16} = \mathbb{F}_2[x]/(x^4 + x + 1)$ the class of $x$ is a generator (@ex:ffld-f16).
- The subfields of $\mathbb{F}_{p^n}$ are the fields $\{a : a^{p^m} = a\}$ with $p^m$ elements, one for each $m \mid n$ (@thm:ffld-subfields). Their lattice is the divisor lattice of $n$.
- The Frobenius map $\operatorname{Fr}(a) = a^p$ is an automorphism of $\mathbb{F}_{p^n}$ (@def:ffld-frobenius). It generates $\operatorname{Aut}(\mathbb{F}_{p^n}/\mathbb{F}_p)$, which is cyclic of order $n$, and $\operatorname{Fr}^m$ generates the automorphisms over $\mathbb{F}_{p^m}$ (@thm:ffld-galois-cyclic).
- The conjugates of $a$ over $\mathbb{F}_p$ are $a, a^p, a^{p^2}, \dots$, its orbit under $\operatorname{Fr}$, and its minimal polynomial is the product of $x - b$ over the orbit (@prop:ffld-conjugates).
- $x^{p^n} - x$ is the product of the monic irreducible polynomials over $\mathbb{F}_p$ whose degree divides $n$ (@thm:ffld-factor-xq). So $\sum_{d \mid n} dN_p(d) = p^n$, and Möbius inversion gives $N_2(10) = 99$ and $N_3(5) = 48$.
- Rabin's test: $f$ of degree $n$ is irreducible exactly when $f$ divides $x^{p^n} - x$ and $\gcd(f, x^{p^{n/\ell}} - x) = 1$ for each prime $\ell \mid n$ (@prop:ffld-rabin).
- A linear feedback shift register multiplies by $x$ in $\mathbb{F}_2[x]/(f)$ (@def:ffld-lfsr). Its period is the order of $x$, and it is $2^n - 1$ exactly when $f$ is irreducible and $x$ generates the group of units (@prop:ffld-lfsr-period). Of the eight registers of length 4, two reach period 15 (@ex:ffld-lfsr-four).
- AES computes in $\mathbb{F}_{256} = \mathbb{F}_2[x]/(x^8 + x^4 + x^3 + x + 1)$, with bytes as elements. Multiplication is shifts and XORs (@alg:ffld-arith), and the inverse of $\texttt{53}$ is $\texttt{CA}$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathbb{F}_q$ | the finite field with $q$ elements, for a prime power $q$ | @sec:ffld-order |
| $\operatorname{ind}_g(a)$ | the index of a unit to the base of a primitive root, its discrete logarithm | @sec:ffld-cyclic |
| $\operatorname{Fr}$ | the Frobenius map $a \mapsto a^p$ of a ring of characteristic $p$ | @sec:ffld-frobenius |
