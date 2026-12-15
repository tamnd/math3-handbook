---
title: Primality tests and factoring
---

Is $n = 561$ prime? Write $n - 1 = 560 = 2^4 \cdot 35$ and compute $2^{35} \bmod 561 = 263$. Squaring four times gives $166$, $67$, $1$ and $1$. @fig:prt-opening shows this chain. Since $67^2 \equiv 1$ but $67 \not\equiv \pm 1 \pmod{561}$, the number $67^2 - 1 = 66 \cdot 68$ is a multiple of 561 while neither factor is. So $\gcd(66, 561) = 33$ and $\gcd(68, 561) = 17$ are proper factors. A prime $n$ never shows such a square root of 1, so 561 is composite, although $2^{560} \equiv 1 \pmod{561}$ passes Fermat's test.

::: figure fig:prt-opening {fig=t1-prt-opening width=0.95}
The chain $a^d, a^{2d}, \dots, a^{2^s d} \bmod n$ for $a = 2$, where $n - 1 = 2^s d$ with $d$ odd. For the Carmichael number $561$ the chain is $263, 166, 67, 1, 1$: the term 67 squares to 1 but is not $\pm 1$, so 561 is composite. For the prime $577$ the chain $512, 186, 553, 576, 1, 1, 1$ meets $-1 = 576$ before the first 1.
:::

This chapter tests numbers of hundreds of digits for primality, and tries to factor them. Tests that use powers modulo $n$ are fast. A composite number nearly always fails them, but a pass is not a proof, and the chapter also gives tests that prove primality when $n - 1$ or $n + 1$ has a known factorization. Factoring is much harder. The best methods are far slower than the tests, and RSA rests on this gap.

## Goals

After this chapter you can:

- count the digit operations of a modular power, and explain why trial division fails for large $n$;
- run the Fermat, Solovay-Strassen and Miller-Rabin tests, and bound the share of bases that lie;
- recognize Carmichael numbers by Korselt's criterion;
- prove primality with Lucas's test, Pocklington's test, Pépin's test and the Lucas-Lehmer test;
- factor numbers by Fermat's method and by Pollard's $p - 1$ and rho methods;
- generate RSA keys, decrypt with the Chinese remainder theorem, and name the attacks on RSA.

## Prerequisites

From F1 you need Fermat's theorem (@thm:fermat-little), the pitfall of its converse (@pit:pc-fermat-converse) and RSA (@prop:pc-rsa-correct). From this volume you need the Chinese remainder map (@thm:zn-crt-map) and the cost of repeated squaring (@prop:zn-power-cost). You also need the order of a unit and primitive roots (@def:ord-order, @prop:ord-test, @thm:ord-which-n), Carmichael's function (@def:ord-carmichael), Euler's criterion (@thm:qres-euler-criterion) and the Jacobi symbol (@def:rcp-jacobi).
