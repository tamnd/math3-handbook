---
title: Summary
---

- A product modulo an integer of $k$ digits costs about $k^2$ digit operations, and a power about $k^3$ (@prop:prt-power-cost). Trial division needs about $10^{k/2}$ divisions, so tests use powers instead.
- A composite $n$ with $a^{n-1} \equiv 1 \pmod n$ is a pseudoprime to the base $a$ (@def:prt-pseudoprime). A Carmichael number passes for every unit (@def:prt-carmichael), and Korselt's criterion says that these are the squarefree $n$ with $p - 1 \mid n - 1$ for each prime $p \mid n$ (@thm:prt-korselt). The least is 561.
- The Solovay-Strassen test checks $a^{(n-1)/2} \equiv \left(\frac{a}{n}\right)$, and at most half of the units lie for a composite $n$ (@prop:prt-solovay).
- The Miller-Rabin test writes $n - 1 = 2^s d$ and checks the chain $a^d, a^{2d}, \dots$ for a square root of 1 other than $\pm 1$ (@def:prt-strong-pseudoprime, @alg:prt-miller-rabin). An odd composite $n$ has at most $(n - 1)/4$ strong liars (@thm:prt-miller-rabin, proved here up to a half in @lem:prt-half). Twelve fixed bases decide primality for $n < 3.18 \times 10^{23}$.
- Lucas's test proves $n$ prime from a unit of order $n - 1$ (@thm:prt-lucas), and Pocklington's test needs only a factored part $F \geq \sqrt n$ of $n - 1$ (@thm:prt-pocklington). Pépin's test decides the Fermat numbers (@prop:prt-pepin), and the Lucas-Lehmer test the Mersenne numbers (@thm:prt-lucas-lehmer).
- Fermat's method writes $n = x^2 - y^2$, and is fast when the factors are close (@prop:prt-fermat-factor). Pollard's $p - 1$ method finds $p$ when $p - 1$ is smooth (@prop:prt-pollard-p-1), and the rho method finds $p$ in about $\sqrt p$ steps (@prop:prt-rho-birthday). Sieves combine smooth squares into $x^2 \equiv y^2 \pmod n$.
- RSA keys come from random primes and the Miller-Rabin test. Decryption by the Chinese remainder theorem is about four times faster (@prop:prt-rsa-crt). Close primes, smooth $p - 1$, shared primes and small messages break RSA, and so would a large quantum computer.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $F_n$ | the Fermat number $2^{2^n} + 1$ | @sec:prt-proofs |
| $M_p$ | the Mersenne number $2^p - 1$ | @sec:prt-proofs |
