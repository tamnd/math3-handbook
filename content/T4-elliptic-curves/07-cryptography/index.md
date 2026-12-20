---
title: Elliptic curve cryptography and Lenstra's factoring algorithm
---

Take the point $G = (8, 4)$ on $y^2 = x^3 + x + 1$ over $\mathbb{F}_{101}$ and add it to itself again and again. The multiples $2G = (91, 1)$, $3G = (89, 33)$, $4G = (21, 30)$ jump across the grid with no visible pattern (@fig:eccr-opening). Seven group operations take $G$ to $66G = (32, 28)$. Going back from $(32, 28)$ to the number 66 seems to need a search.

::: figure fig:eccr-opening {fig=t4-eccr-opening width=0.95}
The 104 affine points of $y^2 = x^3 + x + 1$ over $\mathbb{F}_{101}$, with the first ten multiples $G, 2G, \dots, 10G$ of $G = (8, 4)$ joined in order and numbered. The point $G$ has order 105, so its multiples run through all 105 points of the group, $O$ included.
:::

This gap between a fast forward direction and a slow backward one is the basis of elliptic curve cryptography. Two people can agree on a secret point in public, and one person can sign a message that everyone can check. The groups $E(\mathbb{F}_p)$ do this with keys of 256 bits, where RSA needs 3072.

The same group law has a second use. Computed modulo a composite $n$, it breaks down exactly when it meets a factor of $n$. Lenstra turned this failure into a factoring method, whose speed depends on the smallest prime factor of $n$. A third use runs the other way: a curve with a point of large prime order proves that a number is prime.

## Goals

After this chapter you can:

- state the discrete logarithm problem on a curve, and run the Diffie-Hellman exchange on a curve over a small field by hand;
- compute $nP$ with about $2 \log_2 n$ group operations, by double-and-add or by the Montgomery ladder, and in Jacobian coordinates without inversions;
- solve small discrete logarithms by baby steps and giant steps, by the rho method and by Pohlig-Hellman, and explain the key sizes;
- factor a number by Lenstra's method, and explain why the factor appears;
- check a certificate of primality made of elliptic curves;
- sign and verify with ECDSA, and recover the secret key from two signatures with the same nonce.

## Prerequisites

From Chapter 2 you need the group law (@def:glaw-group, @thm:glaw-group-law) with its formulas (@prop:glaw-formulas) and the group $E(\mathbb{F}_5)$ of @prop:glaw-f5-cyclic. From Chapter 6 you need Hasse's bound (@thm:ecff-hasse), the structure of $E(\mathbb{F}_p)$ (@thm:ecff-structure) and orders of points by baby steps and giant steps (@alg:ecff-order). From T1 you need [[modular-exponentiation|repeated squaring]] (@alg:zn-power-mod, @prop:zn-power-cost), the [[diffie-hellman|Diffie-Hellman exchange]], [[baby-step-giant-step|baby steps and giant steps]] (@alg:ord-bsgs), Pollard's $p - 1$ and rho methods (@prop:prt-pollard-p-1, @prop:prt-rho-birthday) and Pocklington's test (@thm:prt-pocklington). From F1 you need [[rsa|RSA]] (@prop:pc-rsa-correct).
