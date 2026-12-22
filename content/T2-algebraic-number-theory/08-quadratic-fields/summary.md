---
title: Summary
---

- A quadratic field is named by its discriminant $d$, a fundamental discriminant (@def:qfld-fundamental). Such a number is a product of prime discriminants in one way (@lem:qfld-prime-discriminants).
- The character $\chi_d$ tells how a prime splits: $1$ for split, $-1$ for inert, $0$ for ramified (@def:qfld-character). It depends only on the residue modulo $\lvert d \rvert$ (@thm:qfld-character).
- Exactly five imaginary quadratic fields have division for the norm, those with $d = -3, -4, -7, -8, -11$ (@thm:qfld-norm-euclidean). The field with $d = -19$ has only principal ideals, but no Euclidean function.
- The norm on an ideal with an oriented basis is a form, and narrow classes of ideals correspond to classes of forms (@thm:qfld-forms). The values of a form are the norms of the ideals in its class (@lem:qfld-values).
- For $d < 0$ each class has exactly one reduced form, and $h(d)$ is their number (@thm:qfld-reduced). The product of classes has a formula in the coefficients (@prop:qfld-composition).
- For $d > 0$ the units are $\pm\varepsilon^k$ (@prop:qfld-units). The reduced forms fall into cycles, one for each narrow class, and one turn around a cycle is the unit $\eta$ (@thm:qfld-cycles). We have $h^+(d) = h(d)$ if $\operatorname{N}(\varepsilon) = -1$ and $h^+(d) = 2h(d)$ otherwise (@prop:qfld-narrow).
- Legendre's conditions suffice for a solution of $ax^2 + by^2 + cz^2 = 0$ (@thm:qfld-legendre).
- If $t$ primes divide $d$, there are $2^{t-1}$ genera and $2^{t-1}$ ambiguous classes, and the principal genus is the group of squares (@thm:qfld-genus). Congruences decide the genus of the forms that take a prime (@cor:qfld-genus-primes). For $x^2 + 5y^2$ this is everything (@cor:qfld-five).
- Forms in one genus take the same residues modulo every $N$ (@prop:qfld-same-residues). So $x^2 + 14y^2$ needs more than congruences.
- The polynomial $n^2 + n + q$ has prime values for $0 \leq n \leq q - 2$ exactly when $h(1 - 4q) = 1$ (@thm:qfld-rabinowitsch). There are nine imaginary quadratic fields with class number $1$ (@thm:qfld-class-number-one, stated).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $q^*$ | the prime $q$ with the sign $(-1)^{(q-1)/2}$ | @sec:qfld-character |
| $\chi_d$ | the character of the quadratic field with discriminant $d$ | @sec:qfld-character |
| $[a, b, c]$ | the form $ax^2 + bxy + cy^2$ | @sec:qfld-forms |
| $\operatorname{Cl}^+(K)$ | the narrow class group of $K$ | @sec:qfld-forms |
| $[\mathfrak{a}]^+$ | the narrow class of the fractional ideal $\mathfrak{a}$ | @sec:qfld-forms |
| $h(d)$ | the class number of the quadratic field with discriminant $d$ | @sec:qfld-forms |
| $h^+(d)$ | the order of the narrow class group | @sec:qfld-forms |
| $\varepsilon$ | the fundamental unit of a real quadratic field | @sec:qfld-real |
| $\eta$ | the least unit greater than $1$ with norm $1$ | @sec:qfld-real |
| $\psi_i$ | the genus characters of the narrow classes | @sec:qfld-genus |
