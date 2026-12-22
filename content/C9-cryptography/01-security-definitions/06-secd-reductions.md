---
title: Proof by reduction
---

## Proof by reduction {#sec:secd-reductions}

For a cipher with short keys nobody knows a proof of security from nothing. Such a proof would show that $\mathrm{P} \ne \mathrm{NP}$, as the last section of this chapter explains. What we can prove is a sentence with an if: whoever breaks the scheme can also solve another problem. The proof is a program that turns the first solver into the second.

::: definition def:secd-reduction (Security reduction)
Let $\mathsf{G}$ and $\mathsf{G}'$ be security games. A **security reduction** from $\mathsf{G}'$ to $\mathsf{G}$ is an algorithm $\mathcal{B}$ that plays the adversary in $\mathsf{G}'$. It may run any adversary $\mathcal{A}$ for $\mathsf{G}$ as a subroutine, and it plays the challenger of $\mathsf{G}$ for it. It has the cost $s$ and the loss $L \ge 1$ if the following holds for all $t$ and $\varepsilon$. When $\mathcal{A}$ runs in time $t$ with advantage $\varepsilon$ in $\mathsf{G}$, then $\mathcal{B}$ and $\mathcal{A}$ together run in time at most $t + s$, and the advantage of $\mathcal{B}$ in $\mathsf{G}'$ is at least $\varepsilon / L$.
:::

In the reduction $\mathcal{B}$ sees what $\mathsf{G}'$ shows it and the messages of $\mathcal{A}$. The adversary $\mathcal{A}$ sees only the messages of $\mathcal{B}$. The first thing to prove is that these messages have the law that $\mathcal{A}$ expects from $\mathsf{G}$. Otherwise nothing is known about its advantage.

Read the definition from the end. Suppose that every adversary of time $t + s$ has advantage at most $\varepsilon'$ in $\mathsf{G}'$. Then every adversary of time $t$ has advantage at most $L\varepsilon'$ in $\mathsf{G}$. With a parameter $\lambda$, let $s$ and $L$ be at most polynomials. If every efficient adversary has negligible advantage in $\mathsf{G}'$, then so has every one in $\mathsf{G}$, by rule 2 of @prop:secd-negligible-rules.

In @cor:secd-many-samples, $\mathcal{B}$ turns a distinguisher of $k$ copies into one of a single copy. Its loss is $k$, and its cost is $k - 1$ samples. The loss has a price in bits: with $k = 2^{20}$ copies, a bound of $2^{-88}$ for one copy becomes $2^{-68}$ for all.

Now we use the method on a question that @sec:secd-games left open. The adversary of the one-message game tells apart two messages of its choice. A real adversary may want the first letter of a message, and it may know what sort of messages to expect. Does the game cover this? Look first at a cipher that fails. Let $\mathrm{Enc}'(k, m)$ be the first bit of $m$ in clear, followed by a one-time pad of the other bits. That bit may be all that matters.

We want to say that a ciphertext gives nothing that one could not compute without it. A source is a pair $(M, f)$. Here $M$ is an efficient algorithm that on $1^\lambda$ returns a message $m \in \{0, 1\}^{\ell(\lambda)}$, and $f$ is a function that can be computed in polynomial time. The adversary wants to know the word $f(m)$.

::: definition def:secd-semantic (Semantic security)
A cipher has **semantic security** if for each efficient algorithm $\mathcal{A}$ there is an efficient algorithm $\mathcal{A}'$ such that for each source $(M, f)$ the function
$$ \Bigl\lvert \Pr[\mathcal{A}(1^\lambda, \mathrm{Enc}(k, m)) = f(m)] - \Pr[\mathcal{A}'(1^\lambda) = f(m)] \Bigr\rvert $$ {#eq:secd-semantic}
is negligible. Here $m \leftarrow M(1^\lambda)$ and $k \leftarrow \mathrm{Gen}(1^\lambda)$ are independent.
:::

The adversary $\mathcal{A}$ sees one ciphertext, and it wins when it returns $f(m)$. The algorithm $\mathcal{A}'$ sees no ciphertext. It is called a simulator, and it must do as well as $\mathcal{A}$ up to a negligible error. The definition does not ask that $\mathcal{A}$ fails: if all messages start with the same bit, everybody can name that bit. The cipher $\mathrm{Enc}'$ has no semantic security. Take uniform messages and let $f(m)$ be the first bit. Then $\mathcal{A}$ is right always, and $\mathcal{A}'$ half of the time.

This definition goes back to Goldwasser and Micali [@goldwassermicali1984]. It says what users want, but it speaks of all sources and all functions. The next theorem replaces it by the small game.

::: theorem thm:secd-semantic (Indistinguishable encryptions give semantic security)
A cipher that is secure for one message has semantic security.

In exact form: let $\mathcal{A}$ be an algorithm of time $t_{\mathcal{A}}$. Let $\mathcal{A}'(1^\lambda)$ draw $k' \leftarrow \mathrm{Gen}(1^\lambda)$ and return $\mathcal{A}(1^\lambda, \mathrm{Enc}(k', 0^{\ell(\lambda)}))$. For each source $(M, f)$, computed in the times $t_M$ and $t_f$, there is an adversary $\mathcal{B}$ in the one-message game with time $t_{\mathcal{A}} + t_M + t_f + O(\ell(\lambda) + t_f)$ such that @eq:secd-semantic equals $2\,\mathrm{Adv}(\mathcal{B})$.
:::

The plan of the proof has three steps.

1. The simulator gives $\mathcal{A}$ a ciphertext of zeros.
2. $\mathcal{B}$ asks the challenger for an encryption of either the zeros or a message $m$ of the source, and tests whether $\mathcal{A}$ finds $f(m)$.
3. In one world $\mathcal{B}$ runs the real experiment, and in the other one the experiment of the simulator. The two-world form gives the equality.

::: proof
Step 1. $\mathcal{A}'$ is efficient if $\mathcal{A}$ is, since $\mathrm{Gen}$ and $\mathrm{Enc}$ are. It does not depend on the source, as the definition requires.

Step 2. $\mathcal{B}$ draws $m \leftarrow M(1^\lambda)$ and sends $m_0 = 0^{\ell(\lambda)}$ and $m_1 = m$. It gets $c = \mathrm{Enc}(k, m_b)$, runs $y = \mathcal{A}(1^\lambda, c)$, computes $f(m)$, and answers $b' = 1$ if $y = f(m)$ and $b' = 0$ otherwise. Beyond the runs of $M$, $f$ and $\mathcal{A}$ it writes two messages and compares $y$ with $f(m)$, which takes $O(\ell(\lambda) + t_f)$ steps.

Step 3. In the world $b = 1$, $\mathcal{A}$ gets an encryption of $m$ under a fresh key. So $p_1 = \Pr[\mathcal{A}(1^\lambda, \mathrm{Enc}(k, m)) = f(m)]$, the first term of @eq:secd-semantic. In the world $b = 0$, $\mathcal{A}$ gets an encryption of zeros under a fresh key, and this key is independent of $m$. So $y$ has the law of $\mathcal{A}'(1^\lambda)$ and is independent of $m$, as in the second term. Hence $p_0 = \Pr[\mathcal{A}'(1^\lambda) = f(m)]$. By @prop:secd-two-forms, $\lvert p_1 - p_0 \rvert = 2\,\mathrm{Adv}(\mathcal{B})$.

If the cipher is secure for one message and $\mathcal{A}$ is efficient, then $\mathcal{B}$ is efficient. So $\mathrm{Adv}(\mathcal{B})$ is negligible, and so is @eq:secd-semantic.
:::

The loss is 2 and the cost is one sample of the source with one value of $f$. In the original form the source also gives $\mathcal{A}$ and $\mathcal{A}'$ a hint about $m$. The theorem holds for that form with the same proof, and there the converse holds too (@exr:secd-semantic-sampler).

What does such a proof say about a real system? It says that an attack inside the model gives an attack on the assumption, with the stated loss. It leaves four things open.

- The assumption. Nobody has proved that factoring is hard, or that any cipher with short keys is secure.
- The model. The adversary of the one-message game sees one ciphertext and changes nothing. Chapters 3 and 4 show real attackers who do more.
- The loss. A loss of $2^{40}$ with keys chosen for 128 bits leaves a proved bound for 88 bits.
- The side channels. The time of a computation, the power that a chip draws and a bad source of random bits are not in the game. A proof says nothing about them.

::: check chk:secd-reductions
1. A reduction has cost $s$ and loss $L = 100$. Every adversary of time $t + s$ has advantage at most $2^{-60}$ in $\mathsf{G}'$. What follows for $\mathsf{G}$?
2. In the proof of @thm:secd-semantic, why may $\mathcal{B}$ compute $f(m)$ although $\mathcal{A}$ may not see $m$?
3. A student proves: if factoring is easy, then the scheme is broken. Is this a proof of security?
:::
