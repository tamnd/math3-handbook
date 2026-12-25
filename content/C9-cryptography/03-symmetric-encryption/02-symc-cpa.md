---
title: Many messages under one key
---

In May 1942 the United States Navy could read parts of a Japanese code. A place called AF was the next target, and the analysts thought that it was Midway. They told Midway to report in clear that its water was short. Soon a Japanese message said that AF had little water [@katzlindell2020, Chapter 3]. The analysts had not broken more of the code. They had made the enemy encrypt a text of their choice.

The one-message game of Chapter 1 has no place for this. Its adversary sees one ciphertext and nothing else. We now let it order ciphertexts.

::: definition def:symc-cpa (Security under chosen plaintexts)
Let a cipher be given, with messages of one or more lengths. The game with chosen plaintexts goes as follows.

1. $\mathcal{C}$ draws $k \leftarrow \mathrm{Gen}(1^\lambda)$ and $b \leftarrow \{0, 1\}$.
2. $\mathcal{A}$ gets $1^\lambda$. It may send messages $m$, one after the other, and gets $\mathrm{Enc}(k, m)$ for each. $\mathrm{Enc}$ makes new random choices each time.
3. At one time $\mathcal{A}$ sends a pair of messages $m_0, m_1$ of the same length, and gets the challenge $c = \mathrm{Enc}(k, m_b)$. Before and after it may continue with step 2.
4. $\mathcal{A}$ sends a bit $b'$, and wins if $b' = b$.

The cipher has **chosen-plaintext security**, or CPA security, if for each efficient adversary the advantage $\lvert \Pr[b' = b] - \frac12 \rvert$ is negligible.
:::

The adversary sees all ciphertexts that it ordered and the challenge. It does not see $k$, $b$ or the random choices of $\mathcal{C}$. It may send $m_0$ itself in step 2, and this breaks a whole class of ciphers.

::: proposition prop:symc-deterministic (A cipher without random choices fails)
Let $\mathrm{Enc}$ make no random choices, and let the cipher have two different messages of the same length. Then an adversary with one query in step 2 has the advantage $\frac12$ in the game with chosen plaintexts.
:::

The proof is @exr:symc-deterministic. The adversary orders the encryption of $m_0$ and compares. So a stream cipher in the form of @def:symc-stream-cipher is secure for one message and has no CPA security. Whoever sends "yes" or "no" each day with such a cipher shows on which days the answer was the same. The same message must have many ciphertexts, and $\mathrm{Enc}$ must choose one at random, or use a new nonce each time.

## More than one pair

A real adversary does not wait for a single challenge. Each message that it sees may be one of two that it has in mind. In the game with $q$ pairs the adversary sends up to $q$ pairs $(m_0^i, m_1^i)$, each of two messages of the same length, and gets $\mathrm{Enc}(k, m_b^i)$ for each, with the same bit $b$. There is no step 2, because a pair of two equal messages has the same effect.

::: proposition prop:symc-many (One pair is enough)
Let $\mathcal{A}$ be an adversary in the game with at most $q \ge 1$ pairs. Then there is an adversary $\mathcal{B}$ in the game with chosen plaintexts that sends one pair and at most $q - 1$ messages, runs $\mathcal{A}$ one time, and has
$$ \mathrm{Adv}(\mathcal{B}) = \frac{\mathrm{Adv}(\mathcal{A})}{q} . $$ {#eq:symc-many}
So a cipher with CPA security is also secure in the game with polynomially many pairs.
:::

@exr:symc-many asks for the proof. The hybrid $H_i$ answers the first $i$ pairs with the message $m_1$ and the others with $m_0$, and $\mathcal{B}$ puts its own challenge at a random place. In the one-message game such a proof fails. There $\mathcal{B}$ could not compute the other $q - 1$ ciphertexts, since it does not know the key. Here it can order them.

A long message is also covered. Cut it into $q$ parts and encrypt each part. Two long messages become $q$ pairs.

## Encryption with a pseudorandom function

Now we build a cipher that passes. A keyed function $F_k \colon \{0, 1\}^n \to \{0, 1\}^{\ell}$ is a **pseudorandom function** if no efficient distinguisher $\mathcal{D}$ tells it from a uniform random function $R$, except with negligible advantage. Here $\mathcal{D}$ may ask for values at places of its choice, and its advantage is $\lvert \Pr[\mathcal{D}^{F_k} = 1] - \Pr[\mathcal{D}^{R} = 1] \rvert$. The function gives a pad for each input. So choose the input at random and send it along:
$$ \mathrm{Enc}(k, m) = \bigl(r,\; F_k(r) \oplus m\bigr) \ \text{ with } r \leftarrow \{0, 1\}^n, \qquad \mathrm{Dec}(k, (r, y)) = F_k(r) \oplus y . $$ {#eq:symc-prf-encryption}

::: theorem thm:symc-prf-encryption (Encryption with a pseudorandom function)
Let $F$ be a pseudorandom function whose input length $n(\lambda)$ satisfies $n(\lambda) \ge \lambda$. Then the cipher @eq:symc-prf-encryption has CPA security.

In exact form: for each adversary $\mathcal{A}$ in the game with at most $q$ pairs there is a distinguisher $\mathcal{D}$ against $F$ with
$$ \mathrm{Adv}(\mathcal{A}) \le \mathrm{Adv}(\mathcal{D}) + \frac{q(q-1)}{2^{n+1}} . $$ {#eq:symc-prf-bound}
$\mathcal{D}$ runs $\mathcal{A}$ one time, asks at most $q$ queries, and draws one bit and $q$ words of $n$ bits.
:::

::: proof
We use three games. In each of them $W$ is the event that $\mathcal{A}$ wins.

Game 0 is the game with $q$ pairs. The $i$-th answer is $(r_i, F_k(r_i) \oplus m_b^i)$.

Game 1 is the same, but a uniform function $R$ takes the place of $F_k$. The distinguisher $\mathcal{D}$ has access to a function, which is $F_k$ or $R$. It draws $b$ and the words $r_i$ itself, gets the pads from its function and plays the challenger for $\mathcal{A}$. It returns 1 if $\mathcal{A}$ wins. With $F_k$ the adversary is in game 0 and with $R$ in game 1. So $\lvert \Pr_0[W] - \Pr_1[W] \rvert = \mathrm{Adv}(\mathcal{D})$.

Game 2 uses a new uniform word $u_i$ as pad for each $i$, also when $r_i$ has come before. Let $E$ be the event that $r_i = r_j$ for some $i \ne j$. Outside $E$ the values $R(r_i)$ are independent uniform words, because $R$ is asked at different places. So games 1 and 2, run on the same random choices, agree outside $E$. By @lem:secd-difference and the count of @eq:secd-repeats,
$$ \lvert \Pr\nolimits_1[W] - \Pr\nolimits_2[W] \rvert \le \Pr[E] \le \frac{q(q-1)}{2^{n+1}} . $$
In game 2 each $u_i \oplus m_b^i$ is uniform and independent of $b$ and of all that $\mathcal{A}$ saw before. So $b'$ is independent of $b$, and $\Pr_2[W] = \frac12$. The triangle inequality gives @eq:symc-prf-bound.

For an efficient $\mathcal{A}$ the number $q$ is at most a polynomial in $\lambda$, and $n \ge \lambda$. So both terms are negligible. A game with chosen plaintexts and $q - 1$ messages is a game with $q$ pairs in which $q - 1$ pairs have equal entries, so the bound covers it.
:::

The proof has the shape of most proofs in this chapter. First replace the keyed function by a random one. Then bound the bad event that an input repeats. Outside this event only one-time pads are left.

The second term is not a weakness of the proof. When $r_i = r_j$, the adversary holds two texts under one pad, and @eq:symc-two-time applies.

::: example ex:symc-collision (An attack at the birthday bound)
Take $n = 16$ and a uniform function $R$, so that the term $\mathrm{Adv}(\mathcal{D})$ is 0. The adversary sends the pairs $(0, i)$ for $i = 1, \ldots, 300$, where $i$ is written as a word of $\ell \ge 9$ bits. If two answers have $r_i = r_j$, it adds their second parts. The sum is $0$ in the world $b = 0$ and $i \oplus j \ne 0$ in the world $b = 1$, so it knows $b$. If no $r$ repeats, it answers with a coin.

A repeat has the probability $1 - \prod_{i=0}^{299} (1 - i/2^{16}) = 0.496$ by @prop:birthday. So the advantage is $0.248$. The bound of the theorem is $300 \cdot 299 / 2^{17} = 0.684$.
:::

With $n = 128$ the same term is about $2^{-65}$ for $q = 2^{32}$ messages and $2^{-33}$ for $q = 2^{48}$. This is why block lengths of 128 bits are standard today.

The bound also shows what a counter is good for. If the inputs $r_i$ are $1, 2, 3, \ldots$ then none repeats, and the second term is 0. A nonce is enough for this cipher, and it need not be random. For other ciphers it must be, as we shall see in @sec:symc-modes.

::: pitfall pit:symc-cpa-scope (What the definition does not say)
CPA security speaks about reading. It does not say that an adversary cannot change a ciphertext, and @eq:symc-prf-encryption permits changes of each bit. It also does not hide the length of a message, or the fact that one was sent.
:::

::: check chk:symc-cpa
1. In the cipher @eq:symc-prf-encryption the sender draws $r$ one time, on the first day, and uses it for all messages. What does @prop:symc-deterministic say?
2. Why does the definition ask that $m_0$ and $m_1$ have the same length?
3. A key encrypts $2^{40}$ messages with $n = 128$. Bound the second term of @eq:symc-prf-bound by a power of two.
:::
