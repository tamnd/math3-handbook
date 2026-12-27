---
title: Wrapping a key
---

A public-key operation costs a power modulo a number with thousands of bits, and a ciphertext of RSA has the size of $N$ whatever the message. A symmetric cipher of Chapter 3 is far faster and adds only a few bytes. So real systems use the public key only to send a fresh symmetric key, and the symmetric cipher carries the message, as @fig:rsac-hybrid shows. This section defines the first half and proves that the pair is secure when each half is.

## Key encapsulation

The public-key half does not need to encrypt a chosen message. It is enough that it produces a random key together with a way to transport it.

::: definition def:rsac-kem (Key encapsulation mechanism)
A **key encapsulation mechanism** with keys of length $\ell(\lambda)$ is a triple of efficient algorithms.

- $\mathrm{Gen}(1^\lambda)$ outputs a pair $(pk, sk)$.
- $\mathrm{Encaps}(pk)$ makes random choices and outputs a pair $(c, k)$, where $k \in \{0,1\}^{\ell(\lambda)}$ is the key and $c$ is its encapsulation.
- $\mathrm{Decaps}(sk, c)$ outputs a key or the sign $\bot$.

It is correct if $\mathrm{Decaps}(sk, c) = k$ for each $(pk, sk)$ from $\mathrm{Gen}$ and each output $(c, k)$ of $\mathrm{Encaps}(pk)$. In the game with chosen ciphertexts, $\mathcal{C}$ draws $(pk, sk) \leftarrow \mathrm{Gen}(1^\lambda)$, $(c^*, k_0) \leftarrow \mathrm{Encaps}(pk)$, a uniform $k_1 \in \{0,1\}^{\ell(\lambda)}$ and a bit $\beta$. Then $\mathcal{A}$ gets $pk$, $c^*$ and $k_\beta$. It may send any $c \ne c^*$ and gets $\mathrm{Decaps}(sk, c)$. At the end it outputs a bit $\beta'$. The mechanism is CCA-secure if the advantage $\mathrm{Adv}_{KEM}(\mathcal{A}) = |\Pr[\beta' = \beta] - 1/2|$ is negligible for each efficient $\mathcal{A}$. Without the queries, the game defines CPA security.
:::

So the key must look uniform, even next to its encapsulation and to the answers on all other encapsulations. A public-key scheme for messages of $\ell$ bits gives a mechanism at once: draw $k$ and encrypt it. @sec:rsac-padding builds a mechanism from RSA directly, with $c = x^e \bmod N$ for a random $x$ and a key derived from $x$.

## The hybrid scheme

Let $(\mathrm{Gen}_K, \mathrm{Encaps}, \mathrm{Decaps})$ be a mechanism with keys of length $\ell$, and let $(\mathrm{Enc}_S, \mathrm{Dec}_S)$ be a cipher of Chapter 3 whose keys are uniform strings of length $\ell$. **Hybrid encryption** combines them into a public-key scheme.

- $\mathrm{Gen} = \mathrm{Gen}_K$.
- $\mathrm{Enc}(pk, m)$: let $(c_1, k) \leftarrow \mathrm{Encaps}(pk)$ and $c_2 \leftarrow \mathrm{Enc}_S(k, m)$. Output $(c_1, c_2)$.
- $\mathrm{Dec}(sk, (c_1, c_2))$: let $k = \mathrm{Decaps}(sk, c_1)$. If $k = \bot$, output $\bot$, and otherwise output $\mathrm{Dec}_S(k, c_2)$.

Correctness follows from that of the two parts. Each message gets a fresh key, so the cipher only needs to resist one challenge. Its security under chosen ciphertexts is that of @def:symc-cca, where the adversary may also ask for encryptions, but the proof below asks only for decryptions.

::: theorem thm:rsac-hybrid (The hybrid scheme is CCA-secure)
For each adversary $\mathcal{A}$ against the hybrid scheme with chosen ciphertexts (@def:rsac-pke-security), there are adversaries $\mathcal{B}_1$ against the mechanism and $\mathcal{B}_2$ against the cipher with the following bound. They have about the running time of $\mathcal{A}$ and make at most as many decryption queries, and
$$ \mathrm{Adv}(\mathcal{A}) \le 2\,\mathrm{Adv}_{KEM}(\mathcal{B}_1) + \mathrm{Adv}_{S}(\mathcal{B}_2) . $$ {#eq:rsac-hybrid-bound}
So if the mechanism and the cipher are CCA-secure, so is the hybrid scheme, and by @prop:rsac-one-message it stays so for many challenges.
:::

::: proof
The game of @def:rsac-pke-security has one challenge. Let Game 0 be this game for the hybrid scheme. There $\mathcal{C}$ draws $(c_1^*, k^*) \leftarrow \mathrm{Encaps}(pk)$ at the start of the game, which does not change the game, and makes the challenge as $c_2^* \leftarrow \mathrm{Enc}_S(k^*, m_b)$. A query $(c_1, c_2) \ne (c_1^*, c_2^*)$ gets $\mathrm{Dec}_S(\mathrm{Decaps}(sk, c_1), c_2)$, or $\bot$. If $c_1 = c_1^*$, then $\mathrm{Decaps}(sk, c_1^*) = k^*$ by correctness. Game 1 is the same, except that a uniform key $k'$ replaces $k^*$, both in $c_2^*$ and in the answers to queries with $c_1 = c_1^*$. Let $P_j$ be the probability that $b' = b$ in Game $j$.

The adversary $\mathcal{B}_1$ gets $pk$, $c^*$ and $k_\beta$. It draws $b$, runs $\mathcal{A}$ with $pk$, and answers the challenge $m_0, m_1$ with $(c^*, \mathrm{Enc}_S(k_\beta, m_b))$. A query $(c_1, c_2)$ with $c_1 \ne c^*$ goes to its own oracle, which returns $\mathrm{Decaps}(sk, c_1)$, and $\mathcal{B}_1$ finishes the decryption. A query with $c_1 = c^*$ is decrypted with $k_\beta$. If $\beta = 0$, this is Game 0, and if $\beta = 1$, it is Game 1. $\mathcal{B}_1$ outputs $\beta' = 0$ if $b' = b$ and $\beta' = 1$ otherwise. Then $\Pr[\beta' = \beta] = \frac12 P_0 + \frac12 (1 - P_1)$, so $|P_0 - P_1| = 2\,\mathrm{Adv}_{KEM}(\mathcal{B}_1)$.

The adversary $\mathcal{B}_2$ plays the game of @def:symc-cca under a key $k'$ that it does not know. It runs $\mathrm{Gen}_K$ itself, computes $(c_1^*, k^*) \leftarrow \mathrm{Encaps}(pk)$ at the start, before $\mathcal{A}$ asks anything, and does not use $k^*$. Then it gives $pk$ to $\mathcal{A}$. It passes $m_0, m_1$ to its own challenger, gets $c_2^*$, and gives $(c_1^*, c_2^*)$ to $\mathcal{A}$. A query with $c_1 \ne c_1^*$ it answers with $sk$. A query $(c_1^*, c_2)$ may come before or after the challenge, and @def:symc-cca allows decryption queries at any time. After the challenge it has $c_2 \ne c_2^*$. So $\mathcal{B}_2$ may send $c_2$ to its own decryption oracle, which uses $k'$. This is Game 1, with the bit of the challenger of $\mathcal{B}_2$ as $b$. So $\mathcal{B}_2$ outputs $b'$ and $|P_1 - \frac12| = \mathrm{Adv}_S(\mathcal{B}_2)$.

Finally $\mathrm{Adv}(\mathcal{A}) = |P_0 - \frac12| \le |P_0 - P_1| + |P_1 - \frac12|$, which is @eq:rsac-hybrid-bound.
:::

The same proof without decryption queries shows that a CPA-secure mechanism and a cipher that is secure for one message give a CPA-secure scheme.

::: example ex:rsac-hybrid-sizes (The cost of the two halves)
With a modulus of 2048 bits, one encapsulation is one power modulo $N$, and $c_1$ has 2048 bits. A message of $2^{20}$ bytes then costs one power and the work of the symmetric cipher, and the ciphertext is 256 bytes longer than $c_2$. Encrypting the same message under RSA in parts of fewer than 256 bytes would take more than $2^{20}/256 = 4096$ powers.
:::

::: pitfall pit:rsac-hybrid-weak-part (One weak half breaks the pair)
@thm:rsac-hybrid needs both halves to be CCA-secure. With a CCA-secure mechanism but a cipher in counter mode, an adversary flips bits of $c_2^*$, asks for the decryption of $(c_1^*, c_2)$, and reads $m_b$ with the changed bits (@prop:symc-malleable). The query is allowed, since $(c_1^*, c_2) \ne (c_1^*, c_2^*)$.
:::

::: check chk:rsac-hybrid
1. In the hybrid scheme, which part of the ciphertext changes if the same message is encrypted twice under the same $pk$?
2. In the proof, why may $\mathcal{B}_2$ send $c_2$ to its oracle when $\mathcal{A}$ asks for $(c_1^*, c_2)$?
3. Suppose that $\mathrm{Adv}_{KEM}(\mathcal{B}_1) \le 2^{-60}$ and $\mathrm{Adv}_S(\mathcal{B}_2) \le 2^{-60}$. What bound does @eq:rsac-hybrid-bound give for $\mathrm{Adv}(\mathcal{A})$?
:::
