---
title: SLH-DSA
---

Chapter 8 built signatures from a hash function only: Lamport's scheme for one message (@def:dsig-lamport), Winternitz chains that make it shorter (@alg:dsig-winternitz), and a Merkle tree of one-time keys for many messages (@thm:dsig-merkle-many). The tree has one weak point. The signer must keep a counter and never use a key twice. FIPS 205 removes the counter [@fips205]. Its scheme picks the key from the hash of the message, among so many keys that a repeat is rare, and it puts at the bottom a scheme that survives a few repeats. NIST states that its security "relies on the presumed difficulty of finding preimages for hash functions as well as several related properties of the same hash functions". The generic quantum search of @sec:pqcs-opening applies to these problems, as to every search.

## Chains and trees

FIPS 205 uses Winternitz chains with the base $w = 16$ and hashes of $n$ bytes, where $n = 16$, $24$ or $32$. In @alg:dsig-winternitz this gives $L_1 = 8n/4 = 2n$ digits for the message and $L_2 = 3$ for the checksum, since $2n \cdot 15 \le 960 < 16^3$. So a one-time key has
$$ \mathrm{len} = 2n + 3 $$ {#eq:pqcs-len}
chains, and a one-time signature has $\mathrm{len} \cdot n$ bytes. Each step of each chain is the hash with a public seed and an address that names the chain and the step, so the steps are different functions, as Chapter 8 asks.

A tree of height $h'$ hashes the public keys of $2^{h'}$ such one-time keys into a Merkle tree (@def:hmsg-merkle-tree). A signature with one of its leaves is a one-time signature and the path of $h'$ hashes to the root. It has $(\mathrm{len} + h') \, n$ bytes. FIPS 205 calls this tree XMSS.

::: definition def:pqcs-hypertree (Hypertree)
Let $d \ge 1$ and $h' \ge 1$, and put $h = d h'$. A hypertree of $d$ layers is a family of trees of height $h'$ as above. Layer $d - 1$ has one tree, whose root is the public key. Layer $j < d - 1$ has $2^{(d - 1 - j) h'}$ trees. The root of tree $i$ in layer $j$ is signed by the one-time key at leaf $i \bmod 2^{h'}$ of tree $\lfloor i / 2^{h'} \rfloor$ in layer $j + 1$. The $2^h$ leaves of layer 0 sign the values of the scheme. Let a value be signed at the leaf $\ell$ of tree $i$ in layer 0. Its hypertree signature is the list of the $d$ tree signatures on the path from that leaf up to the public key.
:::

A hypertree signature has $(h + d \cdot \mathrm{len}) \, n$ bytes: $d$ one-time signatures and $d$ paths of $h'$ hashes. The trees are never stored. All secret values come from one seed, and the signer computes the $d$ trees on the path each time. That costs $d \cdot 2^{h'}$ one-time public keys per signature. The sets with the letter s, for small, have $d = 7$ or $8$ and large trees, and the sets with f, for fast, have many small trees. For the set 128s this is $7 \cdot 2^9 = 3584$ one-time keys, for 128f it is $22 \cdot 2^3 = 176$. @fig:pqcs-hypertree shows a small hypertree.

::: figure fig:pqcs-hypertree {fig=c9-pqcs-hypertree width=1.0}
A hypertree with $d = 3$ layers of trees of height $h' = 2$, so 1, 4 and 16 trees and $2^6 = 64$ leaves at the bottom. The marked path goes through leaf 1 of the top tree, leaf 2 of tree 1 in layer 1, and leaf 1 of tree $1 \cdot 4 + 2 = 6$ in layer 0. That leaf signs the public key of a FORS key, here with three trees. The standards use $d$ from 7 to 22.
:::

## A key for a few messages

The leaves of layer 0 do not sign the message. Each of them signs the public key of a scheme that can sign a few messages with one key.

::: definition def:pqcs-fors (FORS)
Let $k$, $a$ and $n$ be positive integers and $t = 2^a$. A FORS key, for forest of random subsets, has $k t$ secret values $x_{i,j}$ of $n$ bytes, for $0 \le i < k$ and $0 \le j < t$. The hashes of $x_{i,0}, \dots, x_{i,t-1}$ are the leaves of a Merkle tree $T_i$ with root $r_i$, and the public key is the hash of $(r_0, \dots, r_{k-1})$. A message is a string of $k a$ bits, read as $k$ numbers $b_0, \dots, b_{k-1}$ of $a$ bits each.
:::

::: algorithm alg:pqcs-fors (Signing and checking with FORS)
1. sign the numbers $b_0, \dots, b_{k-1}$: for each $i$, output $x_{i, b_i}$ and the path of $a$ hashes from leaf $b_i$ of $T_i$ to its root
2. check: for each $i$, hash the value $x_{i, b_i}$ and go up the path to a root $r'_i$
3. $\quad$ hash $(r'_0, \dots, r'_{k-1})$ and compare the result with the public key
:::

A FORS signature has $k(1 + a) \, n$ bytes. Inside SLH-DSA the last step does not compare: the computed key is the value that the hypertree signature must sign, and the check of that signature decides. A FORS key is a **few-time signature** scheme: a second signature with the same key does not break it at once, and the danger grows with each signature. FIPS 205 says that its security "degrades gradually as the number of signatures increases".

A rough count shows why. After $r$ signatures on uniform messages, one tree $T_i$ has shown at most $r$ of its $t$ secret values. A forger who uses only shown values can sign a new uniform message only if each $b_i$ hits a shown value, which has probability at most $(r/t)^k$. For the set 128s, with $k = 14$ and $a = 12$, this is $2^{-168}$ for $r = 1$ and $2^{-126}$ for $r = 8$. A forger may also try many messages, or find a second value with the same hash. @exr:pqcs-fors-count asks for the exact law.

## The scheme

The signature scheme of FIPS 205 is **SLH-DSA**. A signature is a FORS signature on part of a randomized digest of the message and a hypertree signature on the FORS public key, and the rest of the digest chooses the FORS key. A secret key has four values of $n$ bytes: the seed of all secret values, a key for a pseudorandom function, a public seed and the root of the top tree. The public key is the public seed and the root, $2n$ bytes. To sign a message $M$:

1. compute a randomizer $R$ of $n$ bytes from the key of the pseudorandom function, fresh random bytes and $M$;
2. hash $R$, the public key and $M$ to a digest, and cut it into a message of $k a$ bits for FORS, a tree index of $h - h'$ bits and a leaf index of $h'$ bits;
3. sign the message of $k a$ bits with the FORS key at that leaf of layer 0;
4. compute the public key of this FORS key from its signature, and sign it with the hypertree;
5. output $R$, the FORS signature and the hypertree signature.

The checker recomputes the digest from $R$, the FORS public key from the FORS signature, and the root from the hypertree signature, and compares the root with the public key. The signer keeps no state: the leaf comes from the digest, and the same message with the same $R$ always takes the same leaf. A key pair has $2^h$ FORS keys, from $2^{63}$ to $2^{68}$. NIST designed the parameter sets for at most $2^{64}$ signatures per key [@fips205]. With $2^{64}$ signatures and $2^{63}$ FORS keys, a FORS key is used twice on the mean. This is the reason for the few-time scheme at the bottom.

::: proposition prop:pqcs-slh-sizes (The size of a signature)
A signature of SLH-DSA with the parameters $n$, $h$, $d$, $a$, $k$ and $w = 16$ has
$$ \big(1 + k(1 + a) + h + d \cdot \mathrm{len}\big) \, n \quad \text{bytes, with } \mathrm{len} = 2n + 3 . $$ {#eq:pqcs-slh-size}
For the six parameter sets of FIPS 205 this gives the sizes in the last column of the table below.
:::

The proof is @exr:pqcs-slh-sizes.

| set | $n$ | $h$ | $d$ | $h'$ | $a$ | $k$ | public key | signature |
|---|---|---|---|---|---|---|---|---|
| 128s | 16 | 63 | 7 | 9 | 12 | 14 | 32 | 7856 |
| 128f | 16 | 66 | 22 | 3 | 6 | 33 | 32 | 17088 |
| 192s | 24 | 63 | 7 | 9 | 14 | 17 | 48 | 16224 |
| 192f | 24 | 66 | 22 | 3 | 8 | 33 | 48 | 35664 |
| 256s | 32 | 64 | 8 | 8 | 14 | 22 | 64 | 29792 |
| 256f | 32 | 68 | 17 | 4 | 9 | 35 | 64 | 49856 |

The parameters and sizes are those of Table 2 of FIPS 205, in bytes. The sets of 128, 192 and 256 bits are in the categories 1, 3 and 5 of @sec:pqcs-opening. Each set exists with SHA-2 and with SHAKE, so there are 12 sets in all.

::: example ex:pqcs-slh-128s (A signature of SLH-DSA-128s, term by term)
For the set 128s, $n = 16$, so $\mathrm{len} = 35$ by @eq:pqcs-len. The randomizer $R$ has 16 bytes. The FORS signature has $k = 14$ secret values and 14 paths of $a = 12$ hashes, so $14 \cdot 13 \cdot 16 = 2912$ bytes. The hypertree signature has $d = 7$ one-time signatures of $35 \cdot 16 = 560$ bytes and 7 paths of 9 hashes, together $(63 + 7 \cdot 35) \cdot 16 = 4928$ bytes. The sum is $16 + 2912 + 4928 = 7856$ bytes. The public key has 32 bytes. The digest holds $14 \cdot 12 = 168$ bits for FORS, $63 - 9 = 54$ bits for the tree and 9 bits for the leaf.
:::

The signatures are large. A Schnorr signature (@def:dsig-schnorr) sent as the pair $(e, s)$ of two numbers modulo a prime of 256 bits has 64 bytes, and the smallest set of SLH-DSA needs 7856. The public keys of 32 to 64 bytes are the smallest of the three standards. The scheme rests on the hash function only, not on lattices. When NIST chose SPHINCS+, the scheme behind FIPS 205, it called it "valuable as a backup" for this reason: it is based on a different math approach than the other choices [@nistpqc2022].

::: check chk:pqcs-slh
1. How many chains has a one-time key of the set 256s, and how many bytes has its signature?
2. In @fig:pqcs-hypertree, which tree of layer 0 does the leaf 3 of tree 2 in layer 1 sign?
3. Why can a FORS key be used more than once, while a Winternitz key cannot?
:::
