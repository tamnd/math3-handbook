---
title: Codes instead of lattices
---

## Decoding as a hard problem {#sec:pqcs-link-codes link=D5}

This section links the chapter to the codes of D5, and the rest of the book does not depend on it. HQC, the KEM that NIST chose in 2025, is built on error-correcting codes [@nisthqc2025]. The idea of public-key encryption from codes is older than every scheme of this chapter: McEliece proposed it in 1978 [@mceliece1978]. Here we give that idea, the hard problem under it, and the likeness of that problem to learning with errors.

Let $H$ be an $r \times n$ matrix over $\mathbb{F}_2$ and let $e \in \mathbb{F}_2^n$ have weight $w$. The column $s = H e^{\mathsf T}$ is the syndrome of $e$ (@def:lcod-syndrome). To find $e$ from $H$ and $s$ is to decode: $e$ is a coset leader when $w$ is small enough. D5 states that the decision form of this problem is NP-hard when $H$ is part of the input (@prop:lcod-hard). Berlekamp, McEliece and van Tilborg proved this theorem. But D5 also warns that this is a statement about the worst case, and that it says nothing about random codes (@rem:lcod-hard-limits). Cryptography needs more: decoding must be hard for a random $H$ and a random $e$ of weight $w$.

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

## Learning with errors as decoding

The problem under ML-KEM and ML-DSA is a problem of decoding as well. Let $q$ be a prime, so that $\mathbb{Z}_q$ is the field $\mathbb{F}_q$, and let $A \in \mathbb{F}_q^{n \times m}$ have rank $n$. The rows of $A$ span the linear code $C_A = \{ sA : s \in \mathbb{F}_q^n \}$, an $[m, n]_q$ code with the generator matrix $A$ (@def:lcod-linear-code, @def:lcod-generator). A sample $b = sA + e$ of @def:latw-lwe is the code word $sA$ with the error $e$ added. To find $s$ is to decode $b$ in a random linear code, as Regev notes [@regev2009, Section 1]. The lattice $\Lambda_q(A)$ of @eq:latw-primal is the set of integer vectors whose reduction modulo $q$ lies in $C_A$.

The checks match too. Let $H$ be a parity check matrix of $C_A$ (@def:lcod-parity-check). Each code word $sA$ satisfies $H (sA)^{\mathsf T} = 0$, so $H b^{\mathsf T} = H e^{\mathsf T}$. The syndrome of $b$ (@def:lcod-syndrome) is the syndrome of the error, as for the codes above. The dual code of $C_A$ is $\{ x \in \mathbb{F}_q^m : A x^{\mathsf T} = 0 \}$, and its words, read as integer vectors, are the vectors of $\Lambda_q^{\perp}(A)$ in @eq:latw-perp. A solution of SIS is a short word of the dual code. The attack after @prop:latw-primal uses it as a check equation on $b$, since $\langle b, z \rangle \equiv \langle e, z \rangle$.

The two problems differ in the measure of the error. A binary error of small weight has few nonzero entries. An error of LWE has many nonzero entries, and each of them is small as an integer. For Regev's normal law, the Hamming weight of $e$ is about $m(1 - 1/(\alpha q))$, while $b - s'A$ has weight about $m(1 - 1/q)$ for a wrong $s'$ [@regev2009, Section 1]. So in Hamming weight the right code word is only a little nearer than the others. The size of the entries is what singles it out.

A short count shows this for the toy law of Chapter 10, uniform on $\{-1, 0, 1\}$. Let $A$ be uniform, and let $s' \ne s$. Then $b - s'A = e + xA$ with $x = s - s' \ne 0$. Each entry of $xA$ is $\langle x, a_j \rangle$ for a uniform column $a_j$, and a nonzero linear form takes each value of $\mathbb{F}_q$ equally often. So the entries of $xA$ are independent and uniform, also given $e$. Each entry of $b - s'A$ lies in $\{-1, 0, 1\}$ with the probability $3/q$, and all $m$ entries do with the probability $(3/q)^m$. By the union bound over the $q^n - 1$ wrong vectors, some $s' \ne s$ gives an error with entries in $\{-1, 0, 1\}$ with probability less than $q^n (3/q)^m$. For $m = 2n$ this is $(9/q)^n$, which is small for $q > 9$. But the true error $e$ has the Hamming weight $2m/3$ in the mean.

Information set decoding still works in principle. It guesses $n$ positions where $e_j = 0$ and solves for $s$ by elimination. With the toy law each position is free of error with the probability $\frac13$, independently, so a guess of $n$ positions is right with the probability $3^{-n}$. The cost is exponential in $n$, as for codes.

For $q = 2$ the two measures agree. Let $\chi$ give $1$ with the probability $\varepsilon$ and $0$ otherwise. Then LWE is the problem of learning parity with noise, which is the decoding of a random binary linear code with random errors [@regev2009, Section 1]. The hardness results differ. For codes D5 has only NP-hardness in the worst case (@prop:lcod-hard), and @rem:lcod-hard-limits warns that this says nothing about random codes. For LWE, @thm:latw-regev-worst-case is a quantum reduction from lattice problems in the worst case to random instances, but only for $\alpha q > 2 \sqrt n$, so $q > 2 \sqrt n$. Regev names the hardness of the binary case as an open question [@regev2009, Section 1].

::: check chk:pqcs-link-d5
1. Why does the weight of $e P^{-1}$ equal the weight of $e$?
2. In McEliece's scheme, a ciphertext $y$ of an unknown $m$ is given. Write down a ciphertext of $m + (1, 0, \dots, 0)$ without the secret key.
3. Why is @prop:lcod-hard not enough to show that McEliece's scheme is secure?
4. Let $q = 7$, $A = (1, 2, 3)$, $s = 4$ and $e = (1, 0, -1)$. Compute $b = sA + e$. Check that $H = \begin{pmatrix} 5 & 1 & 0 \\ 4 & 0 & 1 \end{pmatrix}$ is a parity check matrix of $C_A$, and compare $H b^{\mathsf T}$ with $H e^{\mathsf T}$.
:::
