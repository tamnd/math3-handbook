---
title: Codes instead of lattices
---

## Decoding as a hard problem {#sec:pqcs-link-codes link=D5}

This section links the chapter to the codes of D5, and the rest of the book does not depend on it. HQC, the KEM that NIST chose in 2025, is built on error-correcting codes [@nisthqc2025]. The idea of public-key encryption from codes is older than every scheme of this chapter: McEliece proposed it in 1978 [@mceliece1978]. Here we give that idea and the hard problem under it.

Let $H$ be an $r \times n$ matrix over $\mathbb{F}_2$ and let $e \in \mathbb{F}_2^n$ have weight $w$. The column $s = H e^{\mathsf T}$ is the syndrome of $e$ (@def:lcod-syndrome). To find $e$ from $H$ and $s$ is to decode: $e$ is a coset leader when $w$ is small enough. D5 shows that the decision form of this problem is NP-hard when $H$ is part of the input (@prop:lcod-hard). But D5 also warns that this is a statement about the worst case, and that it says nothing about random codes (@rem:lcod-hard-limits). Cryptography needs more: decoding must be hard for a random $H$ and a random $e$ of weight $w$.

The best general methods guess. Information set decoding (@alg:lcod-isd) guesses $k = n - r$ positions without errors. A guess is right with probability at most $\binom{n - w}{k} / \binom{n}{k}$ by @prop:lcod-information-set-decoding, and this is at most $(1 - k/n)^w$. So the mean number of guesses grows at least as $(1 - R)^{-w}$ for the rate $R = k/n$. When $w$ grows in proportion to $n$, the cost is exponential in $n$. Better variants of the method exist, but D5 notes that no known method for general codes removes the exponential. A quantum computer can run the guesses with the generic search of @sec:pqcs-opening.

## McEliece's scheme

The scheme hides a code that has a fast decoder behind a matrix that looks random.

1. Key generation: choose a binary code $C$ of length $n$ and dimension $k$ with a fast decoder $D$ for $t$ errors, and a generator matrix $G$ of $C$ (@def:lcod-generator). Choose an invertible $k \times k$ matrix $S$ and an $n \times n$ permutation matrix $P$. The public key is $G' = S G P$ and $t$. The secret key is $S$, $P$ and the decoder.
2. Encryption of $m \in \mathbb{F}_2^k$: draw a uniform $e \in \mathbb{F}_2^n$ of weight $t$, and send $y = m G' + e$.
3. Decryption: compute $y P^{-1} = (m S) G + e P^{-1}$, decode it with $D$ to the codeword $(mS) G$, read off $mS$, and multiply by $S^{-1}$.

Decryption is correct. The word $e P^{-1}$ is $e$ with its positions permuted, so it has weight $t$. So $y P^{-1}$ is a codeword of $C$ plus $t$ errors, and $D$ returns that codeword. Since $G$ has rank $k$, the codeword determines $mS$, and then $m$.

McEliece took binary Goppa codes, which D5 defines in @sec:rsb-subfield and which have a fast decoder [@mceliece1978]. His example has length $n = 2^{10} = 1024$ and $t = 50$ errors, from a Goppa polynomial of degree 50 over $\mathbb{F}_{2^{10}}$, so the dimension is about $1024 - 50 \cdot 10 = 524$ [@mceliece1978]. For a random code with these numbers, the bound of D5 gives a mean of at least $2^{53.6}$ guesses, by @eq:lcod-isd-bound with $n = 1024$, $k = 524$ and $w = 50$. With the factor $0.2888$ of @ex:lcod-isd, the probability that a random square binary matrix is invertible, it is about $2^{55.4}$ guesses, and each guess costs an elimination. The better variants of the method bring this down.

The security of the scheme rests on two assumptions. The first is that $G'$ cannot be told apart from a random generator matrix: the structure of the Goppa code must stay hidden. The second is that decoding a random code is hard. If both hold, an adversary sees a random code and a word with $t$ errors, and that is the problem above.

The scheme has the defects that @sec:pqcs-fo treats. It is not secure under chosen plaintexts. For a guess $m^*$, anybody can compute $y + m^* G' = (m + m^*) G' + e$. If $m^* = m$, this word is $e$, of weight $t$. Otherwise it is a nonzero code word plus $e$. The code corrects $t$ errors, so a nonzero code word has weight at least $2t + 1$, and the sum has weight at least $t + 1$. It is also malleable: for any $m'$, the word $y + m' G'$ equals $(m + m') G' + e$, so it is a ciphertext of $m + m'$ with the same errors. So a scheme from codes that must resist chosen ciphertexts is used as a KEM inside a transform of the kind of @def:pqcs-fo.

The price is the size of the key. A generator matrix in systematic form (@thm:lcod-systematic) is $[\, I_k \mid A \,]$, and only $A$ must be sent. For McEliece's example that is $524 \cdot 500 = 262000$ bits, or 32750 bytes. The encapsulation key of ML-KEM-768 has 1184 bytes [@fips203]. A random linear code has no structure that makes its matrix short. A matrix whose rows are the cyclic shifts of one row is given by that row, so codes with such matrices have much shorter keys, as the ring $R_q$ does for lattices.

::: check chk:pqcs-link-d5
1. Why does the weight of $e P^{-1}$ equal the weight of $e$?
2. In McEliece's scheme, a ciphertext $y$ of an unknown $m$ is given. Write down a ciphertext of $m + (1, 0, \dots, 0)$ without the secret key.
3. Why is @prop:lcod-hard not enough to show that McEliece's scheme is secure?
:::
