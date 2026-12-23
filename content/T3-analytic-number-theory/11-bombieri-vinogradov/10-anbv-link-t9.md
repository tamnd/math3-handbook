---
title: "Bounded gaps between primes"
---

This section looks ahead to the planned volume T9 (Sieve Methods). No later chapter needs it.

## From a level to a pair of primes {#sec:anbv-t9-link}

Take the pairs $n + h_1$ and $n + h_2$, or more generally $n + h_1, \dots, n + h_k$ with fixed integers $h_i$. We want infinitely many $n$ for which two of these numbers are primes. Choose weights $w(n) \ge 0$ and compare two sums over $x < n \le 2x$:
$$ S_1 = \sum_n w(n) , \qquad S_2 = \sum_n w(n) \, \# \{ i : n + h_i \text{ is a prime} \} . $$
If $S_2 > S_1$, then some $n$ has at least two primes among the $k$ numbers.

The weights are squares, $w(n) = \big( \sum \lambda_d \big)^2$, as in Selberg's sieve, with $d$ up to $D$. The square leads to moduli up to $D^2$. In $S_2$ we count the primes in classes modulo these numbers, and the errors are added with weights like $\tau(q)^k$. So @cor:anbv-weighted is the tool, and it permits $D^2 = x^{1/2 - \varepsilon}$. A larger level permits a larger $D$, and this makes the quotient $\frac{S_2}{S_1}$ larger.

With the weights of Goldston, Pintz and Yıldırım the quotient passes 1 for a large $k$ exactly when the level is above $\frac12$. With the weights of Maynard it grows without a bound as $k$ grows, for every fixed level. T9 proves this second result.
