---
title: Summary
---

- A complete residue system modulo $n$ has one integer from each class, and $x \mapsto ax + b$ moves it to another one when $\gcd(a, n) = 1$ (@prop:zn-shift-scale). The classes with their sum and product form $\mathbb{Z}/n\mathbb{Z}$, which F1 writes $\mathbb{Z}_n$.
- Each nonzero class $a$ is a unit when $\gcd(a, n) = 1$ and a zero divisor otherwise (@prop:zn-unit-iff-coprime). The $\varphi(n)$ units form $(\mathbb{Z}/n\mathbb{Z})^{\times}$, closed under products and inverses, and multiplying a reduced residue system by a unit permutes it.
- The congruence $ax \equiv b \pmod n$ has a solution exactly when $d = \gcd(a, n)$ divides $b$, and then it has $d$ solutions, spaced $n/d$ apart (@thm:zn-linear-congruence).
- For coprime $m$ and $n$, the map $x \mapsto (x \bmod m, x \bmod n)$ is a bijection that keeps sums, products and units (@thm:zn-crt-map). So root counts multiply over the prime powers of $n$ (@prop:zn-root-count). For any moduli, the system $x \equiv a \pmod m$, $x \equiv b \pmod n$ is solvable exactly when $a \equiv b \pmod{\gcd(m, n)}$ (@prop:zn-crt-general).
- Modulo a prime, a polynomial of degree $d$ has at most $d$ roots (@thm:zn-lagrange); modulo 8, $x^2 \equiv 1$ has four. It follows that $x^{p-1} - 1 \equiv (x - 1) \cdots (x - p + 1)$, and Wilson's theorem: $n \geq 2$ is prime exactly when $(n - 1)! \equiv -1 \pmod n$ (@thm:zn-wilson).
- A root $a$ modulo $p$ with $p \nmid f'(a)$ lifts to exactly one root modulo each $p^k$, one base-$p$ digit at a time (@thm:zn-hensel, @alg:zn-hensel). When $p \mid f'(a)$, a root lifts to $p$ roots or to none.
- Repeated squaring computes $a^e \bmod n$ with at most $2 \log_2 e$ products (@prop:zn-power-cost). The extended Euclidean algorithm gives inverses (@alg:zn-inverse), and Garner's method solves systems one modulus at a time (@alg:zn-crt). The Go package `modarith` implements all three and Hensel lifting.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathbb{Z}/n\mathbb{Z}$ | the integers modulo $n$, the residue classes modulo $n$ with their sum and product | @sec:zn-residues |
| $(\mathbb{Z}/n\mathbb{Z})^{\times}$ | the units modulo $n$, the classes that have an inverse | @sec:zn-units |
