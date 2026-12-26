---
title: Hash functions and message authentication
---

A bank gets the line `PAY 100 EUR TO BOB`, encrypted in counter mode with a key that only the bank and its customer know. The adversary does not know the key and cannot read the line. But it knows the format, and it adds $\texttt{31} \oplus \texttt{39} = \texttt{08}$, the xor of the codes of the digits 1 and 9, to the byte of the digit 1 in the ciphertext. The bank decrypts and reads `PAY 900 EUR TO BOB`. Chapter 3 showed this attack on counter mode. The bank needs a second check: a short tag, computed from the message with a secret key, that the adversary cannot make for a changed message.

This chapter builds such tags. The first ones come from pseudorandom functions and from polynomials over a finite field, and the proofs are short. Long messages need a second tool, a hash function: a public function that sends a text of any length to 256 bits, such that nobody can find two texts with the same value. The chapter defines this property, shows that about $2^{128}$ steps break it for every function of 256 bits, and builds hash functions from a fixed function on short blocks. Then it treats trees of hashes, the random oracle model, which is used in many later proofs, and the joint tool of encryption and authentication that modern protocols use for each record they send (@fig:hmsg-aead).

::: figure fig:hmsg-aead {fig=c9-hmsg-aead width=0.95}
Encryption with authentication, the goal of this chapter. The sender puts a secret key $k$, a number $N$ that it never uses twice, a header $A$ that travels in clear, and the message $m$ into one algorithm $\mathrm{Enc}$. It sends $N$, $A$, the ciphertext $c$ and a short tag $t$ over an open channel. The receiver puts them with the same key into $\mathrm{Dec}$ and gets $m$ back. If anybody changed $N$, $A$, $c$ or $t$ on the way, it gets the sign $\bot$ for rejection instead, except with negligible probability. Section 4.8 builds such schemes.
:::

## Goals

After this chapter you can:

- define a message authentication code and its security under chosen messages, and prove it for a pseudorandom function on short messages;
- forge a tag of CBC chaining on messages of different lengths;
- compute a polynomial code over a finite field, bound its error by the number of roots, and find its key when a nonce repeats;
- define collision resistance, and compute the cost of the birthday attack with and without memory;
- prove that the construction of Merkle and Damgård keeps collision resistance, and explain the length extension attack;
- describe HMAC and the sponge of SHA-3, and say which hash functions are broken;
- build a Merkle tree, check a proof of membership, and turn a false proof into a collision;
- say what a proof in the random oracle model shows and what it does not show;
- combine a cipher and a code into authenticated encryption, and prove that encrypt-then-MAC gives security under chosen ciphertexts.

## Prerequisites

From Chapter 1 you need security games and the advantage (@def:secd-game, @def:secd-advantage), efficient adversaries and negligible functions (@def:secd-efficient, @def:secd-negligible), reductions (@def:secd-reduction) and the difference lemma (@lem:secd-difference). From Chapter 2 you need pseudorandom functions (@def:owfn-prf), and Section 4.1 states their definition again. From Chapter 3 you need security under chosen plaintexts and chosen ciphertexts, block ciphers, and counter mode and cipher block chaining. From A4 you need the bound on the number of roots of a polynomial (@prop:idom-roots), and from A5 the [[finite-field|finite fields]] (@def:ffld-finite-field). From D1 you need the birthday problem (@prop:birthday), and from T1 the rho method (@alg:prt-pollard-rho).
