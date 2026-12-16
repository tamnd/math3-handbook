---
title: Summary
---

- In a domain, $b \mid a$ exactly when $(a) \subseteq (b)$, and $a \sim b$, that is, $a = ub$ for a unit $u$, exactly when $(a) = (b)$ (@prop:ufd-associates-ideal). A gcd need not exist: $6$ and $2 + 2\sqrt{-5}$ have none in $\mathbb{Z}[\sqrt{-5}]$.
- An irreducible element has only trivial factorizations, and a prime element satisfies Euclid's lemma (@def:ufd-irreducible, @def:ufd-prime). Every prime element is irreducible. In $\mathbb{Z}[\sqrt{-5}]$ the element $2$ is irreducible and not prime, and $6 = 2 \cdot 3 = (1 + \sqrt{-5})(1 - \sqrt{-5})$.
- A Euclidean domain has a division with remainder (@def:ufd-euclidean). The rings $\mathbb{Z}$, $F[x]$ and $\mathbb{Z}[i]$ are Euclidean. In $\mathbb{Z}[i]$ we round $a/b$ to a nearest lattice point, and then $N(r) \leq N(b)/2$ (@alg:ufd-gaussian-divmod). The Euclidean algorithm gives gcds and Bézout coefficients.
- Every Euclidean domain is a PID (@thm:ufd-euclidean-pid). In a PID, gcds exist and satisfy Bézout, and irreducible elements are prime and generate maximal ideals. The ring $\mathbb{Z}[\tfrac{1 + \sqrt{-19}}{2}]$ is a PID and not Euclidean.
- A UFD is a domain in which factorizations into irreducibles exist and are unique up to order and associates (@def:ufd-ufd). In a UFD, irreducibles are prime and gcds exist. Every PID is a UFD (@thm:ufd-pid-ufd), since ascending chains of ideals in a PID stop. So fields $\subset$ Euclidean domains $\subset$ PIDs $\subset$ UFDs $\subset$ domains, and each inclusion is strict.
- The Gaussian primes are $1 + i$, the primes $q \equiv 3 \pmod 4$, and the factors $a \pm bi$ of the primes $p = a^2 + b^2 \equiv 1 \pmod 4$, up to units (@thm:ufd-gaussian-primes). So an odd prime is a sum of two squares exactly when $p \equiv 1 \pmod 4$ (@thm:ufd-two-squares).
- Factorization fails in $\mathbb{Z}[\sqrt{-5}]$, $\mathbb{Z}[\sqrt{-3}]$ and $\mathbb{Z}[x^2, x^3]$. In $\mathbb{Z}[\sqrt{-5}]$ the ideals repair it: $(6) = P^2 Q Q'$ in one way. Kummer's ideal numbers and Dedekind's ideals began the theory of ideals.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $a \sim b$ | $a$ and $b$ are associates, $a = ub$ for a unit $u$ | @sec:ufd-divisibility |
| $\gcd(a, b)$ | the greatest common divisor of $a$ and $b$ | @sec:ufd-divisibility |
