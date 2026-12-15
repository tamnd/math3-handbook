---
title: Summary
---

- If $p \mid a^n - 1$, then the order of $a$ modulo $p$ divides $n$ and $p - 1$ (@prop:oly-order-divides). With the least prime factor of $n$, this shows that $n \mid 2^n - 1$ only for $n = 1$ (@prop:oly-n-divides-2n).
- For an odd prime $p$ with $p \mid a - b$ and $p \nmid ab$, $v_p(a^n - b^n) = v_p(a - b) + v_p(n)$ (@thm:oly-lte). For $p = 2$ and even $n$ the term $v_2(a + b) - 1$ is added (@thm:oly-lte-two).
- Vieta jumping replaces one root of a quadratic by the other and descends to a small solution (@def:oly-vieta-jump). It proves that $(x^2 + y^2)/(xy + 1)$ is a square when it is an integer (@prop:oly-imo1988), and it builds all Markov triples from $(1, 1, 1)$ (@thm:oly-markov-tree).
- $a^n - b^n$ has a prime factor that divides no earlier $a^k - b^k$, except for $2^6 - 1$ and for $n = 2$ with $a + b$ a power of 2 (@thm:oly-zsigmondy). The prime factors of $\Phi_n(a)$ that are not primitive are only the largest prime factor of $n$, to the first power (@prop:oly-zsigmondy-weak).
- A good modulus makes the powers take few values: squares modulo 8, fourth powers modulo 16, and cubes modulo 7 and 9 (@prop:oly-cubes-mod-9). A congruence cannot rule out an equation that has solutions; then factoring and size finish the proof.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\Phi_n(x)$ | the $n$th cyclotomic polynomial | @sec:oly-zsigmondy |
