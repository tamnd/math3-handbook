---
title: Summary
---

- A stream cipher adds a pad $G(k)$ that is computed from a short key. It is secure for one message if $G$ is a secure pseudorandom generator (@prop:symc-stream-secure). A second message under the same pad gives $m \oplus m'$ (@eq:symc-two-time), so each message needs a new nonce. ChaCha20 mixes its state with sums, xors and rotations (@alg:symc-chacha20).
- In the game with chosen plaintexts the adversary orders ciphertexts (@def:symc-cpa). Encryption without random choices fails there (@prop:symc-deterministic). One pair is as good as $q$ pairs, up to the factor $q$ (@prop:symc-many).
- A pseudorandom function at a random input gives CPA security, with the loss $q(q-1)/2^{n+1}$ (@thm:symc-prf-encryption). An attack comes near this loss (@ex:symc-collision).
- AES has ten rounds of four steps for a key of 128 bits (@alg:symc-aes). Its S-box spreads each difference, with no entry above 4 (@prop:symc-sbox). Its matrix has branch number 5 (@prop:symc-mixcolumns).
- Encryption of each block by itself shows equal blocks (@ex:symc-ecb). Counter mode and CBC mode have CPA security with a loss of order $\sigma^2/2^n$ (@thm:symc-ctr, @thm:symc-cbc). So a block of 64 bits is too short (@ex:symc-sizes).
- With chosen ciphertexts the adversary also asks for decryptions (@def:symc-cca). No cipher that only adds a pad passes (@prop:symc-malleable). One bit of answer about the padding decrypts a CBC block in about 2056 queries (@alg:symc-padding-oracle).
- DES ended because its key has only 56 bits. Encryption with two keys costs the adversary $2^{\kappa+1}$ calls and a large table, not $2^{2\kappa}$ calls (@prop:symc-double). Quantum search halves the exponent, so a key of 256 bits is the careful choice.
- Differential cryptanalysis follows a difference through the rounds, since the round keys drop out (@alg:symc-differential). It needs about $1/p$ pairs for a trail of probability $p$.
- Each trail over four rounds of AES has at least 25 active S-boxes, so its probability is at most $2^{-150}$ (@prop:symc-active-boxes).
- A column and its image under MixColumns form a codeword of an MDS code of length 8. Its minimum distance 5 is the branch number (@prop:symc-branch-code).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $G(k)$ | the pad that a generator $G$ makes from the key $k$ | @sec:symc-opening |
| $x \lll s$ | the rotation of a word of 32 bits by $s$ places | @sec:symc-opening |
| $F_k$ | a keyed function, here a pseudorandom function with the key $k$ | @sec:symc-cpa |
| $\mathcal{D}^{F}$ | a distinguisher that may ask for values of $F$ | @sec:symc-cpa |
| $n$, $\kappa$ | the block length and the key length of a block cipher | @sec:symc-aes |
| $E_k$ | the permutation of the blocks that a block cipher $E$ gives for the key $k$ | @sec:symc-aes |
| $M$ | the matrix of MixColumns | @sec:symc-aes |
| $S$ | an S-box | @sec:symc-aes |
| $\mathrm{wt}(u)$ | the number of nonzero entries of $u$ | @sec:symc-aes |
| $c_1 \,\|\, c_2$ | two words written one after the other | @sec:symc-modes |
| $\nu$, $t$ | the lengths of the nonce and of the counter in counter mode, with $\nu + t = n$ | @sec:symc-modes |
| $\sigma$ | the number of blocks of all messages together | @sec:symc-modes |
| $\bot$ | the answer of $\mathrm{Dec}$ to a word that is no correct ciphertext | @sec:symc-cca |
| $D_S(a, b)$ | the number of $x$ with $S(x \oplus a) \oplus S(x) = b$ | @sec:symc-differential |
