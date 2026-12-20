---
title: Notes
---

## History

Diffie and Hellman proposed the exchange of keys in public in 1976, in the group $(\mathbb{Z}/p\mathbb{Z})^\times$ [@diffie1976]. Miller [@miller1986] and Koblitz [@koblitz1987] proposed curve groups in its place independently in 1985. Miller pointed out that index calculus has no known analogue on a curve.

In 1985 Lenstra found the elliptic curve method of factoring, and published it in 1987 [@lenstra1987]. It came from Pollard's $p - 1$ method, with the group $(\mathbb{Z}/p\mathbb{Z})^\times$ replaced by a curve group whose order varies. Montgomery made it practical [@montgomery1987]. He introduced the curves $By^2 = x^3 + Ax^2 + x$ and the ladder on $x$-coordinates, and a second stage that allows one large prime in the order. Brent also gave a second phase for ECM, and Pollard's $p - 1$ method already had one.

Goldwasser and Kilian announced their primality proofs in 1986, and the full paper appeared in 1999 [@goldwasser1999]. Atkin and Morain replaced the count of points by curves with complex multiplication, and their method proves the primality of numbers with thousands of digits [@atkin1993]. Bernstein designed Curve25519 in 2006 for fast and safe exchange [@bernstein2006]. The NIST curves and ECDSA are fixed in FIPS 186 [@fips1864]. FIPS 186-4 was withdrawn in 2024 and replaced by FIPS 186-5, which keeps P-256 and ECDSA.

## Where it goes

Chapter 10 builds the curves with complex multiplication that Atkin and Morain use, from class polynomials. Chapter 12 returns to $L$-functions, which have nothing to do with the $L_x[\alpha, c]$ of this chapter. C9 develops cryptography in full: security proofs, pairings, and the attacks by quantum computers. Shor's algorithm solves the discrete logarithm on a curve in polynomial time on a quantum computer, so curves, like RSA, are being replaced by schemes based on lattices.

## Other books

[@washington2008, Chapters 5 to 7] covers the discrete logarithm on curves, its attacks with the Weil pairing, ECM and ECPP, at the level of this chapter. [@crandall2005, Chapter 7] treats ECM, ECPP and fast arithmetic from the side of computation, with many details of implementation. [@knuth1997, Section 3.1] analyses random maps, and so the rho method.

In Mathlib [@mathlib2026], the points of a curve form `WeierstrassCurve.Affine.Point`, an `AddCommGroup`, so $nP$ is `n • P` with `nsmul`. Jacobian coordinates are `WeierstrassCurve.Jacobian.Point`. The theorems on ECM and ECPP of this chapter are not yet in Mathlib.

## Links

T1, Chapter 1 gives repeated squaring (@alg:zn-power-mod). T1, Chapter 2 gives Diffie-Hellman in $(\mathbb{Z}/p\mathbb{Z})^\times$ and baby steps and giant steps (@alg:ord-bsgs). T1, Chapter 11 gives Pollard's $p - 1$ and rho methods (@alg:prt-pollard-p-1, @alg:prt-pollard-rho) and Pocklington's test (@thm:prt-pocklington). F1, Chapter 9 gives RSA (@prop:pc-rsa-correct). D12 measures running times on the word RAM, as Section 7.7 uses. C9 is the later volume on cryptography.
