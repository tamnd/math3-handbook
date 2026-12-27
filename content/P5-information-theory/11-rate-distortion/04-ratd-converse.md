---
title: The converse
---

Until now $R(D)$ is the answer to a small problem with one letter. We now connect it with codes. A code for words has an encoder, which sends a number, and a decoder, which turns the number into an answer word.

::: definition def:ratd-code (Code with a distortion) {lean="none: not in Mathlib"}
An *$(n, M)$ code for a source* has an encoder $f : \mathcal{X}^n \to \{1, \ldots, M\}$ and a decoder $g : \{1, \ldots, M\} \to \hat{\mathcal{X}}^n$. For the source word $X^n$ the answer is $\hat X^n = g(f(X^n))$. The *rate* is $\frac{\log M}n$, and the *mean distortion* is $\mathbb{E} \, d(X^n, \hat X^n)$.
:::

The mean is taken over the source word, and by @eq:ratd-word-distortion also over the $n$ places. One place can be worse than another, and one word can be worse than another.

The code of the opening that stores 500 of 1000 bits is an example. Its first 500 places have the distortion 0, and the others have the distortion $\frac12$. For the source the mean over the places matters, and this is $\frac14$.

The converse says that no code beats $R(D)$. Its main step is about any two random words, so we state it for them.

::: lemma lem:ratd-words (Words need the sum) {lean="none: not in Mathlib"}
Let $X_1, \ldots, X_n$ be independent with the law $p$, and let $\hat X^n$ be a random word of answers with any joint law with $X^n$. Let $D' = \mathbb{E} \, d(X^n, \hat X^n)$. Then $D' \ge D_{\min}$ and
$$ I(X^n; \hat X^n) \ge \sum_{i=1}^n I(X_i; \hat X_i) \ge n R(D') . $$ {#eq:ratd-words}
:::

::: proof
*The first inequality.* By the chain rule (@thm:entr-chain-rule) and the independence of the $X_i$,
$$ I(X^n; \hat X^n) = H(X^n) - H(X^n \mid \hat X^n) = \sum_{i=1}^n \big( H(X_i) - H(X_i \mid X^{i-1}, \hat X^n) \big) . $$
A condition less does not lower the entropy (@thm:entr-conditioning), so $H(X_i \mid X^{i-1}, \hat X^n) \le H(X_i \mid \hat X_i)$. Each term of the sum is at least $I(X_i; \hat X_i)$.

*The second inequality.* Let $D_i = \mathbb{E} \, d(X_i, \hat X_i)$. The pair $(X_i, \hat X_i)$ belongs to a test channel with the distortion $D_i$. So $D_i \ge D_{\min}$ and $I(X_i; \hat X_i) \ge R(D_i)$. The function $R$ is convex (@thm:ratd-function), and $D'$ is the mean of the $D_i$. Jensen's inequality for finite sums (@prop:jensen-finite) gives $\frac1n \sum_i R(D_i) \ge R(D')$.
:::

Compare this with @thm:cpty-n-letters. For a channel without memory, words carry at most the sum of the letters. For a source without memory, words need at least the sum.

::: theorem thm:ratd-converse (Converse for codes with a distortion) {lean="none: not in Mathlib"}
Let the source letters be independent with the law $p$. For each $n \ge 1$, each $(n, M)$ code with a mean distortion of at most $D$ has $D \ge D_{\min}$ and
$$ \frac{\log M}n \ge R(D) . $$ {#eq:ratd-converse}
The same holds if the encoder and the decoder use random numbers that are independent of $X^n$ and have finitely many values.
:::

::: proof
First suppose that the code has no random numbers. Its answer word $\hat X^n$ has at most $M$ values. So $\log M \ge H(\hat X^n) \ge I(X^n; \hat X^n) \ge n R(D')$ by @lem:ratd-words, where $D' \le D$ is the mean distortion. $R$ does not increase, so $R(D') \ge R(D)$.

With random numbers $U$, each value $u$ gives a code without them. The mean distortion is the mean of the distortions $D'_u$ of these codes. So $D'_u \le D$ for at least one $u$, and the first part applies to this code.
:::

The proof uses that $R$ is convex and does not increase. It does not use the continuity. The theorem holds for every length $n$. A long word is not needed for the converse, and a short word cannot escape from it.

::: example ex:ratd-thousand (A thousand fair bits)
Each code that puts 1000 fair bits into 500 bits has a mean share $D$ of errors with $1 - h(D) \le \frac12$, so $D \ge 0.11002$. That makes at least 110.02 errors in the mean. The random tables of @prop:ratd-random-table have 111.72 errors in the mean over all tables. So at least one table has at most 111.72 errors, and the best code lies between the two numbers.

For three bits in one bit the converse gives $1 - h(D) \le \frac13$, so $D \ge 0.1739$. The majority code has the share 0.25. No code for three bits comes nearer: a table with two words has a mean distance of at least $\frac68$, since at most two of the eight words have the distance 0.
:::

::: pitfall pit:ratd-mean (A mean over the places)
The bound $D$ is for the mean of all places and all source words. A code with $D = 0.1$ may have words with a share of errors of 0.4, and it may have places that are always right. If each word must have a share of at most $D$, the code satisfies the mean also, and the converse still holds.
:::

::: check chk:ratd-converse
1. A code stores 100 throws of a fair die in 50 bits. Which equation gives the least possible share of errors?
2. Where does the proof of @lem:ratd-words use that the letters $X_i$ are independent? Find two dependent bits and an answer for which the first inequality of @eq:ratd-words fails.
3. A code has the mean distortion $D_{\max}$ and the rate 0. Does it contradict the converse?
:::
