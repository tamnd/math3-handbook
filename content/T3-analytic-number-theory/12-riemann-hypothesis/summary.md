---
title: Summary
---

- The Riemann hypothesis is open. It is equivalent to $M(x) = O_\varepsilon(x^{1/2 + \varepsilon})$ (@thm:anrh-mobius) and to strong error terms for $\psi(x)$, $\pi(x)$ and $\log \operatorname{lcm}(1, \dots, n)$ (@cor:anrh-equivalents).
- Infinitely many zeros lie on the critical line (@thm:anrh-hardy). More than $\frac{5}{12}$ of all zeros do.
- Littlewood's lemma counts zeros with their distance from a line (@lem:anrh-littlewood). It gives $N(\sigma, T) = O(T^{4\sigma(1 - \sigma)} \log^6 T)$ (@thm:anrh-density).
- A density estimate and a zero-free region give primes in $(x, x + x^\theta]$ with $\theta < 1$ (@thm:anrh-hoheisel). The best exponent for the asymptotic formula is $\theta > \frac{17}{30}$, and the hypothesis gives $\theta > \frac12$.
- The Riemann hypothesis implies the Lindelöf hypothesis (@thm:anrh-lindelof).
- The integral of $S(t)$ grows at most like $\log T$ (@thm:anrh-turing). So signs of $Z(t)$ prove that a list of zeros is complete (@alg:anrh-turing). All zeros up to the height $3 \cdot 10^{12}$ are on the line.
- Under the generalized hypothesis the least quadratic nonresidue modulo $p$ is $O(\log^2 p)$ (@cor:anrh-nonresidue).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $Z(t)$ | the real function $e^{i\vartheta(t)} \zeta(\frac12 + it)$ | @sec:anrh-hardy |
| $N_0(T)$ | number of zeros with $\beta_\rho = \frac12$ and $0 < \gamma_\rho \le T$ | @sec:anrh-hardy |
| $N(\sigma, T)$ | number of zeros with $\beta_\rho \ge \sigma$ and $0 < \gamma_\rho \le T$ | @sec:anrh-density |
| $\mu_\zeta(\sigma)$ | the growth exponent of $\zeta(\sigma + it)$ | @sec:anrh-lindelof |
| $g_n$ | the Gram point with $\vartheta(g_n) = \pi n$ | @sec:anrh-turing |
| $F(\alpha, T)$ | Montgomery's sum over pairs of zeros | @sec:anrh-consequences |
| $\delta_n$ | the normalized spacing of two zeros | @sec:anrh-computing |
