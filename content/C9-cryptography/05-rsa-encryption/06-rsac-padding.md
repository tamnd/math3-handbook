---
title: Padding and random oracles
---

Textbook RSA fails for two reasons: it makes no random choice, and it respects products (@sec:rsac-textbook). A secure scheme must hide both properties. This section gives two ways to do so, and both use hash functions in the random oracle model of @def:hmsg-random-oracle. The first way is short: encrypt a uniform point $x$ and take $H(x)$ as a key. We prove that this gives a mechanism that is CCA-secure, with a tight reduction to the RSA problem. The second way, OAEP, puts a message and random bits through two rounds of hash functions before the power. It is in the standards, and its proof is longer and much less tight, so we state its result and do not prove it.

## A key from a random point

Let $H$ be a random oracle with outputs of $\ell$ bits. Its inputs are strings, and we write each $x \in \{0, \ldots, N - 1\}$ as a string of a fixed length, the bit length of $N$. We call the following triple the RSA mechanism.

- $\mathrm{Gen}$ runs $\mathrm{GenRSA}(1^\lambda)$ and outputs $pk = (N, e)$ and $sk = (N, d)$.
- $\mathrm{Encaps}(pk)$ draws a uniform unit $x$, as in @sec:rsac-assumption, and outputs $c = x^e \bmod N$ and the key $k = H(x)$.
- $\mathrm{Decaps}(sk, c)$ outputs $\bot$ if $c$ is not an integer in $\{0, \ldots, N - 1\}$, and $H(c^d \bmod N)$ otherwise.

By @lem:rsac-carmichael, $(x^e)^d \equiv x \pmod N$, so the mechanism is correct. Each $c$ in the range gets a key, also a $c$ that no sender made. This is not a fault: the key of such a $c$ is the hash of a point that the adversary may not know, and it tells nothing about the keys of other points.

::: example ex:rsac-rsa-kem (The running key as a mechanism)
With the running key $N = 1032247$, $e = 3$ and $d = 171703$, let the sender draw $x = 2024$. The encapsulation is $c^* = 2024^3 \bmod N = 461920$, as in @eq:rsac-running-ciphertext, and the key is $H(2024)$. The attack of part 3 of @ex:rsac-textbook sends $c' = 2^3 c^* \bmod N = 598619$, which is not $c^*$, so the query is allowed. The answer is $H(598619^{171703} \bmod N) = H(4048)$, the hash of $2 \cdot 2024$. In textbook RSA the answer $4048$ gave the message at once. Here it is a uniform string of $\ell$ bits, independent of $H(2024)$, and it tells nothing about the key of $c^*$.
:::

The example shows the idea of the proof. Products still hold for the points, but the hash hides the points. The adversary learns something about $H(2024)$ only if it asks $H$ at $2024$, and then it knows the $e$-th root of $c^*$.

::: theorem thm:rsac-rsa-kem (The RSA mechanism is CCA-secure)
Let $H$ be a random oracle with outputs of $\ell$ bits. Let $\mathcal{A}$ be an adversary against the RSA mechanism in the game with chosen ciphertexts of @def:rsac-kem, which makes at most $q_H$ queries to $H$ and $q_D$ decapsulation queries. Then there is an algorithm $\mathcal{B}$ for the RSA problem (@def:rsac-rsa-problem) with advantage
$$ \mathrm{Adv}_{RSA}(\mathcal{B}) \ge \mathrm{Adv}_{KEM}(\mathcal{A}) . $$ {#eq:rsac-rsa-kem-bound}
It runs $\mathcal{A}$ one time, computes at most $q_H$ powers $u^e \bmod N$, and keeps tables with at most $q_H + q_D$ entries. So under the RSA assumption the mechanism is CCA-secure in the random oracle model.
:::

::: proof
The plan: replace the value $H(x^*)$ by a fresh string that the adversary sees only if it asks $H$ at $x^*$. Then the key $k_0$ is independent of everything that the adversary sees, and a reduction that observes the queries finds $x^*$.

Let $x^*$ be the unit of the challenge, $c^* = x^{*e} \bmod N$ and $k_0 = H(x^*)$. We put two games on one probability space. It holds the key $(N, e, d)$, the unit $x^*$, the bit $\beta$ and the random choices of $\mathcal{A}$. It also holds a uniform $k_1$, two uniform strings $k^*$ and $h^*$ of $\ell$ bits, and a random function $H^\circ$ on all strings other than $x^*$, drawn lazily as in @sec:hmsg-random-oracle. In both games $H$ agrees with $H^\circ$ outside $x^*$, and $k_0 = k^*$. In Game 0, $H(x^*) = k^*$, so Game 0 is the game of @def:rsac-kem. In Game 1, $H(x^*) = h^*$. Let $S_i$ be the event $\beta' = \beta$ in Game $i$, and let $Q$ be the event that $\mathcal{A}$ sends $x^*$ to $H$.

Step 1: the two games differ only on $Q$. A decapsulation query $c \ne c^*$ in the range gets $H(c^d \bmod N)$. If $c^d \equiv x^*$, then $c \equiv (c^d)^e \equiv x^{*e} \equiv c^*$ by @lem:rsac-carmichael, which is false. So the answers to all decapsulation queries come from $H^\circ$, in both games. The only answer that differs is the answer to the query $x^*$ to $H$. So the two runs are the same up to that query, $Q$ is the same event in both games, and $S_0 \setminus Q = S_1 \setminus Q$. By @lem:secd-difference,
$$ \lvert \Pr[S_0] - \Pr[S_1] \rvert \le \Pr[Q] . $$

Step 2: in Game 1 the adversary has no advantage. The string $k^*$ is now used only as $k_0$. So $\mathcal{A}$ gets $k^*$ if $\beta = 0$ and $k_1$ if $\beta = 1$, and each of them is uniform and appears nowhere else in the game. For each value of $\beta$, the view of $\mathcal{A}$ has the same law, so $\beta'$ is independent of $\beta$ and $\Pr[S_1] = 1/2$. With step 1,
$$ \mathrm{Adv}_{KEM}(\mathcal{A}) = \lvert \Pr[S_0] - \tfrac12 \rvert \le \Pr[Q] . $$

Step 3: the reduction. $\mathcal{B}$ gets $(N, e, y)$ with a uniform unit $y$. It runs $\mathcal{A}$ on $pk = (N, e)$, the challenge $c^* = y$ and a uniform string $k$ of $\ell$ bits. It keeps a table $T$ from elements $z$ of $\mathbb{Z}/N\mathbb{Z}$ to strings of $\ell$ bits, and a table $T'$ for the strings that do not encode an element of $\{0, \ldots, N - 1\}$. Both start empty, and an entry that is not yet there gets a fresh uniform string when it is first needed.

- A query $u \in \mathbb{Z}/N\mathbb{Z}$ to $H$: $\mathcal{B}$ computes $z = u^e \bmod N$. If $z = y$, it notes $u$. It answers $T[z]$.
- Any other query $u$ to $H$: it answers $T'[u]$.
- A decapsulation query $c \ne y$: it answers $\bot$ if $c$ is not in the range, and $T[c]$ otherwise.

At the end $\mathcal{B}$ outputs the noted $u$, or $1$ if there is none.

We show that $\mathcal{A}$ sees exactly the law of Game 1. On $\mathbb{Z}/N\mathbb{Z}$ the answers are $\tilde H(u) = T[u^e \bmod N]$. By @lem:rsac-carmichael, $u \mapsto u^e$ is a bijection of $\mathbb{Z}/N\mathbb{Z}$, so different $u$ use different entries of $T$. Thus $\tilde H$ and $T'$ together have the law of a random oracle. A decapsulation query gets $T[c] = T[(c^d)^e] = \tilde H(c^d)$, which is the answer of the game. No decapsulation query is $y$, so the entry $T[y] = \tilde H(x^*)$ is drawn only if $\mathcal{A}$ asks $H$ at the root $x^*$ of $y$: it plays the role of $h^*$. The string $k$ is uniform and used nowhere else, as $k_\beta$ is in Game 1. Last, $y$ has the law of $c^*$: $x^*$ is a uniform unit, and the power permutes the units, so $x^{*e}$ is a uniform unit too.

So $Q$ has the same probability in the run of $\mathcal{B}$ as in Game 1. If $Q$ happens, $\mathcal{B}$ notes $u = x^*$, and $u^e \equiv y$. Hence $\mathrm{Adv}_{RSA}(\mathcal{B}) \ge \Pr[Q] \ge \mathrm{Adv}_{KEM}(\mathcal{A})$. Each query to $H$ costs $\mathcal{B}$ at most one power, and each query adds at most one entry to the tables.
:::

The reduction needs neither $d$ nor any help to answer the queries, because the power is a permutation. An entry $T[z]$ is the hash of the unique root of $z$, and nobody has to compute that root. For a trapdoor function that is not a permutation, Boneh and Shoup give the reduction an extra oracle that says whether a point is an image [@bonehshoup2023, Theorem 12.2]. Combine the RSA mechanism with a cipher that is secure under chosen ciphertexts, as in @thm:rsac-hybrid. The public-key scheme then has
$$ \mathrm{Adv}(\mathcal{A}) \le 2\,\mathrm{Adv}_{RSA}(\mathcal{B}_1) + \mathrm{Adv}_{S}(\mathcal{B}_2) , $$
which is the bound of Boneh and Shoup for their scheme $\mathcal{E}_{RSA}$ [@bonehshoup2023, Theorem 12.3].

::: pitfall pit:rsac-kem-raw-point (The key is the hash, not the point)
It is tempting to take the point $x$ itself, or some of its bits, as the key. With $k = x$ the adversary computes $k_\beta^e \bmod N$ and compares it with $c^*$, and it wins with probability almost 1. The proof needs all three facts of @sec:hmsg-random-oracle about the oracle, and a fixed function such as $x \bmod 2^\ell$ has none of them: @exr:rsac-kem-plain-hash breaks that mechanism with one query.
:::

## OAEP

A mechanism carries a key. To put a message itself under RSA, the sender adds random bits and redundancy, and it hides the structure with hash functions. Let $f$ be a trapdoor permutation of strings of $k$ bits, and fix lengths $k_0$ and $k_1$ with $n = k - k_0 - k_1 > 0$. Let $G : \{0,1\}^{k_0} \to \{0,1\}^{k - k_0}$ and $H : \{0,1\}^{k - k_0} \to \{0,1\}^{k_0}$ be random oracles. In this part $H$ is this second oracle. To encrypt a message $m \in \{0,1\}^n$, draw a uniform $r \in \{0,1\}^{k_0}$ and put
$$ s = (m \,\|\, 0^{k_1}) \oplus G(r) , \qquad t = r \oplus H(s) , \qquad c = f(s \,\|\, t) . $$ {#eq:rsac-oaep}
To decrypt, compute $s \,\|\, t = f^{-1}(c)$, then $r = t \oplus H(s)$ and $M = s \oplus G(r)$. If the last $k_1$ bits of $M$ are not all 0, output $\bot$. Otherwise output the first $n$ bits of $M$. This is **OAEP**, the **optimal asymmetric encryption padding** of Bellare and Rogaway [@bellarerogaway1994]. The name "optimal" says that the ciphertext is one image of $f$ and nothing more. @fig:rsac-oaep shows the two rounds.

::: figure fig:rsac-oaep {fig=c9-rsac-oaep width=0.7}
The two rounds of OAEP. The left rail carries the message with $k_1$ zeros, the right rail carries the random bits $r$. The mask $G(r)$ turns the left part into $s$, and then the mask $H(s)$ turns $r$ into $t$. The permutation $f$, for example the power $x \mapsto x^e$ of RSA, acts on the whole string $s \,\|\, t$. The two rounds are a bijection for any $G$ and $H$, and decryption runs them from the bottom up.
:::

The two rounds are those of a Feistel network (@def:owfn-feistel) with halves of different lengths. As in @prop:owfn-feistel, they form a bijection for each $G$ and $H$, and @exr:rsac-oaep-invert asks for the inverse. The bits $r$ make the encryption random. The zeros let the receiver reject strings that nobody encrypted: if $G(r)$ was never asked, then $M = s \oplus G(r)$ is uniform, and its last $k_1$ bits are all 0 with probability $2^{-k_1}$.

Bellare and Rogaway proved in the random oracle model that the scheme without the zeros is semantically secure when $f$ is one-way [@bellarerogaway1994, Theorem 4.1]. For the scheme with the zeros they proved semantic security and a property that they called plaintext awareness [@bellarerogaway1994, Theorems 6.1 and 6.2], and they claimed security under chosen ciphertexts. In 2001 Shoup found a gap in this argument [@shoup2001]. Suppose that a one-way trapdoor permutation $f_0$ on strings of $k_0$ bits lets anybody compute $f_0(t \oplus \delta)$ from $f_0(t)$ and $\delta$. Shoup showed that then the one-way trapdoor permutation $f(s \,\|\, t) = s \,\|\, f_0(t)$ makes OAEP insecure in the random oracle model, and that such an $f_0$ exists relative to an oracle [@shoup2001, Theorems 1 and 2]. So no proof that treats $f$ as a black box can work for every one-way $f$. He proposed a variant, OAEP+, with a complete proof [@shoup2001, Theorem 3], and sketched a proof for RSA-OAEP with $e = 3$ that uses Coppersmith's method of @prop:rsac-coppersmith when $k_0 \le \log_2 N / e$ [@shoup2001, Section 7.2].

The same year Fujisaki, Okamoto, Pointcheval and Stern repaired OAEP for every exponent. They proved that OAEP is secure under chosen ciphertexts in the random oracle model if $f$ is partial-domain one-way: given $f(s \,\|\, t)$ and the public part, nobody can find $s$ [@fujisaki2004, Theorem 1]. The $f$ of Shoup shows $s$ in the clear, so it is not partial-domain one-way. For RSA, partial-domain one-wayness follows from the RSA assumption. An algorithm that finds $s$, or a short list that contains $s$, is run on $c$ and on $c\,\alpha^e$ for a random $\alpha$. The two roots differ by the known factor $\alpha$. A lattice of dimension two then gives the two unknown parts of $k_0$ bits, as long as $k > 2k_0$ [@fujisaki2004, Lemma 4]. Together this gives the next result. Their advantage is $2\Pr[b' = b] - 1$, which is $2\,\mathrm{Adv}(\mathcal{A})$ for an adversary with $\Pr[b' = b] \ge 1/2$. An adversary with a smaller probability can flip its answer.

::: proposition prop:rsac-oaep (RSA-OAEP, after Fujisaki, Okamoto, Pointcheval and Stern)
Let RSA-OAEP use a modulus of $k$ bits with $k > 2k_0$, and let $G$ and $H$ be random oracles. Let $\mathcal{A}$ be an adversary in the game with chosen ciphertexts of @def:rsac-pke-security with $\Pr[b' = b] \ge 1/2$. Let it run in time $t$, make $q_D$ decryption queries and $q_G$ and $q_H$ queries to $G$ and $H$, and put $\varepsilon = 2\,\mathrm{Adv}(\mathcal{A})$. Then there is an algorithm that solves the RSA problem with probability
$$ \varepsilon' \ge \frac{\varepsilon^2}{4} - \varepsilon \left( \frac{q_D q_G + q_D + q_G}{2^{k_0}} + \frac{q_D}{2^{k_1}} + \frac{32}{2^{k - 2k_0}} \right) $$ {#eq:rsac-oaep-bound}
within time $t' \le 2t + q_H (q_H + 2q_G) \cdot O(k^3)$.
:::

This is Theorem 2 of the journal version [@fujisaki2004, Theorem 2], and their Theorem 3 improves the constants. We do not prove it. Boneh and Shoup state the general result for a partial-domain one-way function [@bonehshoup2023, Theorem 12.13], and their Exercise 12.24 treats the step from the RSA assumption. Compare the bound with @eq:rsac-rsa-kem-bound. There the reduction loses nothing. Here the advantage comes in squared, and the time grows with $q_H^2$. An adversary with $\varepsilon = 2^{-20}$ gives at best $\varepsilon' \approx 2^{-42}$, so the proof says much less for a modulus of a given size. The authors also note that RSA is not a permutation of all strings of $k$ bits, since $N < 2^k$, and they discuss ways around this [@fujisaki2004, Remark 2].

In use, PKCS #1 fixes the details [@rfc8017, Section 7.1.1]. The data block is $DB = \mathit{lHash} \,\|\, PS \,\|\, \texttt{01} \,\|\, M$, where $\mathit{lHash}$ is the hash of a label, $PS$ is a run of zero bytes, and $M$ is the message. A random seed of $hLen$ bytes masks $DB$ through a mask generation function, and then the masked block masks the seed. The encoded block is $EM = \texttt{00} \,\|\, \mathit{maskedSeed} \,\|\, \mathit{maskedDB}$, and the ciphertext is $EM^e \bmod N$. The first byte is 0 and the block has as many bytes as $N$, so $EM < N$. So $\mathit{maskedDB}$ plays the role of $s$, $\mathit{maskedSeed}$ the role of $t$, and the fixed bytes in front of $M$ the role of $0^{k_1}$. The order of $s$ and $t$ is the opposite of @eq:rsac-oaep, and the authors note that their result holds in both orders [@fujisaki2004, Section 5].

::: check chk:rsac-padding
1. In @ex:rsac-rsa-kem the adversary also asks $H$ at $4048$. Why is that no help to decide whether $k_\beta$ is $H(2024)$?
2. In the proof of @thm:rsac-rsa-kem, $\mathcal{B}$ answers a decapsulation query $c$ without $d$. What does it answer, and why does a later query to $H$ at the root of $c$ get the same string?
3. RSA-OAEP uses $k = 2048$, $k_0 = 256$ and $k_1 = 256$. How many bits does a message have? What is the term $q_D/2^{k_1}$ of @eq:rsac-oaep-bound for $q_D = 2^{40}$?
:::
