---
title: Summary
---

- The error in a class modulo $q$ is a mean over the characters modulo $q$. Primitive characters may replace them at the cost $O(\log^2 qy)$ (@lem:anbv-reduction). A primitive character modulo $r$ then counts with a weight of about $\frac{1}{\varphi(r)}$, up to a logarithm (@lem:anbv-phi-sum).
- Conductors up to a power of $\log x$ need the theorem of Siegel and Walfisz (@lem:anbv-small-conductors). For large powers its proof gives no way to compute the constant in the error term.
- For larger conductors Vaughan's identity and the large sieve bound the sum of all $\max_y |\psi(y, \chi)|$ by $(x + x^{5/6} Q + x^{1/2} Q^2) \log^4 x$ (@thm:anbv-vaughan-mean).
- The largest errors for all $q \le \sqrt x \, (\log x)^{-A - 5}$ add up to $O_A(x (\log x)^{-A})$ (@thm:anbv-bombieri-vinogradov). The same holds for $\pi$ (@cor:anbv-pi-form), with weights $\tau(q)^k$ and a larger power (@cor:anbv-weighted), and for $\mu$ (@thm:anbv-mobius).
- The mean square over all classes is small for moduli up to $x (\log x)^{-A}$ (@thm:anbv-bdh). It says nothing about the worst class or one fixed class.
- The numbers $p - 1$ with $p \le x$ have $1.9436 x$ divisors together, up to a smaller error (@thm:anbv-titchmarsh).
- The primes have the level of distribution $\frac12$ (@def:anbv-level). The conjecture of Elliott and Halberstam says 1. Every level above $\frac12$ gives bounded gaps between primes, and Zhang and Maynard proved bounded gaps without it.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $E(y; q, a)$ | $\psi(y; q, a) - \frac{y}{\varphi(q)}$ | @sec:anbv-opening |
| $E^*(x, q)$ | the largest $\lvert E(y; q, a) \rvert$ over $1 \le y \le x$ and $a$ prime to $q$ | @sec:anbv-opening |
| $\psi(y, \chi)$ | $\sum_{n \le y} \Lambda(n) \chi(n)$ | @sec:anbv-reduction |
| $C$ | $\prod_p \big( 1 + \frac{1}{p(p - 1)} \big) = 1.9436\ldots$ | @sec:anbv-reduction |
| $R_1$ | the limit between small and large conductors, a power of $\log x$ | @sec:anbv-theorem |
| $M(y, \chi)$ | $\sum_{n \le y} \mu(n) \chi(n)$ | @sec:anbv-forms |
| $\theta$ | an exponent of $x$, a level of distribution | @sec:anbv-level |
