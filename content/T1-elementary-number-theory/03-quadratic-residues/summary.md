---
title: Summary
---

- A unit $a$ modulo an odd prime $p$ is a quadratic residue if $x^2 \equiv a$ has a solution, and a nonresidue otherwise. Exactly half of the units are residues (@prop:qres-half): the even powers of a primitive root.
- The Legendre symbol $\left(\frac{a}{p}\right)$ is $1$, $-1$ or $0$. Euler's criterion gives $\left(\frac{a}{p}\right) \equiv a^{(p-1)/2} \pmod p$ (@thm:qres-euler-criterion), so the symbol costs about $2 \log_2 p$ multiplications (@alg:qres-legendre), and $\left(\frac{ab}{p}\right) = \left(\frac{a}{p}\right)\left(\frac{b}{p}\right)$ (@prop:qres-multiplicative).
- $-1$ is a residue exactly when $p \equiv 1 \pmod 4$, and 2 exactly when $p \equiv \pm 1 \pmod 8$ (@thm:qres-supplements). Gauss's lemma gives the symbol as $(-1)^{\mu}$ from a count of multiples (@thm:qres-gauss-lemma). There are infinitely many primes $p \equiv 1 \pmod 4$ (@prop:qres-primes-4k1).
- For $p \equiv 3 \pmod 4$, $a^{(p+1)/4}$ is a square root of $a$. The Tonelli-Shanks algorithm finds square roots modulo every odd prime with about $(\log_2 p)^2$ multiplications, given one nonresidue (@thm:qres-tonelli-shanks).
- Completing the square solves $ax^2 + bx + c \equiv 0$ with $1 + \left(\frac{D}{p}\right)$ solutions. Roots lift to $p^k$, and an odd $d$ is a square modulo $2^k$, $k \geq 3$, exactly when $d \equiv 1 \pmod 8$ (@prop:qres-mod-2k). The number of roots modulo $n$ is a product over the prime powers (@prop:qres-mod-n-count).
- $\sum_x \left(\frac{x^2 + a}{p}\right) = -1$ for $p \nmid a$ (@prop:qres-quadratic-sum), so $x^2 + y^2 \equiv a$ has $p - \left(\frac{-1}{p}\right)$ solutions (@prop:qres-circle-count). The least nonresidue is a prime below $\sqrt p + 1$ (@prop:qres-least-nonresidue).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\left(\frac{a}{p}\right)$ | the Legendre symbol of $a$ modulo an odd prime $p$, 1 for a residue, $-1$ for a nonresidue, 0 when $p$ divides $a$ | @sec:qres-euler |
