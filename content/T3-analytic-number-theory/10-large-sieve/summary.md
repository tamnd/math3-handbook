---
title: Summary
---

- The large sieve inequality bounds $\sum_r |S(\alpha_r)|^2$ by $(N + \frac1\delta) \sum |a_n|^2$ for points with distances of at least $\delta$ (@thm:anls-additive). For all fractions with denominators up to $Q$ the constant is $N + Q^2$ (@cor:anls-farey).
- A bound for a matrix is a bound for its transpose (@lem:anls-duality). The proof uses this and the generalized Hilbert inequality (@thm:anls-hilbert).
- A set that misses $\nu(p)$ classes modulo $p$ has large sums at fractions. This gives the sieve (@thm:anls-sieve), the factor 2 for primes in an interval or a class (@thm:anls-brun-titchmarsh) and Brun's order for twin primes (@cor:anls-twin).
- Gauss sums move the inequality to the primitive characters (@thm:anls-multiplicative). A maximum over $mn \le u$ costs one logarithm (@thm:anls-bilinear).
- The integral of $\big|\sum a_n n^{-it}\big|^2$ over an interval of length $T$ is $\sum |a_n|^2 (T + O(n))$ (@thm:anls-mean-value). So $\int_0^T |\zeta(\frac12 + it)|^2 \, dt = T \log T + O(T)$ (@thm:anls-zeta-mean-square).
- Only a bounded number of primes up to $N$ have no quadratic nonresidue up to $N^\varepsilon$ (@thm:anls-linnik).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $S(\alpha)$ | $\sum a_n e(n\alpha)$ over $M < n \le M + N$ | @sec:anls-opening |
| $\Delta$ | a constant in the large sieve inequality | @sec:anls-opening |
| $\delta$ | the least distance of the points on the circle | @sec:anls-points |
| $\nu(p)$ | the number of classes modulo $p$ that a set misses | @sec:anls-sieve |
| $h(q)$, $L$ | the product of $\frac{\nu(p)}{p - \nu(p)}$ over $p \mid q$, and its sum over the squarefree $q \le Q$ | @sec:anls-sieve |
| $\pi(x; q, a)$ | the number of primes $p \le x$ with $p \equiv a \pmod q$ | @sec:anls-sieve |
| $n_p$ | the least quadratic nonresidue modulo $p$ | @sec:anls-nonresidues |
