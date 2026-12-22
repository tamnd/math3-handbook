---
title: Solutions
---

## Check yourself

::: answer chk:secd-opening
1. It has $26^5 = 11881376$ keys. The adversary solves 5 shift ciphers with 26 keys each, so it tests 130 letters.
2. The counts are 3, 2 and 1, also after the substitution. So $I = (3 \cdot 2 + 2 \cdot 1 + 0)/(6 \cdot 5) = 8/30 = 0.267$.
3. Yes, with a set $\mathcal{K}$ of one element. Whoever reads the program knows $\mathrm{Dec}$ and the only key, and can decrypt every message of every customer. No claim of security that follows Kerckhoffs's principle holds for it.
:::

::: answer chk:secd-perfect
1. Take $m = \texttt{AA}$, $m' = \texttt{AB}$ and $c = \texttt{XX}$. The probabilities are $1/26$ and 0.
2. No. It has 255 keys and 256 messages, against part 1 of @thm:secd-shannon. The adversary who sees $c$ knows that $m \ne c$.
3. It needs at least 7 keys, by @thm:secd-shannon. The pad on $\mathbb{Z}/7$ has 7.
:::

::: answer chk:secd-games
1. $p_0 = p_1 = 1$, $\Pr[b' = b] = 1/2$ and the advantage is 0.
2. By @eq:secd-two-forms, $\Pr[b' = b] = 1/2 + (0.3 - 0.7)/2 = 0.3$, and the advantage is $0.2$. It exchanges its answers 0 and 1.
3. It sends $m_0 = \texttt{AA}$ and $m_1 = \texttt{AB}$, and answers 0 if the two letters of $c$ are equal. A shift keeps equal letters equal and different letters different, so it always wins.
:::

::: answer chk:secd-distinguish
1. $\Delta(X, Y) = \frac12(3 \cdot \frac1{12} + \frac14) = \frac14$. A best distinguisher returns 1 on the value 4 only.
2. The true distance is $0.256150$. The hybrid bound is an upper bound, and it need not be reached.
3. A distinguisher of one copy with advantage $2^{-20}/2^{10} = 2^{-30}$, which also draws $2^{10} - 1$ samples.
:::

::: answer chk:secd-efficient
1. It is not efficient, since $\log_2 \lambda$ passes each fixed exponent. For the same reason the inverse is below $\lambda^{-c}$ as soon as $\log_2 \lambda \ge c$, so it is negligible.
2. No. For $c = 6$ the bound $\lambda^{-6}$ fails at all powers of 2 above 1, so there is no $\lambda_0$.
3. A step writes one letter, so the efficient algorithms $\mathrm{Enc}$ and $\mathcal{A}$ can read and write only words of polynomial length.
:::

::: answer chk:secd-reductions
1. Every adversary of time $t$ has advantage at most $100 \cdot 2^{-60}$ in $\mathsf{G}$, which is below $2^{-53}$.
2. $\mathcal{B}$ drew $m$ itself, so it knows $m$. The game $\mathsf{G}'$ hides only the bit $b$ and the key from $\mathcal{B}$. What counts for $\mathcal{A}$ is that it sees one ciphertext with the right law.
3. No, it has the wrong direction. It gives an attack when factoring is easy. A proof of security must show that whoever breaks the scheme can factor.
:::

::: answer chk:secd-game-hopping
1. It gives $q(q-1)/2^{65}$, about $1/2$. This is of little use, since the two games may then differ by a half.
2. The difference is at most $2^{-80} + 0 + 2^{-80} + 2^{-79} = 2^{-78}$.
3. It becomes 100 times as large. When $\delta$ is squared, $\log(1/\delta)$ doubles, and so does the number of runs.
:::

::: answer chk:secd-link-d12
1. For the pad every pair $(m, c)$ has a key. The answer is yes for each $m_0$ in both worlds, so it tells nothing. The argument needs more messages than keys.
2. NP-hardness allows an algorithm that breaks the cipher for nearly all keys and fails on a few. A user with a random key is then not safe.
3. It is the certificate for the answer yes. The test computes $\mathrm{Dec}(k, c)$ and compares it with $m$.
:::

## Exercises

::: solution exr:secd-shift
The shift that sends E to L is 7, and going back by 7 gives MEETMEATTHEGATEATNOON, which is MEET ME AT THE GATE AT NOON. The shift that sends E to A is 22, and going back by 22 starts with XPPEXP, which is no English text. So the key is 7, the letter H.
:::

::: solution exr:secd-two-time
1. $c_1 c_2^{-1} = m_1 k (m_2 k)^{-1} = m_1 k k^{-1} m_2^{-1} = m_1 m_2^{-1}$.
2. $k = m_1 \oplus c_1 = 00111 \oplus 01101 = 01010$, and $m_2 = c_2 \oplus k = 11100 \oplus 01010 = 10110$. As a test, $c_1 \oplus c_2 = 10001 = m_1 \oplus m_2$.
3. The theorem speaks of one message under one key. The two messages together are one message of $G \times G$. That set has $\lvert G \rvert^2$ elements and there are only $\lvert G \rvert$ keys, so for $\lvert G \rvert > 1$ @thm:secd-shannon excludes perfect secrecy.
:::

::: solution exr:secd-negligible-six
Functions 1, 3 and 4 are negligible. For a function $2^{-g(\lambda)}$ the condition @eq:secd-negligible is $g(\lambda) \ge c \log_2 \lambda$ for all large $\lambda$.

1. Here $g = \lambda/100$, which passes each multiple of $\log_2 \lambda$.
2. It fails for $c = 101$.
3. Here $g = \sqrt\lambda - 50 \log_2 \lambda$, and $\sqrt\lambda$ passes $(50 + c) \log_2 \lambda$ for each $c$.
4. Here $g = (\log_2 \lambda)^2$, and $\log_2 \lambda \ge c$ for $\lambda \ge 2^c$.
5. This is $\lambda^{-10}$, which fails for $c = 11$.
6. It fails for $c = 4$ at all odd $\lambda > 1$. The even $\lambda$ do not help, since the condition speaks of all large $\lambda$.
:::

::: solution exr:secd-two-forms
By the law of total probability and $\Pr[b = 0] = \Pr[b = 1] = \frac12$,
$$ \Pr[b' = b] = \tfrac12 \Pr[b' = 0 \mid b = 0] + \tfrac12 \Pr[b' = 1 \mid b = 1] = \tfrac12 (1 - p_0) + \tfrac12 p_1 . $$
Subtract $\frac12$ and take absolute values. The fair bit gives the two weights $\frac12$. If $\Pr[b = 1] = 0.9$, the adversary that always answers 1 has $p_0 = p_1 = 1$ and is right with probability $0.9$, although it learns nothing.
:::

::: solution exr:secd-tv-map
Let $\mathcal{D}$ be a best distinguisher between $f(X)$ and $f(Y)$, which exists by @prop:secd-tv-optimal. The algorithm $\mathcal{D}'(x) = \mathcal{D}(f(x))$ is a distinguisher between $X$ and $Y$, since the random choices of $f$ are independent of the input. Its advantage is that of $\mathcal{D}$. So $\Delta(f(X), f(Y)) = \mathrm{Adv}(\mathcal{D}) = \mathrm{Adv}(\mathcal{D}') \le \Delta(X, Y)$.

If $f$ is injective with no random choice, some map $g$ from $T$ to $S$ has $g(f(x)) = x$ for all $x$. The inequality for $g$ gives $\Delta(X, Y) \le \Delta(f(X), f(Y))$, so equality holds. For the example let $X = 0$ and $Y = 1$ always, and let $f$ be constant.
:::

::: solution exr:secd-negligible-rules
1. Let $c$ be given. Choose $\lambda_0 \ge 2$ such that $\nu$ and $\nu'$ are at most $\lambda^{-(c+1)}$ from $\lambda_0$ on. Then $\nu(\lambda) + \nu'(\lambda) \le 2\lambda^{-(c+1)} \le \lambda^{-c}$, since $\lambda \ge 2$. For $\mu \le \nu$ the $\lambda_0$ of $\nu$ serves.
2. There are positive integers $C$ and $d$ with $p(\lambda) \le C\lambda^d$ for all $\lambda \ge 1$: take $d$ at least the degree and $C$ at least the sum of the absolute values of the coefficients. Choose $\lambda_0 \ge C$ such that $\nu(\lambda) \le \lambda^{-(c + d + 1)}$ from $\lambda_0$ on. Then $p(\lambda)\nu(\lambda) \le C\lambda^{-c-1} \le \lambda^{-c}$.
3. The sum has at most $p(\lambda)$ terms, and each is at most $\nu(\lambda)$. So it is at most $p(\lambda)\nu(\lambda)$. Rule 2 and the second part of rule 1 finish the proof, with the $\lambda_0$ of rule 2.
:::

::: solution exr:secd-five-messages
1. Take $m = 0$, $m' = 1$ and $c = 4$. The message 0 needs the key 4, which does not exist, so its probability is 0. The message 1 needs the key 3, so its probability is $1/4$.
2. The ciphertext of $m$ is uniform on the four elements other than $m + 4$. For $m \ne m'$ the two laws differ only at $m + 4$ and $m' + 4$, by $1/4$ each. So their distance is $\frac12(\frac14 + \frac14) = \frac14$. For $m = m'$ it is 0. By @prop:secd-tv-optimal the best difference of two worlds is $1/4$, and by @prop:secd-two-forms the best advantage is $1/8$. An adversary with random choices of $m_0$ and $m_1$ has an average of such values, so it does no better.
:::

::: solution exr:secd-difference
Split $A$ and $B$ by $F$. Since $\Pr[A \setminus F] = \Pr[B \setminus F]$,
$$ \Pr[A] - \Pr[B] = \Pr[A \cap F] - \Pr[B \cap F] . $$
Both terms on the right lie between 0 and $\Pr[F]$, so their difference lies between $-\Pr[F]$ and $\Pr[F]$. For the example toss a fair coin, let $A = F$ be the event of heads, and let $B$ be empty. Then $A \setminus F$ and $B \setminus F$ are empty, and $\lvert \Pr[A] - \Pr[B] \rvert = \frac12 = \Pr[F]$.
:::

::: solution exr:secd-vigenere-game
1. For $n \le t$ the cipher adds the first $n$ letters of the key to the message. These letters are uniform on the group $(\mathbb{Z}/26)^n$. So on the message it is the one-time pad of this group, and @thm:secd-one-time-pad gives form 3 of @prop:secd-perfect-forms. The other key letters are not used.
2. The letters 1 and $t + 1$ of the message move by the same key letter. The adversary sends $m_0 = \texttt{A} \cdots \texttt{AA}$ and $m_1 = \texttt{A} \cdots \texttt{AB}$, both of $t + 1$ letters. It answers 0 if the first and the last letter of $c$ are equal, and 1 otherwise. It is always right.
:::

::: solution exr:secd-runs
1. $128 \log 2/(2 \cdot 0.0001) = 443614.2$, so 443615 runs. $40 \log 2/(2 \cdot 0.0025) = 5545.2$, so 5546 runs.
2. All $n$ runs fail with probability $(1 - \varepsilon)^n \le e^{-\varepsilon n}$, and this is at most $\delta$ for $n \ge \log(1/\delta)/\varepsilon$. For the given numbers $40 \log 2/0.1 = 277.3$, so 278 runs are enough in place of 1387.
3. In the search one success ends the work, and the test shows it. In the vote no single answer can be checked. The surplus of right answers is about $2\varepsilon n$, and it must be larger than the random variation, which is of size $\sqrt n$. This needs $n$ of size $1/\varepsilon^2$.
:::

::: solution exr:secd-shannon-second
Let $N = \lvert \mathcal{K} \rvert = \lvert \mathcal{M} \rvert = \lvert \mathcal{Y} \rvert$. After @thm:secd-shannon we saw that $\mathrm{Enc}$ uses no random choice when $\lvert \mathcal{M} \rvert = \lvert \mathcal{Y} \rvert$.

Let the key be uniform and let each pair $(m, c)$ have exactly one key. Then $\Pr[\mathrm{Enc}(K, m) = c] = 1/N$ for all $m$ and $c$, and form 3 of @prop:secd-perfect-forms holds.

Now let the cipher be perfectly secret. For a fixed key the map $m \mapsto \mathrm{Enc}(k, m)$ is injective by correctness, and so it is a bijection from $\mathcal{M}$ to $\mathcal{Y}$. Fix $c \in \mathcal{Y}$. Under any key some message goes to $c$, and by @def:secd-cipher each key has a positive probability. So $\Pr[\mathrm{Enc}(K, m) = c] > 0$ for some $m$, and by form 3 for every $m$. For each $m$ pick a key $k_m$ with $\mathrm{Enc}(k_m, m) = c$. By the proof of part 1 the keys $k_m$ are different. There are $N$ of them, so every key is some $k_m$. If a key $k$ sends $m$ to $c$ and $k = k_{m'}$, then $m = \mathrm{Dec}(k, c) = m'$. So $k_m$ is the only key for the pair $(m, c)$. Hence $\Pr[K = k_m] = \Pr[\mathrm{Enc}(K, m) = c]$, and by form 3 this number is the same for all $m$. All $N$ keys have the same probability, so the key is uniform.
:::

::: solution exr:secd-indist-equivalence
1. Let $\mathcal{D}$ be an efficient distinguisher, and write $a_X(\lambda) = \Pr[\mathcal{D}(1^\lambda, X_\lambda) = 1]$, and $a_Y$, $a_Z$ in the same way. Reflexivity: $\lvert a_X - a_X \rvert = 0$. Symmetry: $\lvert a_X - a_Y \rvert = \lvert a_Y - a_X \rvert$. Transitivity: the same $\mathcal{D}$, with the same time, is a distinguisher for all three pairs, and $\lvert a_X - a_Z \rvert \le \lvert a_X - a_Y \rvert + \lvert a_Y - a_Z \rvert$. Both terms are negligible by hypothesis, and rule 1 of @prop:secd-negligible-rules applies.
2. Let $\mathcal{D}$ be an efficient distinguisher for the images. Let $\mathcal{D}'(1^\lambda, z) = \mathcal{D}(1^\lambda, f(1^\lambda, z))$. Its time is at most the sum of the two polynomials for $f$ and $\mathcal{D}$, so it is efficient. Its advantage between $X$ and $Y$ is that of $\mathcal{D}$ between the images, and it is negligible. The images are words of polynomial length, since $f$ has no time to write more.
3. For each $\lambda$, @prop:secd-tv-optimal bounds the advantage of every $\mathcal{D}$ by $\Delta(X_\lambda, Y_\lambda)$. Rule 1 of @prop:secd-negligible-rules applies.

For a chain of $\lambda$ steps the triangle inequality gives a sum of $\lambda$ functions. Each one is negligible, but their $\lambda_0$ may grow from step to step, as in the pitfall @pit:secd-common-bound. One needs a common bound, for example one distinguisher that takes a random step.
:::

::: solution exr:secd-approximate-secrecy
For a ciphertext $c$ let $S(c) = \{\mathrm{Dec}(k', c) : k' \in \mathcal{K}\}$. It has at most $\lvert \mathcal{K} \rvert$ elements. Fix a message $u$ and let $C = \mathrm{Enc}(K, u)$. For a message $m$ let $\mathcal{D}_m$ return 1 if $m \in S(c)$. On $\mathrm{Enc}(K, m)$ it always returns 1, by correctness. So the hypothesis gives $\Pr[m \in S(C)] \ge 1 - \varepsilon$. The sum over all $m$ is
$$ (1 - \varepsilon) \lvert \mathcal{M} \rvert \le \sum_{m \in \mathcal{M}} \Pr[m \in S(C)] = \mathbb{E}\bigl[\lvert S(C) \cap \mathcal{M} \rvert\bigr] \le \lvert \mathcal{K} \rvert . $$
For $\lvert \mathcal{K} \rvert = 2^{128}$ and $\lvert \mathcal{M} \rvert = 2^{256}$ this gives $\varepsilon \ge 1 - 2^{-128}$. So for some pair of messages an adversary with no bound on its time is nearly always right. A small error does not save short keys. Only a bound on the time can do it.
:::

::: solution exr:secd-one-not-two
1. Let $u \ne v$ be messages. $\mathcal{A}$ sends the pairs $(u, u)$ and $(u, v)$. For $b = 0$ the two ciphertexts are equal, since $\mathrm{Enc}$ uses no random choice. For $b = 1$ they are different by correctness. So $\mathcal{A}$ is always right.
2. For one message: let $\mathcal{A}$ attack the new cipher. $\mathcal{B}$ attacks the old one. It passes on $m_0$ and $m_1$, gets $c$, draws $j \leftarrow \{0, 1\}$ and $r \leftarrow \{0, 1\}^\kappa$, gives $(c, j, r)$ to $\mathcal{A}$ and returns its answer. In the new cipher $r_0$ is uniform and independent of $k$, and so is $r_1 = r_0 \oplus k$. So $r_j$ is uniform and independent of $k$, $m_b$, $j$ and $c$, and $\mathcal{A}$ sees the right law. Hence $\mathrm{Adv}(\mathcal{B}) = \mathrm{Adv}(\mathcal{A})$, with the loss 1. For two messages: $\mathcal{A}$ sends $(u, u)$ and $(u, v)$ again. With probability $\frac12$ the two bits $j$ are different. Then it computes $k = r_0 \oplus r_1$ and decrypts the second ciphertext, so it is right. Otherwise it answers by a fair coin. It is right with probability $\frac12 + \frac12 \cdot \frac12 = \frac34$, and its advantage is $\frac14$.
3. The hybrids are the encryptions of $(m_0, m_0')$, $(m_1, m_0')$ and $(m_1, m_1')$. For the first step $\mathcal{B}$ gets an encryption of $m_0$ or $m_1$ under a hidden key $k$. It must then give $\mathcal{A}$ an encryption of $m_0'$ under the same $k$. It cannot make it, and the one-message game does not offer it. Both steps fail for this reason.
:::

::: hint exr:secd-unicity
1. A wrong key gives a uniform word, which is meaningful with probability $2^{rn}/26^n$. The expectation is linear, so no independence of the keys is needed.
2. Drop the $-1$ and take logarithms to the base 2: the bound is $2^{\log_2 26! - n(\log_2 26 - r)}$, and the $-1$ makes the inequality strict. With $\log_2 26! = 88.38$ and $\log_2 26 = 4.700$ you get $n_0 = 88.38/3.200 = 27.6$, so 28 letters.
3. $n_0 = 168.5$, so 169 letters. The text of this chapter has 541.
4. The pad has $26^n$ keys, so $\log_2 26^n - n(\log_2 26 - r) = rn$ grows with $n$. For $r > 0$ no length is enough. For the weakness, note that two keys that differ only on letters missing from the text decrypt the ciphertext to the same word. In 28 letters many letters are missing. So the estimate should count texts and not keys.
:::

::: solution exr:secd-semantic-sampler
1. The simulator $\mathcal{A}'(1^\lambda, h)$ draws a fresh key $k'$ and returns $\mathcal{A}(1^\lambda, \mathrm{Enc}(k', 0^{\ell(\lambda)}), h)$. Given a sampler, $\mathcal{B}$ draws $(m, h, y)$, sends $m_0 = 0^{\ell(\lambda)}$ and $m_1 = m$, runs $\mathcal{A}$ on $c$ and $h$, and answers 1 if the output is $y$. As in the proof of @thm:secd-semantic, $p_1$ and $p_0$ are the probabilities of success of $\mathcal{A}$ and of $\mathcal{A}'$, and their difference is $2\,\mathrm{Adv}(\mathcal{B})$. The proof never uses that $y$ is a function of $m$.
2. Let $\mathcal{A}$ be an efficient adversary in the one-message game. The sampler runs its first part, which gives $m_0$, $m_1$ and the state $\sigma$ of $\mathcal{A}$. It draws $b \leftarrow \{0, 1\}$ and returns $m = m_b$, $h = (m_0, m_1, \sigma)$ and $y = b$. Let the algorithm with hints be the second part of $\mathcal{A}$. It succeeds with probability $\Pr[b' = b]$. Every $\mathcal{A}'$ sees only $h$, which is independent of $b$, so it succeeds with probability at most $\frac12$. The definition only bounds a difference, so take also the algorithm that returns $1 - b'$. It succeeds with probability $1 - \Pr[b' = b]$. The hypothesis gives $\Pr[b' = b] \le \frac12 + \nu(\lambda)$ and $1 - \Pr[b' = b] \le \frac12 + \nu'(\lambda)$ with negligible $\nu$ and $\nu'$. So $\mathrm{Adv}(\mathcal{A}) \le \nu + \nu'$.
3. For a message $m$ let $g(m) = \Pr[\mathcal{A}(1^\lambda, \mathrm{Enc}(k, m)) = f(m)] - \Pr[\mathcal{A}(1^\lambda, \mathrm{Enc}(k', 0^{\ell(\lambda)})) = f(m)]$. Since $m$ is independent of the keys, @eq:secd-semantic is $\lvert \mathbb{E}[g(m)] \rvert$ over the law of $m$. An average of absolute value at least $\varepsilon$ needs a value with $\lvert g(m) \rvert \ge \varepsilon$. Take this $m$ and $y = f(m)$. An adversary who has $m$ and $y$ as advice for this $\lambda$ then has advantage at least $\varepsilon/2$ in the one-message game.
:::

::: solution exr:secd-compute
All words with $j$ ones have the same probability under both laws. So the difference of the two laws has one sign on them, and the sum in @eq:secd-tv may be taken over $j$. The program prints the following distances.

| Bits | Distance |
| --- | --- |
| 10 | 0.256150 |
| 100 | 0.685472 |
| 200 | 0.845593 |

The distance is above $1/2$ from 45 bits on.
:::

::: solution exr:secd-lean
```lean
example {G : Type*} [Group G] (m c : G) : ∃! k : G, m * k = c := by
  exact (Group.mulLeft_bijective m).existsUnique c
```
A bijective map takes each value exactly one time, and `Function.Bijective.existsUnique` states this. The same proof covers a pad on any group, finite or not. Only the uniform key needs a finite group.
:::
