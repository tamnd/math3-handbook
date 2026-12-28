---
title: Summary
---

- A public-key scheme has a public key $pk$ for encryption and a secret key $sk$ for decryption (@def:rsac-public-key-encryption). Its security is defined by the games with chosen plaintexts and chosen ciphertexts (@def:rsac-pke-security). The adversary has $pk$, so it can encrypt by itself, and a scheme without random choices fails (@prop:rsac-deterministic). One challenge is as good as $t$ challenges, up to the factor $t$ (@prop:rsac-one-message).
- A key encapsulation mechanism sends a fresh key, and a symmetric cipher carries the message under that key (@def:rsac-kem). The pair is CCA-secure when both halves are, with the loss of @eq:rsac-hybrid-bound (@thm:rsac-hybrid).
- If $ed \equiv 1 \pmod{\lambda_C(N)}$, then $x \mapsto x^e$ is a permutation of $\mathbb{Z}/N\mathbb{Z}$ with the inverse $y \mapsto y^d$ (@lem:rsac-carmichael). The RSA assumption says that this permutation is hard to invert at a uniform unit without $d$ (@def:rsac-rsa-problem). Finding $d$ is as hard as factoring $N$: the pair $e, d$ gives the factors in at most two rounds of @alg:rsac-factor-from-d on average (@thm:rsac-factor-from-d).
- Textbook RSA, $c = m^e \bmod N$, fails in both games: it makes no random choices, it shows the Jacobi symbol of $m$, and it is malleable (@prop:rsac-textbook-fails). With $e = 3$, one message sent to three users is found with the Chinese remainder theorem and a cube root (@prop:rsac-broadcast).
- If $q < p < 2q$ and $d < N^{1/4}/3$, then $k/d$ is a convergent of $e/N$, where $ed = 1 + k\varphi(N)$ (@thm:rsac-wiener), so the public key gives $d$ and the factors (@alg:rsac-wiener). Coppersmith's method finds the small roots of a polynomial modulo $N$ (@prop:rsac-coppersmith), so with $e = 3$ a message with a known form and less than a third of its bits unknown is not protected.
- The RSA mechanism encrypts a uniform unit $x$ as $c = x^e \bmod N$ and takes the key $H(x)$. With a random oracle $H$ it is CCA-secure, with no loss: an adversary gives an algorithm for the RSA problem with at least its advantage (@thm:rsac-rsa-kem). OAEP pads a message with $k_1$ zeros and $k_0$ random bits through two rounds with the oracles $G$ and $H$ (@eq:rsac-oaep). RSA-OAEP is CCA-secure in the random oracle model under the RSA assumption, with a bound that loses a square (@prop:rsac-oaep).
- The padding of PKCS #1 v1.5 is not secure under chosen ciphertexts. An oracle that says only whether a ciphertext decrypts to a block $\texttt{00 02} \ldots$ of the right form gives the whole block, by @alg:rsac-bleichenbacher. A receiver must give no such answer; OAEP and the RSA mechanism of @thm:rsac-rsa-kem are built with proofs that cover every query.
- For squaring modulo $N = pq$, a square root of a uniform square gives a factor with probability at least $\frac12$ (@thm:rsac-rabin). The same reduction breaks the Rabin cryptosystem with decryption queries: each query gives the factors with probability at least $\frac12$ (@pit:rsac-rabin-cca).
- The Goldwasser-Micali scheme encrypts a bit as $z^b x^2 \bmod N$ (@def:rsac-goldwasser-micali). It is CPA-secure under the quadratic residuosity assumption: an adversary gives a distinguisher with half its advantage (@thm:rsac-goldwasser-micali).
- The quadratic sieve collects smooth values $Q(x) = x^2 - N$ and combines them into a congruence $X^2 \equiv Y^2 \pmod N$ by linear algebra modulo 2 (@alg:rsac-quadratic-sieve). Its heuristic time is $L(N)^{1 + o(1)}$. The number field sieve is faster, with the exponent $(\ln N)^{1/3} (\ln \ln N)^{2/3}$ of @eq:rsac-nfs-cost.
- The order of a uniform unit gives a factor of $N$ with probability at least $\frac12$ (@prop:rsac-order-factoring). Shor's algorithm finds orders on a quantum computer in polynomial time, so such a computer would factor $N$ and break RSA.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $(\mathrm{Gen}, \mathrm{Enc}, \mathrm{Dec})$ | a public-key encryption scheme, with its algorithms for keys, encryption and decryption | @sec:rsac-opening |
| $pk$ | the public key of a public-key encryption scheme | @sec:rsac-opening |
| $sk$ | the secret key of a public-key encryption scheme | @sec:rsac-opening |
| $\mathcal{M}_{pk}$ | the finite set of messages that the public key $pk$ fixes | @sec:rsac-opening |
| $(\mathrm{Gen}, \mathrm{Encaps}, \mathrm{Decaps})$ | a key encapsulation mechanism, with its algorithms for keys, encapsulation and decapsulation | @sec:rsac-hybrid |
| $\mathrm{GenRSA}$ | the key generator of RSA, which outputs a modulus $N = pq$ and exponents $e$ and $d$ | @sec:rsac-assumption |
| $G, H$ | the two random oracles of OAEP, with $k_0$ and $k - k_0$ input bits, where $k_0$ is the number of random bits | @sec:rsac-padding |
| $B$ | the number $256^{k-2}$ for a modulus of $k$ bytes, in the attack on the padding of PKCS #1 v1.5 | @sec:rsac-padding |
| $J_N$ | the set of units modulo $N$ with Jacobi symbol $1$ | @sec:rsac-rabin |
| $QR_N$ | the set of squares among the units modulo $N$ | @sec:rsac-rabin |
| $Q(x)$ | the value $x^2 - N$ of the quadratic sieve at $x$ | @sec:rsac-factoring |
| $L(N)$ | the function $\exp(\sqrt{\ln N \, \ln \ln N})$ in the cost of factoring $N$ | @sec:rsac-factoring |
