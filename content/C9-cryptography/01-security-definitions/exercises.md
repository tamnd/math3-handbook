---
title: Exercises
---

::: exercise exr:secd-shift {level=1}
The ciphertext TLLATLHAAOLNHALHAUVVU comes from an English text by a shift cipher. The letters L and A come five times each, and no other letter comes more often. Try the two shifts that send the letter E to L or to A, and find the key and the text.
:::

::: exercise exr:secd-two-time {level=1}
Alice uses the one-time pad on a finite group $G$ with one key for two messages: $c_1 = m_1 k$ and $c_2 = m_2 k$.

1. Show that $c_1 c_2^{-1} = m_1 m_2^{-1}$, so an adversary who sees both ciphertexts learns this element.
2. Let $G = \{0, 1\}^5$ with $c_1 = 01101$ and $c_2 = 11100$. The adversary learns from elsewhere that $m_1 = 00111$. Find $m_2$ and $k$.
3. Why does this not contradict @thm:secd-one-time-pad?
:::

::: exercise exr:secd-negligible-six {level=1}
Which of these functions of $\lambda$ are negligible?

1. $2^{-\lambda/100}$
2. $\lambda^{-100}$
3. $\lambda^{50}\, 2^{-\sqrt\lambda}$
4. $\lambda^{-\log_2 \lambda}$
5. $2^{-10 \log_2 \lambda}$
6. the function that is $2^{-\lambda}$ for even $\lambda$ and $\lambda^{-3}$ for odd $\lambda$
:::

::: exercise exr:secd-two-forms {level=2}
Prove @prop:secd-two-forms. Where does the proof use that $b$ is a fair bit? Give an adversary with $p_0 = p_1$ that guesses right with probability $0.9$ when $\Pr[b = 1] = 0.9$.
:::

::: exercise exr:secd-tv-map {level=2}
Prove @prop:secd-tv-map with distinguishers. Then show that equality holds when $f$ is injective and uses no random choice, and give an example with $\Delta(X, Y) = 1$ and $\Delta(f(X), f(Y)) = 0$.
:::

::: exercise exr:secd-negligible-rules {level=2}
Prove the three rules of @prop:secd-negligible-rules. For each one, say how you choose $\lambda_0$.
:::

::: exercise exr:secd-five-messages {level=2}
Let $\mathcal{M} = \mathcal{Y} = \mathbb{Z}/5$, let $k$ be uniform on $\{0, 1, 2, 3\}$, and let $\mathrm{Enc}(k, m) = m + k$.

1. Find two messages and a ciphertext that violate form 3 of @prop:secd-perfect-forms.
2. Find the largest advantage of an adversary in the one-message game.
:::

::: exercise exr:secd-difference {level=2}
Prove @lem:secd-difference. Then find events with $\lvert \Pr[A] - \Pr[B] \rvert = \Pr[F] = 1/2$.
:::

::: exercise exr:secd-vigenere-game {level=2}
The Vigenère cipher has a uniform key of $t$ letters, and the messages have $n$ letters.

1. Show that it is perfectly secret for $n \le t$.
2. For $n = t + 1$ give an adversary with advantage $1/2$ in the one-message game.
:::

::: exercise exr:secd-runs {level=2}
1. How many runs does @thm:secd-amplify need for $\varepsilon = 0.01$ and $\delta = 2^{-128}$, and for $\varepsilon = 0.05$ and $\delta = 2^{-40}$?
2. An algorithm finds a secret key with probability $\varepsilon$ in each run, and a test tells whether a key is right. Show that $n \ge \log(1/\delta)/\varepsilon$ independent runs find the key except with probability at most $\delta$. Compare the numbers for $\varepsilon = 0.1$ and $\delta = 2^{-40}$ with 1387.
3. Why does the vote need $1/\varepsilon^2$ runs, but the search only $1/\varepsilon$?
:::

::: exercise exr:secd-shannon-second {level=3}
Prove part 2 of @thm:secd-shannon. Use the keys $k_m$ of the proof of part 1 for a fixed ciphertext, and compare the probabilities of these keys.
:::

::: exercise exr:secd-indist-equivalence {level=3}
Prove @prop:secd-indist-equivalence. For each claim name the distinguisher that you build, its running time, and the bound for its advantage. Then say why the proof of transitivity does not cover a chain of $\lambda$ steps.
:::

::: exercise exr:secd-approximate-secrecy {level=3}
Let $0 \le \varepsilon < 1$. Suppose that for all messages $m, m'$ of a cipher, every distinguisher between $\mathrm{Enc}(K, m)$ and $\mathrm{Enc}(K, m')$ has advantage at most $\varepsilon$, with no bound on its time. Prove $\lvert \mathcal{K} \rvert \ge (1 - \varepsilon) \lvert \mathcal{M} \rvert$. What does this say for keys of 128 bits and messages of 256 bits?
:::

::: exercise exr:secd-one-not-two {level=3}
In the two-message game $\mathcal{A}$ sends two pairs $(m_0, m_0')$ and $(m_1, m_1')$ of messages of one length. It gets $\mathrm{Enc}(k, m_b)$ and $\mathrm{Enc}(k, m_b')$ under one key, and it guesses $b$.

1. Show that every cipher whose $\mathrm{Enc}$ uses no random choice and that has two messages or more loses this game with advantage $1/2$.
2. Let a cipher be secure for one message, with keys in $\{0, 1\}^\kappa$. The new cipher draws $k \leftarrow \mathrm{Gen}$ and $r_0 \leftarrow \{0, 1\}^\kappa$ and puts $r_1 = r_0 \oplus k$. Its key is $(k, r_0)$. To encrypt $m$ it draws $j \leftarrow \{0, 1\}$ and sends $(\mathrm{Enc}(k, m), j, r_j)$. Show that it is secure for one message, and give an adversary with advantage at least $1/4$ in the two-message game.
3. Try to prove security for two messages by a hybrid argument with two steps. Which step fails?
:::

::: exercise exr:secd-unicity {level=4 source=shannon1949c}
How many letters of a substitution cipher determine the text? Shannon's estimate [@shannon1949c] uses two assumptions. Among the $26^n$ words of $n$ letters, $2^{rn}$ are meaningful texts. A wrong key decrypts the ciphertext to a uniform word.

1. Show that the expected number of wrong keys that give a meaningful text is $(26! - 1)\, 2^{rn}/26^n$.
2. Show that it is below 1 for $n \ge n_0 = \log_2 26! / (\log_2 26 - r)$. Compute $n_0$ for $r = 1.5$, an estimate for English.
3. An adversary uses only the frequencies of single letters, whose entropy is $r = 4.1758$ bits. What is $n_0$ now?
4. What does the estimate give for the one-time pad on words of $n$ letters? Name a weakness of the second assumption for the substitution cipher.
:::

::: exercise exr:secd-semantic-sampler {level=4 source=goldwassermicali1984}
Let the adversary know something about the message, which strengthens the definition of Goldwasser and Micali [@goldwassermicali1984]. Let a sampler $M(1^\lambda)$ be efficient and return $(m, h, y)$, a message $m \in \{0, 1\}^{\ell(\lambda)}$, a hint $h$ and a goal $y$. The adversary $\mathcal{A}$ gets $1^\lambda$, $\mathrm{Enc}(k, m)$ and $h$, the simulator $\mathcal{A}'$ gets $1^\lambda$ and $h$, and both want $y$. The cipher is semantically secure with hints if each efficient $\mathcal{A}$ has an efficient $\mathcal{A}'$ with this property: for each sampler the two probabilities of success differ by a negligible function.

1. Show that security for one message gives semantic security with hints.
2. Show the converse. Let the sampler run the first part of an adversary of the one-message game.
3. Let the law of $m$ and the function $f$ be arbitrary, perhaps not computable in polynomial time. Let the difference @eq:secd-semantic be at least $\varepsilon$ for some $\lambda$, with the simulator of @thm:secd-semantic. Find one message $m$ and one word $y$ with this property: the probabilities that $\mathcal{A}$ returns $y$ on encryptions of $m$ and of $0^{\ell(\lambda)}$ differ by at least $\varepsilon$.
:::

::: exercise exr:secd-compute {level=2 compute=true}
The functions `Ones` and `Best` of the package `games` give the law of the number of ones and the best distinguisher. Compute the distance of the biased pad with $\Pr[1] = 0.6$ from uniform for 10, 100 and 200 bits. Why is it enough to use the number of ones? From which length on is the distance above $1/2$?
:::

::: exercise exr:secd-lean {level=2 lean=true}
The proof of @thm:secd-one-time-pad says that for each message $m$ and each ciphertext $c$ there is exactly one key. Prove it in Lean. Mathlib has `Group.mulLeft_bijective m`, which says that the map `fun k => m * k` is bijective.

```lean
example {G : Type*} [Group G] (m c : G) : ∃! k : G, m * k = c := by
  sorry
```
:::
