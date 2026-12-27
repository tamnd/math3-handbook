---
title: Summary
---

- The formulas of the group law do not contain the coefficient $b$. So a receiver that multiplies a point off its curve computes on another curve, and small groups there give the key modulo small primes (@prop:eccp-invalid-curve, @alg:eccp-invalid-curve). A receiver must test that each point lies on its curve, is not $O$ and, with a cofactor, has the right order.
- On an Edwards curve $E_d$ with a nonsquare $d$, one formula adds all pairs of points, equal or not (@thm:eccp-edwards-complete). The map $\psi$ to Montgomery form is an isomorphism, and on that form the first coordinates of $P + Q$, $P - Q$ and $2P$ follow from those of $P$, $Q$ and $P - Q$ (@prop:eccp-montgomery-form). This gives the ladder, with the same steps for every key.
- A window form with odd digits saves additions (@eq:eccp-wnaf). On $y^2 = x^3 + b$ with $p \equiv 1 \pmod 3$, the map $\phi(x, y) = (\beta x, y)$ acts as a multiplication by $\lambda$, and a short basis of the lattice $\Lambda$ splits $k$ into two halves of about $\sqrt{n}$ (@prop:eccp-glv).
- A curve over $\mathbb{F}_p$ with exactly $p$ points is anomalous. After a lift to $\mathbb{Q}$, the map $\psi$ from the points to $\mathbb{F}_p$ is a homomorphism, and a logarithm becomes a division (@thm:eccp-anomalous, @alg:eccp-smart). The cost is $O(\log p)$ operations modulo $p^2$.
- The Weil pairing maps a group of prime order $n$ injectively into $\mu_n \subseteq \mathbb{F}_{p^k}^\times$, where $k$ is the embedding degree (@def:eccp-embedding-degree, @thm:eccp-mov). For a small $k$, the logarithm on the curve becomes a logarithm in a finite field, where index calculus works (@alg:eccp-mov). Supersingular curves have $k = 2$ (@prop:eccp-supersingular-degree), and a random curve usually has a large $k$ (@fig:eccp-degrees).
- A distortion map turns $e_n$ into a symmetric pairing $\hat{e}$ on one group with $\hat{e}(P, P) \ne 1$ (@def:eccp-distortion, @prop:eccp-modified-pairing). With it the decisional Diffie-Hellman problem is easy, but the bilinear problem may still be hard (@def:eccp-bdh). Three parties agree on one key in one round (@prop:eccp-joux).
- In the scheme of Boneh and Franklin a name is a public key, and an authority gives the secret key $sQ_{id}$ (@def:eccp-ibe, @eq:eccp-bf). In the random oracle model it is secure under chosen plaintexts if the bilinear assumption holds, with a loss of the factor $e(q_E + 1)q_H$ (@thm:eccp-boneh-franklin). Real pairings use curves with a small embedding degree and a large prime subgroup, such as BLS12-381 with $k = 12$ (@eq:eccp-bls12).
- Walks of 2-isogenies on supersingular curves give a hash, and a collision gives an endomorphism of the start curve that is not an integer (@alg:eccp-cgl, @prop:eccp-cgl). SIDH published images of torsion points, and the attack of 2022 used them to recover the secret. CSIDH and SQIsign publish no such points, and the hardness of their problems is an assumption as of 2026.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $E'$, $b'$ | a curve $y^2 = x^3 + ax + b'$ that differs from $E$ only in $b$ | @sec:eccp-opening |
| $E_d$ | the Edwards curve $x^2 + y^2 = 1 + dx^2y^2$ | @sec:eccp-edwards |
| $M_{A,B}$ | the Montgomery curve $Bv^2 = u^3 + Au^2 + u$ | @sec:eccp-edwards |
| $u(P)$ | the first coordinate of a point $P \ne O$ of a Montgomery curve | @sec:eccp-edwards |
| $(X : Z)$ | the projective first coordinate of the ladder | @sec:eccp-edwards |
| $n \operatorname{mods} 2^w$ | the residue of $n$ modulo $2^w$ in $(-2^{w-1}, 2^{w-1})$ | @sec:eccp-endomorphisms |
| $\beta$ | an element of order 3 in $\mathbb{F}_p$ | @sec:eccp-endomorphisms |
| $\phi$ | the endomorphism $(x, y) \mapsto (\beta x, y)$ of $y^2 = x^3 + b$, and in Section 7.6 the distortion map $(x, y) \mapsto (-x, iy)$ of $y^2 = x^3 + x$ | @sec:eccp-endomorphisms |
| $\Lambda$ | the lattice of the pairs $(a, b)$ with $a + b\lambda \equiv 0 \pmod n$ | @sec:eccp-endomorphisms |
| $\tilde{E}$, $\tilde{P}$ | a curve over $\mathbb{F}_p$ and a point on it, with lifts $E$ and $P$ over $\mathbb{Q}$ | @sec:eccp-anomalous |
| $E(p)$ | the kernel of reduction modulo $p$ of a curve $E$ over $\mathbb{Q}$ | @sec:eccp-anomalous |
| $t$ | the parameter $x/y$ of a point of the kernel of reduction | @sec:eccp-anomalous |
| $\psi_P$ | the value $(t(pP)/p) \bmod p$ that the algorithm computes | @sec:eccp-anomalous |
| $k$ | the embedding degree of a curve with respect to a prime $n$ | @sec:eccp-mov |
| $e_n$ | the Weil pairing on $E[n]$ | @sec:eccp-mov |
| $\mu_n$ | the group of $n$-th roots of 1 | @sec:eccp-mov |
| $\hat{e}$ | the modified pairing $e_n(Q, \phi(R))$ | @sec:eccp-pairings |
| $\mathbb{G}$ | the group of prime order $q$ of a pairing group generator, written additively | @sec:eccp-pairings |
| $\mathbb{G}_T$ | the target group of a pairing, written multiplicatively | @sec:eccp-pairings |
| $\mathrm{Adv}_{\mathrm{BDH}}$ | the advantage of an algorithm for the bilinear Diffie-Hellman problem | @sec:eccp-pairings |
| $s$ | the master key of the authority in identity-based encryption | @sec:eccp-ibe |
| $P_{pub}$ | the public point $sP$ of the authority | @sec:eccp-ibe |
| $H_1$ | the hash function from strings to points in the scheme of Boneh and Franklin | @sec:eccp-ibe |
| $Q_{id}$ | the point $H_1(id)$ of an identity | @sec:eccp-ibe |
| $d_{id}$ | the secret key $sQ_{id}$ of an identity | @sec:eccp-ibe |
| $q_E$ | the number of key requests of an adversary | @sec:eccp-ibe |
| $q_H$ | the number of queries of an adversary to $H_2$ | @sec:eccp-ibe |
| $\chi$ | the parameter of a curve of the family BLS12 | @sec:eccp-ibe |
| $r$ | the prime order of the large subgroup of a curve of the family BLS12 | @sec:eccp-ibe |
| $h$ | the cofactor of a curve of the family BLS12 | @sec:eccp-ibe |
| $j(E)$ | the $j$-invariant of a curve, the output of the hash | @sec:eccp-isogenies |
| $\ell_A^{e_A}$, $\ell_B^{e_B}$ | the degrees of the secret isogenies in SIDH | @sec:eccp-isogenies |
