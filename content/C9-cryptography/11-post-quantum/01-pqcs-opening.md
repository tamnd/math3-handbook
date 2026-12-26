---
title: Why now
---

Chapters 5 to 8 built public-key schemes. Apart from the signatures made only from hash functions, each of them rests on one of two problems: to factor a large number, or to find a discrete logarithm in a group. Shor's algorithm solves both problems in polynomial time on a quantum computer of sufficient size [@shor1997]. @sec:rsac-factoring proves the classical half of the argument for factoring (@prop:rsac-order-factoring): the order of a random unit gives a factor. The quantum computer finds the order. Nobody knows when a machine of this size will exist, or if it will. Why, then, do keys change now?

## Record now, decrypt later

An adversary on the network can copy ciphertexts today and keep them. The key exchange of a session gives the session key to anyone who can solve its discrete logarithm. So an adversary who gets a quantum computer in some later year reads, in that year, every recorded session whose key exchange it breaks. A signature is different. A forger with a quantum computer can sign texts from that day on, but a signature that was checked before that day was made by the owner of the key. So the key exchange is the more urgent part. A signature that must be checked again for many years, such as a signature on software that devices check at each start, has the same problem as the key exchange.

Three numbers decide whether there is a problem. Let $x$ be the number of years that a text must stay secret, and $y$ the number of years that a change of schemes takes. Let $z$ be the number of years until an adversary has a large quantum computer. A text sent under the old scheme on the last day of the change must stay secret until $y + x$ years from now. If $x + y > z$, the adversary reads it while it must still be secret. The value of $z$ is not known, but $x$ and $y$ are often known, and they can be large. Some records must stay secret for decades, and the move of a large system to new schemes takes years. So the change must start long before $z$.

**Post-quantum cryptography** is the study of public-key schemes that run on ordinary computers and that are believed to resist adversaries with quantum computers. The schemes are classical. Only the adversary is quantum. Their security rests on problems for which no efficient quantum algorithm is known: short vectors in lattices, the decoding of random linear codes, and the inversion and collisions of hash functions.

Symmetric schemes need less change. NIST expects its standards for block ciphers and hash functions to keep significant resistance against quantum attacks. The known quantum method for this is Grover's algorithm. It is a generic search: it finds one of $N$ candidates in a number of steps of the order of $\sqrt{N}$, whatever the test of a candidate is. But it needs a long serial computation, and it loses most of its gain when it is split into parallel parts. So NIST measures the strength of the new public-key schemes by the cost of attacks on AES and SHA-2 [@nistpqccriteria2026].

## The competition of NIST

In December 2016 NIST asked the world for public-key schemes of this sort, and by the deadline of 30 November 2017 it had 82 submissions [@nistir8240]. Anyone could attack the candidates. @fig:pqcs-timeline in the opening of the chapter shows the rounds. Round 1 accepted 69 schemes in December 2017. Round 2 kept 26 in January 2019. Round 3 kept 7 finalists and 8 alternates in July 2020. On 5 July 2022 NIST chose four schemes: CRYSTALS-Kyber for key encapsulation, and CRYSTALS-Dilithium, Falcon and SPHINCS+ for signatures [@nistpqc2022]. Drafts of three standards followed on 24 August 2023, and the final standards on 13 August 2024.

| Standard | Name | Purpose | Hard problem | From |
| --- | --- | --- | --- | --- |
| FIPS 203 [@fips203] | ML-KEM | key encapsulation | module lattices | CRYSTALS-Kyber |
| FIPS 204 [@fips204] | ML-DSA | signatures | module lattices | CRYSTALS-Dilithium |
| FIPS 205 [@fips205] | SLH-DSA | signatures | hash functions | SPHINCS+ |

The table lists the three standards. The names are short for the titles of the standards: the module-lattice-based key-encapsulation mechanism, the module-lattice-based digital signature algorithm, and the stateless hash-based digital signature algorithm. NIST says that they "can and should be put into use now", and that it will remove the quantum-vulnerable algorithms from its standards by 2035 [@nistpqc2026]. @sec:pqcs-next gives the state of the other schemes in December 2026.

## Five levels of strength

A security proof bounds the advantage of an adversary by the advantage against a hard problem, and the hard problem has a cost that experts estimate. NIST asked that each parameter set of a scheme fall into one of five categories [@nistpqccriteria2026]. A parameter set is in a category when each attack on it needs resources at least comparable to those of the attack in the second column.

| Category | Attack of the same cost |
| --- | --- |
| 1 | key search on a block cipher with a 128-bit key, such as AES-128 |
| 2 | collision search on a 256-bit hash function, such as SHA-256 |
| 3 | key search on a block cipher with a 192-bit key, such as AES-192 |
| 4 | collision search on a 384-bit hash function, such as SHA-384 |
| 5 | key search on a block cipher with a 256-bit key, such as AES-256 |

The categories compare costs, not numbers of steps, so they stay meaningful when the models of computation change. Each standard gives parameter sets in several categories. ML-KEM-512, ML-KEM-768 and ML-KEM-1024 claim the categories 1, 3 and 5 [@fips203]. ML-DSA-44, ML-DSA-65 and ML-DSA-87 claim the categories 2, 3 and 5 [@fips204]. The sets of SLH-DSA with hash outputs of 16, 24 and 32 bytes claim the categories 1, 3 and 5 [@fips205].

::: check chk:pqcs-opening
1. Records must stay secret for 10 years, and the change of schemes takes 5 years. Up to which value of $z$ is there a problem?
2. A signature scheme and a key exchange both break in 2040. Why does the break not change the fact that a contract checked in 2025 was signed by the owner of the key, while it opens a message of 2025?
3. In which category is a parameter set whose best attack costs as much as a key search on AES-192?
:::
