---
title: Summary
---

- The discrete logarithm problem in $E(\mathbb{F}_p)$ asks for $k$ with $Q = kG$ (@def:eccr-dlp). Diffie-Hellman on a curve shares the point $abG$ (@def:eccr-ecdh).
- Double-and-add computes $nP$ with at most $2 \log_2 n$ group operations (@alg:eccr-double-add, @prop:eccr-double-add-cost). Signed digits (@eq:eccr-naf) make one digit in three nonzero on average. Jacobian coordinates avoid inversions (@eq:eccr-jacobian-double). The Montgomery ladder makes one addition and one doubling per digit (@alg:eccr-ladder, @prop:eccr-ladder-correct).
- Baby steps and giant steps and the rho method solve the discrete logarithm in about $\sqrt{n}$ steps (@thm:eccr-rho-bound). Pohlig-Hellman reduces it to the prime factors of $n$ (@prop:eccr-pohlig-hellman), so $n$ should be prime. Curves of 256 bits match RSA moduli of 3072 bits.
- Lenstra's method computes $B!P$ on random curves modulo $n$ (@alg:eccr-ecm). It stops with a failed inverse, and so almost always a proper factor, when the order of $P$ modulo $p$ divides $B!$ (@thm:eccr-ecm-works). It splits $455839 = 599 \cdot 761$ at $8!P$. A second stage (@eq:eccr-stage-two) allows one larger prime in the order. Its time is $L_p[1/2, \sqrt{2}]$ (@eq:eccr-subexp).
- Let $\gcd(N, 6) = 1$, let $4a^3 + 27b^2$ be prime to $N$, and let $q > (N^{1/4} + 1)^2$ be prime. If $P' = (m/q)P$ is affine and $qP' = O$, with every inverse existing, then $N$ is prime (@thm:eccr-ecpp). A chain of such steps is a certificate of primality.
- ECDSA signs with $r = x(kG)$ and $s = k^{-1}(h + rd)$ (@def:eccr-ecdsa, @prop:eccr-ecdsa-correct). A repeated nonce reveals the key (@prop:eccr-nonce-reuse). P-256 and Curve25519 are the curves in use.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $L_x[\alpha, c]$ | the subexponential function $\exp\bigl((c + o(1)) (\ln x)^\alpha (\ln \ln x)^{1 - \alpha}\bigr)$ | @sec:eccr-ecm |
