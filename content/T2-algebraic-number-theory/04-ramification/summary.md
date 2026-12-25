---
title: Summary
---

- For an extension $L$ of $K$ the sum of the $e_if_i$ over the primes of $L$ over $\mathfrak{p}$ is $[L : K]$ (@thm:ramk-fundamental).
- If $p$ does not divide the index of $a$, then the factors of the minimal polynomial of $a$ modulo $p$ give the primes over $p$ with their $e$ and $f$ (@thm:ramk-kummer-dedekind). Dedekind's criterion decides from the same factors if $p$ divides the index (@thm:ramk-criterion).
- In a field where $2$ splits into three primes of norm $2$, no integer has an odd index (@prop:ramk-no-power-basis).
- A prime $p$ is ramified in $K$ exactly when $p$ divides $d_K$ (@thm:ramk-discriminant).
- The different is the inverse of the dual of $\mathcal{O}_L$ for the trace. $\operatorname{N}\mathfrak{D}_K = \lvert d_K \rvert$ (@thm:ramk-different-norm). The exponent of $\mathfrak{P}$ is at least $e - 1$, and it is $e - 1$ exactly when the residue characteristic does not divide $e$ (@thm:ramk-different-exponent). Differents multiply in a tower (@cor:ramk-tower).
- In a Galois extension the group permutes the primes over $\mathfrak{p}$ transitively, and $efg = [L : K]$ (@thm:ramk-transitive). The decomposition group has the order $ef$ and the inertia group the order $e$ (@prop:ramk-decomposition).
- An unramified $\mathfrak{P}$ has a Frobenius element of order $f$ (@def:ramk-frobenius). On the roots of a polynomial its cycle lengths are the degrees of the factors modulo $p$ (@prop:ramk-cycles).
- In $\mathbb{Q}(\zeta_n)$ with $p \nmid n$ the Frobenius element is $\zeta_n \mapsto \zeta_n^p$, and $f$ is the order of $p$ modulo $n$ (@thm:ramk-cyclotomic). On the field $\mathbb{Q}(\sqrt{q^*})$ this is quadratic reciprocity (@thm:ramk-reciprocity).
- If the Galois closure of $K$ is not abelian over $\mathbb{Q}$, then no congruence decides which primes split completely in $K$ (@prop:ramk-no-congruence).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $e(\mathfrak{P}/\mathfrak{p})$, $f(\mathfrak{P}/\mathfrak{p})$ | ramification index and residue degree of $\mathfrak{P}$ over $\mathfrak{p}$ | @sec:ramk-efg |
| $g$ | the number of primes over $\mathfrak{p}$ | @sec:ramk-efg |
| $\mathfrak{f}$ | the conductor of an order | @sec:ramk-kummer-dedekind |
| $\mathcal{O}_L^{\vee}$ | the dual of $\mathcal{O}_L$ for the trace | @sec:ramk-different |
| $\mathfrak{D}_{L/K}$, $\mathfrak{D}_K$ | the different of $L$ over $K$, and of $K$ over $\mathbb{Q}$ | @sec:ramk-different |
| $D(\mathfrak{P})$, $I(\mathfrak{P})$ | decomposition group and inertia group of $\mathfrak{P}$ | @sec:ramk-galois |
| $L^D$, $L^I$ | the fixed fields of these groups | @sec:ramk-galois |
| $\operatorname{Frob}_{\mathfrak{P}}$ | the Frobenius element of $\mathfrak{P}$ | @sec:ramk-frobenius |
| $\sigma_a$ | the automorphism $\zeta_n \mapsto \zeta_n^a$ | @sec:ramk-frobenius |
| $q^*$ | the prime $q$ with the sign $(-1)^{(q-1)/2}$ | @sec:ramk-frobenius |
