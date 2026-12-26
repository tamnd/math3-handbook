---
title: Summary
---

- A message authentication code gives a tag with a secret key (@def:hmsg-mac). It is unforgeable if no efficient adversary that asks for tags finds a valid tag of a new message; the strong form also counts a new tag of an old message (@def:hmsg-unforgeable). A replayed message with its old tag is not a forgery (@pit:hmsg-replay).
- A pseudorandom function is a code for messages of one block, with the loss $2^{-\ell}$ for tags of $\ell$ bits (@thm:hmsg-prf-mac). The chain of CBC-MAC fails for messages of different lengths (@prop:hmsg-cbc-mac-fails, @ex:hmsg-cbc-forgery).
- The polynomial code reads the message as a polynomial with a length block and evaluates it at a secret point. For one message, every adversary forges with probability at most $l/\lvert F \rvert$, whatever its time (@thm:hmsg-carter-wegman). Two tags with the same pad give the point (@prop:hmsg-nonce-reuse).
- A hash function is collision-resistant if no efficient adversary finds two inputs with the same value (@def:hmsg-collision-resistant). The birthday attack finds a collision of $\ell$ bits after about $1.25 \cdot 2^{\ell/2}$ evaluations (@prop:hmsg-birthday-attack), and the rho method needs almost no memory for it (@alg:hmsg-rho-collision).
- The Merkle-Damgård construction hashes texts of any length with a compression function, and it keeps collision resistance (@thm:hmsg-merkle-damgard). SHA-256 is built in this way (@alg:hmsg-sha256). Its chain can go on from the output, so $H(k \,\|\, m)$ is no code (@prop:hmsg-length-extension, @pit:hmsg-secret-prefix).
- HMAC hashes twice with two keys derived from one (@def:hmsg-hmac). It is unforgeable if the compression function is a good code and the keyed chain is weakly collision-resistant (@prop:hmsg-hmac). The sponge of SHA-3 keeps a capacity part of the state hidden, so it has no length extension (@def:hmsg-sponge).
- A Merkle tree commits to $2^D$ records with one root, and a proof for one record has $D$ values (@def:hmsg-merkle-tree, @alg:hmsg-merkle-tree). Two accepted proofs for different data at one index give a collision (@thm:hmsg-merkle-tree).
- In the random oracle model the hash function is a random function that all parties query (@def:hmsg-random-oracle). A proof may use unknown values, observe the queries and program the answers. A random oracle with a key is a pseudorandom function (@ex:hmsg-ro-prf), but SHA-256 with a key in front is no code, so the model is a heuristic.
- Authenticated encryption has chosen-plaintext security and unforgeable ciphertexts (@def:hmsg-authenticated). Encrypt-then-MAC with independent keys gives it, and it gives chosen-ciphertext security (@thm:hmsg-encrypt-then-mac). GCM is counter mode with a polynomial code over the field of $2^{128}$ elements (@alg:hmsg-gcm), and ChaCha20-Poly1305 joins a stream cipher with a polynomial code modulo the prime $2^{130} - 5$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathrm{Mac}_k(m)$ | the tag of the message $m$ under the key $k$ | @sec:hmsg-opening |
| $\mathrm{Vrfy}_k(m, t)$ | the check of a code: 1 if $t$ is a valid tag of $m$, else 0 | @sec:hmsg-opening |
| $\mathrm{Adv}^{\mathrm{prf}}_F(\mathcal{D})$ | the advantage of the distinguisher $\mathcal{D}$ against the keyed function $F$ | @sec:hmsg-opening |
| $P_m(x)$ | the message polynomial of $m$, with the length block | @sec:hmsg-carter-wegman |
| $(k, r)$ | the point and the pad of the polynomial code | @sec:hmsg-carter-wegman |
| $H^s$ | the hash function with the public key $s$ | @sec:hmsg-collisions |
| $h^s$ | a compression function with the public key $s$ | @sec:hmsg-merkle-damgard |
| $\mathrm{IV}$ | the fixed first chain value | @sec:hmsg-merkle-damgard |
| $z_i$ | the chain value after $i$ steps | @sec:hmsg-merkle-damgard |
| $\mathrm{pad}(L)$ | the bits that the construction appends to an input of $L$ bits | @sec:hmsg-merkle-damgard |
| $\mathrm{ipad}$ | the byte 36 repeated to one block, in HMAC | @sec:hmsg-hmac-sponge |
| $\mathrm{opad}$ | the byte 5c repeated to one block, in HMAC | @sec:hmsg-hmac-sponge |
| $r$ | the rate of a sponge | @sec:hmsg-hmac-sponge |
| $c$ | the capacity of a sponge | @sec:hmsg-hmac-sponge |
| $v_{j,k}$ | the value of node $k$ on level $j$ of a Merkle tree | @sec:hmsg-merkle-tree |
| $\pi_j$ | the value on level $j$ in the proof for one leaf | @sec:hmsg-merkle-tree |
| $J_0$ | the first counter block of GCM, made from the nonce | @sec:hmsg-authenticated |
| $H$ | the point $E_K(0^{128})$ of the code of GCM | @sec:hmsg-authenticated |
