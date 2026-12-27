---
title: Where things stand
---

The three standards of August 2024 are only a start. Keys and messages grow, the schemes are young, and NIST is still at work on more. This section tells how the new schemes enter the protocols of today, what is still in the pipeline at NIST, and what a reader should watch for. The state of each standard is that of the pages of NIST on 26 December 2026.

## Two key exchanges at once

A key exchange from a KEM (@def:rsac-kem) is simple. The client makes a fresh key pair and sends the public key. The server encapsulates a key to it and sends the ciphertext back. Both sides now hold the same shared secret, and the key pair is thrown away after the run, which gives forward secrecy as in @def:dsig-forward-secrecy.

But a scheme that is a few years old may fall to an ordinary computer. This has happened in the competition itself, and two cases stand out. Rainbow, a finalist for signatures, lost its secret key at the level of category 1 to an attack of a little over two days on one laptop, and NIST did not select it [@beullens2022; @nistir8413]. SIKE, a candidate of the fourth round [@nistir8545], was built on the key exchange SIDH, and Castryck and Decru found a classical attack that recovers the secret key of SIDH [@castryckdecru2023]. So the first deployments do not replace the old exchange. They run the old one and the new one side by side.

A **hybrid key exchange** runs two key exchanges in the same messages and derives the session keys from both shared secrets. The aim is that the session keys stay secret if at least one of the two exchanges is secure.

The reason is short when the key derivation is a random oracle $F$ applied to the pair $(K_1, K_2)$ of the two secrets and the transcript. Say that the adversary cannot compute $K_2$, apart from a negligible probability. The value $F(K_1, K_2, \dots)$ is uniform and independent of all else, unless the adversary asks $F$ at a point with the right $K_2$. With $q$ queries, and each query right with probability at most $\epsilon$, this has probability at most $q \epsilon$ by the union bound. So the session key is pseudorandom even if $K_1$ is known to the adversary. In TLS the derivation is HKDF, not a random oracle, and the proofs for it take more work; this sketch only shows the idea.

TLS 1.3 has such a group, X25519MLKEM768 [@rfc10024]. The shape of the handshake is that of Chapter 8: one message from the client with its share and one answer from the server.

1. The share of the client is the encapsulation key of ML-KEM-768, of 1184 bytes, followed by the X25519 share of 32 bytes. It has 1216 bytes.
2. The share of the server is the ciphertext of ML-KEM-768, of 1088 bytes, followed by the X25519 share of 32 bytes. It has 1120 bytes.
3. The shared secret is the secret of ML-KEM, of 32 bytes, followed by the secret of X25519, of 32 bytes. It has 64 bytes and goes into the key schedule of TLS 1.3 in the place of the secret $g^{ab}$ of the old exchange.

The ML-KEM part comes first both in the shares and in the secret. The RFC says that it puts the ML-KEM secret first so that the derivation of keys meets the rules of NIST when the ML-KEM part is the approved scheme [@rfc10024, Section 5]. The guidance of NIST on KEMs, SP 800-227 of September 2025, has a section on such combinations of a post-quantum and a classical scheme [@sp800227].

The cost is in bytes. An exchange with only X25519 sends 32 bytes each way. The hybrid sends about 1.2 kilobytes each way. @fig:pqcs-sizes shows these sizes beside those of the signatures.

::: figure fig:pqcs-sizes {fig=c9-pqcs-sizes width=1.0}
The sizes in bytes of public values and the values sent back, on a logarithmic scale. For each scheme the light bar is the public key or the public value, and the dark bar is the reply of the other side or the signature. The numbers of ML-KEM, ML-DSA and SLH-DSA are those of FIPS 203, 204 and 205 [@fips203; @fips204; @fips205]. X25519 sends 32 bytes each way [@rfc10024], an Ed25519 signature has 64 bytes [@rfc8032], and the public key of RSA-3072 is counted as its modulus of 384 bytes.
:::

The signatures cost more than the exchange. A TLS server sends a chain of certificates (@def:dsig-certificate) with a public key and a signature in each certificate, and one more signature on the transcript. With ML-DSA-44 each public key has 1312 bytes and each signature 2420, against 32 and 64 for Ed25519. A chain of two certificates with a signature on the transcript holds two public keys and three signatures. With ML-DSA-44 that is $2 \cdot 1312 + 3 \cdot 2420 = 9884$ bytes, against $2 \cdot 32 + 3 \cdot 64 = 256$ bytes with Ed25519. This is one reason why the exchange moves first and the signatures later: an exchange must be safe today against a recording, while a signature must only be safe at the time of its check.

## What NIST is still doing

**Falcon.** NIST chose Falcon for signatures in July 2022, beside Dilithium and SPHINCS+, for applications that need smaller signatures than Dilithium gives. Like Dilithium and Kyber, it is built on structured lattices [@nistpqc2022]. The standard will be FIPS 206. At the conference of NIST in September 2025 its planned name was FN-DSA, and NIST said that the initial public draft would come soon [@perlner2025]. On the page of the process, updated on 14 December 2026, NIST still lists FIPS 206 as "in development" [@nistpqcprocess2026].

**HQC.** On 11 March 2025 NIST chose HQC, a KEM from error-correcting codes, as a backup for ML-KEM, "based on different math" [@nisthqc2025]. NIST planned a draft standard in about a year and a final standard in 2027. On 14 December 2026 the project page of NIST says of Falcon and HQC that "that process is underway" [@nistpqc2026]. @sec:pqcs-link-d5 gives the idea of schemes from codes.

**More signatures.** NIST also runs a second process for more signature schemes. In May 2026 it moved nine of them to a third round: FAEST, HAWK, MAYO, MQOM, QR-UOV, SDitH, SNOVA, SQIsign and UOV [@nistir8610].

**Fewer signatures per key.** The sets of FIPS 205 allow $2^{64}$ signatures per key. The draft SP 800-230 of April 2026 adds six sets of SLH-DSA with smaller signatures and faster checks, for keys that sign at most $2^{24}$ messages [@sp800230ipd]. The draft says that these sets are not approved for general use. Its comment period closed in June 2026.

## What to watch for

A reader who uses these schemes should watch three things.

New attacks come first. Rainbow and SIDH show that a scheme can look fine for years and then fall in one paper. The schemes of the three standards have had more study, but the study goes on. The parameter sets have a margin, and the categories of @sec:pqcs-opening say what each set must reach. A hybrid exchange protects against a sudden break of one of the two parts.

Side channels come next. A correct scheme can leak its key through time, power or faults in a careless program. The schemes of lattices draw noise and reject values, and their programs must not let the time depend on secret values. @sec:pqcs-fo showed what one bit of information can do: a decapsulation that tells whether the second encryption failed gives the adversary the oracle that the transform takes away. FIPS 203 calls the result of that comparison secret data that must be destroyed, and it does not permit its output in any form [@fips203].

The size of messages comes last. A protocol that was built for keys of 32 bytes may break on keys of 1200 bytes, for example when a message no longer fits in one packet. Such problems are of engineering, not of mathematics, but they decide how fast the change goes.

::: check chk:pqcs-next
1. Why does a hybrid key exchange put both shared secrets into the key derivation, and not only the post-quantum one?
2. How many bytes do the two shares of X25519MLKEM768 have together, and how many of them come from X25519?
3. Which of Falcon and HQC is a signature scheme, and which mathematics is each built on?
:::
