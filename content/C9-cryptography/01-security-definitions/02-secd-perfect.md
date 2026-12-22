---
title: Perfect secrecy
---

## Perfect secrecy {#sec:secd-perfect}

Encipher one of the words NO, OK and MM by a substitution cipher with a uniform key. A ciphertext with two equal letters shows that the message was MM. A ciphertext with two different letters excludes MM. The adversary has learned something, with no key and with no computing at all. What would it mean that a ciphertext teaches nothing?

::: definition def:secd-perfect-secrecy (Perfect secrecy)
Let $M$ be a random message in $\mathcal{M}$ with any law. Let $K$ be a key drawn by $\mathrm{Gen}$, independent of $M$, and let $C = \mathrm{Enc}(K, M)$, where the random choices of $\mathrm{Enc}$ are independent of $K$ and $M$. The cipher has **perfect secrecy** if for each law of $M$ the variables $M$ and $C$ are independent:
$$ \Pr[M = m, C = c] = \Pr[M = m] \Pr[C = c] \quad \text{for all } m \in \mathcal{M},\ c \in \mathcal{Y} . $$ {#eq:secd-perfect}
:::

The adversary of this definition knows the cipher and the law of $M$, sees one ciphertext $C$, and has no limit on its computing power. It wins when $C$ changes the probability of some message. The words NO, OK and MM show that the substitution cipher on two letters is not perfectly secret.

::: proposition prop:secd-perfect-forms (Two equivalent forms)
For a cipher the following are equivalent.

1. The cipher is perfectly secret.
2. For each law of $M$, each $m$, and each $c$ with $\Pr[C = c] > 0$, the ciphertext does not change the probability of the message: $\Pr[M = m \mid C = c] = \Pr[M = m]$.
3. For all $m, m' \in \mathcal{M}$ and each $c \in \mathcal{Y}$, $\Pr[\mathrm{Enc}(K, m) = c] = \Pr[\mathrm{Enc}(K, m') = c]$.
:::

::: proof
1 and 2 are equivalent. If $\Pr[C = c] > 0$, divide @eq:secd-perfect by $\Pr[C = c]$. If $\Pr[C = c] = 0$, both sides of @eq:secd-perfect are 0.

1 implies 3. Let $M$ be uniform on $\mathcal{M}$. Since $K$ and the choices of $\mathrm{Enc}$ are independent of $M$, independence of $M$ and $C$ gives $\Pr[\mathrm{Enc}(K, m) = c] = \Pr[C = c \mid M = m] = \Pr[C = c]$. The right side does not depend on $m$.

3 implies 2. Let $q_c$ be the common value of $\Pr[\mathrm{Enc}(K, m) = c]$ for all $m$. Let $\Pr[C = c] > 0$ and $\Pr[M = m] > 0$. Take the sums over the $m'$ with $\Pr[M = m'] > 0$. Bayes's rule (@thm:bayes) gives
$$ \Pr[M = m \mid C = c] = \frac{q_c \Pr[M = m]}{\sum_{m'} q_c \Pr[M = m']} = \Pr[M = m] . $$
If $\Pr[M = m] = 0$, both sides of 2 are 0.
:::

Form 3 has no law of messages in it. It says that the ciphertexts of any two messages have the same law.

In 1926 Vernam described a telegraph that adds a tape of key letters to the message [@vernam1926]. With a random tape as long as the message, used one time, this is the **one-time pad**. We state it for any finite group. For words of $n$ bits the group is $\{0, 1\}^n$ with $\oplus$, the sum modulo 2 bit by bit, and each element is its own inverse.

::: theorem thm:secd-one-time-pad (The one-time pad)
Let $G$ be a finite group, written with products, and let $\mathcal{K} = \mathcal{M} = \mathcal{Y} = G$. Let $\mathrm{Gen}$ draw $k \leftarrow G$ uniformly, and let $\mathrm{Enc}(k, m) = mk$ and $\mathrm{Dec}(k, c) = ck^{-1}$. This cipher is perfectly secret, and each ciphertext is uniform on $G$.
:::

::: proof
The cipher is correct, since $(mk)k^{-1} = m$. Fix $m$ and $c$. The equation $mk = c$ has exactly one solution, $k = m^{-1}c$. So $\Pr[\mathrm{Enc}(K, m) = c] = \Pr[K = m^{-1}c] = 1/\lvert G \rvert$. This does not depend on $m$, so @prop:secd-perfect-forms gives perfect secrecy. For any law of $M$ independent of $K$, the average over $M$ is $1/\lvert G \rvert$ again.
:::

::: example ex:secd-pad-table (The pad on Z/4)
Take $G = \mathbb{Z}/4$ with sums, and let $M$ have the law $0.4, 0.3, 0.2, 0.1$ on $0, 1, 2, 3$. Panel (a) of @fig:secd-pad-table shows the joint law of $M$ and $C = M + K$ for a uniform key. Each row is constant: the row of $m$ holds $\Pr[M = m]/4$ four times. Each column has the sum $1/4$. Given $C = 0$, the message 0 has the probability $0.1/0.25 = 0.4$, as before.

In panel (b) the key has the law $0.4, 0.2, 0.2, 0.2$. Now $\Pr[C = 0] = 0.16 + 0.06 + 0.04 + 0.02 = 0.28$. Given $C = 0$, the message 0 has the probability $0.16/0.28 = 0.571429$. The ciphertext has raised it from $0.4$.
:::

::: figure fig:secd-pad-table {fig=c9-secd-pad-table width=0.94}
The joint law of the message $m$ (rows) and the ciphertext $c = m + k$ (columns) on $\mathbb{Z}/4$. (a) The key is uniform, and each row is constant. (b) The key 0 has probability $0.4$ and the others $0.2$ each, and the diagonal shows it.
:::

The pad has two costs. The key is as long as the message, and it serves one time: two ciphertexts under one key give away $m_1 m_2^{-1}$ (@exr:secd-two-time). Is there a better cipher? Shannon proved in 1949 that there is none, as long as the secrecy is perfect [@shannon1949c].

::: theorem thm:secd-shannon (Shannon's theorem)
Let a cipher be perfectly secret.

1. It has at least as many keys as messages: $\lvert \mathcal{K} \rvert \ge \lvert \mathcal{M} \rvert$.

Now let $(\mathrm{Gen}, \mathrm{Enc}, \mathrm{Dec})$ be any cipher with $\lvert \mathcal{K} \rvert = \lvert \mathcal{M} \rvert = \lvert \mathcal{Y} \rvert$.

2. It is perfectly secret if and only if the key is uniform and for each $m \in \mathcal{M}$ and $c \in \mathcal{Y}$ there is exactly one key $k$ with $\mathrm{Enc}(k, m) = c$.
:::

In part 2 the encryption uses no random choice. For a fixed key the sets of possible ciphertexts of the $\lvert \mathcal{M} \rvert$ messages are disjoint, by correctness, and not empty. They lie in a set of $\lvert \mathcal{M} \rvert$ elements, so each of them has one element.

::: proof
Part 1. Fix a message $m_0$ and a ciphertext $c$ with $\Pr[\mathrm{Enc}(K, m_0) = c] > 0$. By form 3 of @prop:secd-perfect-forms, $\Pr[\mathrm{Enc}(K, m) = c] > 0$ for each $m$. So for each $m$ there is a key $k_m$ under which $m$ can become $c$, and correctness gives $\mathrm{Dec}(k_m, c) = m$. If $k_m = k_{m'}$, then $m = \mathrm{Dec}(k_m, c) = \mathrm{Dec}(k_{m'}, c) = m'$. So the keys $k_m$ are different for different messages, and $\lvert \mathcal{K} \rvert \ge \lvert \mathcal{M} \rvert$.

Part 2 is @exr:secd-shannon-second, with a full solution.
:::

The proof is an attack. When there are fewer keys than messages, decrypt $c$ under every key. The messages that never appear are excluded. The ciphers in daily use have keys of 128 or 256 bits, so none of them is perfectly secret for longer messages. The rest of the chapter finds a weaker definition that short keys can reach.

::: pitfall pit:secd-perfect (Perfect secrecy covers one ciphertext)
@def:secd-perfect-secrecy speaks of one ciphertext and of an adversary who only listens. Whoever flips a bit of $c$ in the pad on bits flips the same bit of the message. Chapter 4 treats this attack.
:::

::: check chk:secd-perfect
1. Let $\mathcal{M}$ be the set of all words of two letters. Which pair of messages and which ciphertext violate form 3 of @prop:secd-perfect-forms for the substitution cipher?
2. A user removes the key 0 from the pad on $\{0, 1\}^8$, because it leaves the message as it is. Is the new cipher perfectly secret?
3. A cipher sends one of the seven days of the week. How many keys does it need at least for perfect secrecy, and which cipher has that number?
:::
