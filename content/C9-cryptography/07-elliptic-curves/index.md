---
title: Elliptic curve cryptography
---

T4 built the group of points of an elliptic curve over a finite field and used it for the exchange of Diffie and Hellman and for signatures. A curve of 256 bits gives about the same security as an RSA modulus of 3072 bits, so keys and messages are short. But a group law on paper is not yet a safe program. A formula with an exception leaks time, a point that is not on the curve leaks the key, and some curves have a hidden structure that turns their discrete logarithm into an easy problem. This chapter is about these dangers, and about the structure that helps: the pairing, which gives an exchange among three parties in one round and encryption to a name.

Three curves over $\mathbb{F}_{1019}$ run through the chapter. The prime curve $y^2 = x^3 - 3x + 41$ has 1021 points, a prime number, and stands for P-256. The supersingular curve $y^2 = x^3 + x$ has 1020 points and a pairing into $\mathbb{F}_{1019^2}$. The anomalous curve $y^2 = x^3 + 5x + 33$ has 1019 points, exactly $p$, and its discrete logarithm falls in a few steps. Every number of the examples comes from the Go package `examples/C9/curves`. @fig:eccp-running shows the points of the prime curve.

::: figure fig:eccp-running {fig=c9-eccp-running width=0.5}
The 1020 affine points of the prime curve $y^2 = x^3 - 3x + 41$ over $\mathbb{F}_{1019}$; with $O$ there are 1021 points. They look scattered, but they are symmetric about the dashed line, since $(x, y)$ and $(x, -y)$ are both points. The marked points are $G = (2, 166)$, $2G = (974, 532)$ and the public key $K = 437G = (678, 407)$ of @ex:eccp-invalid-curve.
:::

## Goals

After this chapter you can:

- name the curves in use, their equations, their orders and the key sizes that they match;
- explain why a receiver must check that a point lies on the curve, and count the queries of an attack that exploits a missing check;
- prove that the Edwards addition law has no exception when $d$ is not a square, and move between Edwards form, Montgomery form and the ladder;
- split a scalar multiple in two halves with an endomorphism;
- solve the discrete logarithm on a curve with $p$ points by a lift modulo $p^2$;
- compute the embedding degree of a group, and move a discrete logarithm into a finite field with the Weil pairing;
- use a modified pairing for the exchange of Joux and for the encryption scheme of Boneh and Franklin, and state their assumptions;
- describe the supersingular isogeny graph, the hash function of Charles, Goren and Lauter, and what the attack of 2022 broke.

## Prerequisites

From T4 you need the [[group-law-elliptic|group law]] of a curve in Weierstrass form (@thm:glaw-group-law), [[torsion-point|torsion]] and the filtration of @thm:tors-filtration, and [[reduction-of-curve|reduction]] modulo a prime (@thm:tors-reduction-injective). From the chapter on finite fields you need the [[hasse-bound|Hasse bound]] (@thm:ecff-hasse) and [[supersingular-curve|supersingular curves]] (@def:ecff-supersingular). From the chapter on cryptography you need the [[elliptic-discrete-logarithm|elliptic discrete logarithm]] (@def:eccr-dlp), the [[montgomery-ladder|Montgomery ladder]] (@alg:eccr-ladder), Pohlig and Hellman (@prop:eccr-pohlig-hellman) and the rho bound (@thm:eccr-rho-bound). From the chapter on isogenies you need [[isogeny|isogenies]], Vélu's formulas (@thm:isog-velu), the [[weil-pairing|Weil pairing]] (@def:isog-weil-pairing, @thm:isog-weil-properties) and Miller's algorithm (@alg:isog-miller). Section 7.8 uses the class number of @def:cmul-class-number. From A5 you need [[finite-field|finite fields]] (@thm:ffld-existence). From this volume you need the Diffie-Hellman problems of Chapter 6 (@def:dlgc-cdh, @def:dlgc-ddh), public key encryption of Chapter 5 and the random oracle of Chapter 4 (@def:hmsg-random-oracle). Points of a curve are written with sums, as in T4: $kP$ is the $k$-th multiple of $P$, and $O$ is the point at infinity.
