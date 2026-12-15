---
title: Summary
---

- A prime is a natural number $p \geq 2$ whose only positive divisors are 1 and $p$ (@def:prime). The sieve of Eratosthenes lists the primes up to $n$, and trial division up to $\sqrt{n}$ tests one number (@prop:pc-trial-division).
- Euclid's lemma: if a prime divides $ab$, it divides $a$ or $b$ (@thm:euclid-lemma). It follows from Bézout's identity.
- There are infinitely many primes (@thm:infinitely-many-primes): a prime factor of $p_1 \cdots p_k + 1$ is not on the list. Yet there are gaps of any length between primes (@prop:pc-prime-gaps).
- Each $n \geq 2$ has exactly one factorization into primes (@thm:fundamental-theorem-arithmetic). The divisors, the gcd and the lcm can be read off from the exponents (@prop:pc-divisors).
- $a \equiv b \pmod{n}$ means $n \mid a - b$, that is, $a$ and $b$ have the same remainder (@def:congruence, @prop:pc-same-remainder). The residue classes are the $n$ classes of this equivalence (@def:residue-class).
- Congruences can be added, multiplied and raised to powers (@prop:pc-congruence-arithmetic), but a factor can be cancelled only when it is coprime to $n$ (@cor:pc-cancel).
- The integer $a$ has an inverse modulo $n$ if and only if $\gcd(a, n) = 1$, and the extended Euclid algorithm finds it (@prop:inverse-mod-n).
- Fermat: $a^{p-1} \equiv 1 \pmod{p}$ for a prime $p \nmid a$ (@thm:fermat-little). Euler: $a^{\varphi(n)} \equiv 1 \pmod{n}$ when $\gcd(a, n) = 1$ (@prop:euler-theorem). Square and multiply computes large powers fast (@alg:modpow).
- For coprime $m$ and $n$, the congruences $x \equiv a \pmod{m}$ and $x \equiv b \pmod{n}$ have a solution, unique modulo $mn$ (@thm:chinese-remainder). So $\varphi(mn) = \varphi(m) \varphi(n)$ (@prop:pc-phi-multiplicative).
- RSA publishes $n = pq$ and $e$, and keeps $d$ with $ed \equiv 1 \pmod{(p-1)(q-1)}$ secret. Then $m^{ed} \equiv m \pmod{n}$ (@prop:pc-rsa-correct), and its safety rests on the belief that factoring is hard.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $a \equiv b \pmod{n}$ | $a$ is congruent to $b$ modulo $n$, that is, $n$ divides $a - b$ | @sec:congruences |
| $\mathbb{Z}_n$ | the integers modulo $n$, the quotient set of $\mathbb{Z}$ by congruence modulo $n$ | @sec:congruences |
| $\varphi(n)$ | Euler's phi function: the number of $k$ with $1 \leq k \leq n$ coprime to $n$ | @sec:fermat-euler |
