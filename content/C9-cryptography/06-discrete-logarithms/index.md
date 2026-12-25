---
title: Diffie-Hellman and discrete logarithms
---

Alice and Bob talk over a line that everyone can hear. Alice sends $4^{123} \bmod 2039 = 572$, Bob sends $4^{456} \bmod 2039 = 1777$, and both compute the same number $348$. A listener sees $572$ and $1777$ and does not see $348$. T1 taught this exchange as a fact about powers. But what exactly is safe in it? The listener must not find $348$, and this is a hard problem only if exponents are hard to find. A person who can change the messages, and not only read them, gets much more. @fig:dlgc-middle shows an adversary who shares one key with Alice and another key with Bob, and neither of them sees a fault.

::: figure fig:dlgc-middle {fig=c9-dlgc-middle width=1.0}
The exchange of @sec:dlgc-opening with an adversary between the parties, in the group of squares modulo 2039 with $g = 4$. Alice sends $4^{123} = 572$ and Bob sends $4^{456} = 1777$. The adversary keeps both values and sends $4^{789} = 1332$ to each party. Alice computes the key 386 and Bob the key 360, and the adversary computes both. Alice and Bob believe that they share 348.
:::

This chapter turns the exchange into three precise problems and builds encryption on them. It proves that the decisional problem is as hard on average as in the worst case. It proves that ElGamal encryption is secure exactly when that problem is hard, and that a scheme of Cramer and Shoup resists an adversary with a decryption oracle. Then it turns to the attacks. An algorithm that uses only the group law needs about $\sqrt{q}$ operations in a group of prime order $q$, and the rho method and the kangaroos reach this bound. Index calculus does better in $(\mathbb{Z}/p\mathbb{Z})^\times$, and this is why those groups need much larger numbers than elliptic curves. A quantum computer would find all these logarithms.

## Goals

After this chapter you can:

- compute a Diffie-Hellman exchange, and show how an adversary between the parties shares a key with each of them;
- state the discrete logarithm, computational and decisional Diffie-Hellman problems, order them by reductions, and show that the decisional problem is easy in the full group $(\mathbb{Z}/p\mathbb{Z})^\times$;
- randomize a triple of group elements, and turn a distinguisher that works on average into one that works on every input;
- encrypt and decrypt with ElGamal, prove its security under chosen plaintexts from the decisional assumption, and change a ciphertext into a ciphertext of another text;
- explain why the scheme of Cramer and Shoup resists decryption queries, and follow the games of its proof;
- run the baby-step giant-step, rho and kangaroo methods, and prove that every generic algorithm needs about $\sqrt{q}$ group operations;
- find logarithms modulo a prime by index calculus with a small factor base, and say why one common prime is a danger;
- describe the period lattice of the discrete logarithm, and say what a quantum computer would change.

## Prerequisites

From T1 you need the [[discrete-logarithm|index]] of a number to a [[primitive-root|primitive root]] (@def:ord-index, @def:ord-primitive-root, @thm:ord-primitive-p), the [[legendre-symbol|Legendre symbol]] (@def:qres-legendre) with Euler's criterion (@thm:qres-euler-criterion), the baby-step giant-step method (@alg:ord-bsgs), the rho method (@alg:prt-pollard-rho) and the [[diffie-hellman|Diffie-Hellman key exchange]]. From T4 you need the discrete logarithm on a curve (@def:eccr-dlp), the bound for the rho method (@thm:eccr-rho-bound) and the method of Pohlig and Hellman (@prop:eccr-pohlig-hellman). From A3 you need [[cyclic-group|cyclic groups]] (@def:cos-cyclic) and Lagrange's theorem (@thm:cos-lagrange, @cor:cos-prime-order). From P1 you need Hoeffding's inequality (@thm:hoeffding). From this volume you need games and reductions (@def:secd-game, @lem:secd-difference, @def:secd-reduction), and security under chosen plaintexts and under chosen ciphertexts (@def:symc-cpa, @def:symc-cca). You also need collision resistance (@def:hmsg-collision-resistant), the random oracle model (@def:hmsg-random-oracle), and public-key encryption with its security game (@def:rsac-public-key-encryption, @def:rsac-pke-security).

In this chapter $p$ is a prime, $\mathbb{G}$ is a cyclic group of prime order $q$ with a generator $g$, and we write the group law as a product. The running group is the group of squares modulo $P = 2039 = 2 \cdot 1019 + 1$, with $g = 4$ of order $q = 1019$.
