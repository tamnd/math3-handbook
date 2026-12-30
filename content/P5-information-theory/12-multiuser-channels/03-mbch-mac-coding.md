---
title: Coding for two senders
---

A random code for one sender works, because a wrong codeword has nothing to do with the output. With two senders there are three ways to be wrong. The receiver may miss Anna's message, Ben's message, or both. In each case a different part of the input has nothing to do with the output. This gives the three sides of the pentagon.

## A stranger that knows part of the truth

We need typical words for three letters. Let $(U, X, Y)$ have a joint law $p(u, x, y)$ on finite alphabets, and let $\varepsilon > 0$. As in @rem:ccth-many, a triple of words $(u^n, x^n, y^n)$ is *typical* if $p(u^n, x^n, y^n) > 0$ and
$$ \Big| \frac1n \log \frac1{p(\cdot)} - H(\cdot) \Big| \le \varepsilon $$ {#eq:mbch-typical}
for each of the seven groups $U$, $X$, $Y$, $(U, X)$, $(U, Y)$, $(X, Y)$ and $(U, X, Y)$. For $n$ independent triples with the law $p$ each of the seven conditions holds with a chance that goes to 1, by Chebyshev's inequality as in @thm:ccth-joint-aep. By the union bound (@thm:union-bound) all seven hold with a chance that goes to 1.

The third part of @thm:ccth-joint-aep is about two words that are independent. Here the false word $x^n$ is made from the true word $u^n$, and it is independent of $y^n$ only when $u^n$ is given.

::: lemma lem:mbch-conditional-typical (A false word next to a true one) {lean="none: not in Mathlib"}
Let $u^n$ and $y^n$ be fixed words with $p(u^n) > 0$. Let $X'^n$ have independent letters, and let $X'_i$ have the law $p(x \mid u_i)$. Then
$$ \mathbb{P}\big( (u^n, X'^n, y^n) \text{ is typical} \big) \le 2^{-n (I(X; Y \mid U) - 4 \varepsilon)} . $$ {#eq:mbch-conditional-typical}
The same bound holds for random words $U^n$, $Y^n$ and $X'^n$, if $X'^n$ has this law given any values of $U^n$ and $Y^n$.
:::

::: proof
Let $T$ be the set of the words $x^n$ for which $(u^n, x^n, y^n)$ is typical. If $T$ is empty, the chance is 0. If not, take $x^n \in T$. By the conditions for $(U, X)$ and $U$,
$$ p(x^n \mid u^n) = \frac{p(u^n, x^n)}{p(u^n)} \le \frac{2^{-n (H(U, X) - \varepsilon)}}{2^{-n (H(U) + \varepsilon)}} = 2^{-n (H(X \mid U) - 2 \varepsilon)} . $$
And by the conditions for $(U, X, Y)$ and $(U, Y)$,
$$ p(x^n \mid u^n, y^n) \ge \frac{2^{-n (H(U, X, Y) + \varepsilon)}}{2^{-n (H(U, Y) - \varepsilon)}} = 2^{-n (H(X \mid U, Y) + 2 \varepsilon)} . $$
These numbers have a sum of at most 1 over $T$, so $T$ has at most $2^{n (H(X \mid U, Y) + 2 \varepsilon)}$ words. The chance is at most the number of the words times the largest $p(x^n \mid u^n)$. Its exponent is $-n$ times $H(X \mid U) - H(X \mid U, Y) - 4 \varepsilon = I(X; Y \mid U) - 4 \varepsilon$, by @eq:mutu-conditional-forms. For random words take the mean over the values of $(U^n, Y^n)$.
:::

If $U$ is constant, the word $X'^n$ is independent of $Y^n$, and the exponent is $I(X; Y) - 4 \varepsilon$. This is the bound for strangers in @thm:ccth-joint-aep, with 4 in place of 3.

## The theorem

::: theorem thm:mbch-mac-coding (Coding for two senders) {lean="none: not in Mathlib"}
Let $W$ be a discrete memoryless channel with two senders. Each point of $\mathcal{R}$ lies in the capacity region, for the average error over all pairs of messages.
:::

The plan has four lines. Draw two codebooks at random, one for each sender. The receiver looks for the only pair of words that is typical with the output. A false pair is of one of three kinds, and each kind gives one side of a pentagon. Time sharing then fills the convex hull.

::: proof
*Part 1: below a pentagon.* Let $X_1$ and $X_2$ be independent with laws $p_1$ and $p_2$, and let $a, b, c$ be the numbers of @eq:mbch-three-bounds. We show that $(R_1, R_2)$ is achievable in each of these cases:
$$ \begin{cases} 0 < R_1 < a , \; 0 < R_2 < b , \; R_1 + R_2 < c , \\ 0 < R_1 < a , \; R_2 = 0 , \\ R_1 = 0 , \; 0 < R_2 < b . \end{cases} $$ {#eq:mbch-strict}
Let $M_j = \lceil 2^{n R_j} \rceil$. Then $M_j - 1 \le 2^{n R_j}$, and $M_j = 1$ for $R_j = 0$. Draw $M_1$ words $X_1^n(m_1)$ with independent letters of the law $p_1$, and $M_2$ words $X_2^n(m_2)$ with independent letters of the law $p_2$. Everything is independent. If $\big( X_1^n(m_1), X_2^n(m_2), y^n \big)$ is typical for exactly one pair $(m_1, m_2)$, the decoder takes this pair. If not, it gives up.

By symmetry the mean of the error over all tables is the same for each pair of messages. So let $(1, 1)$ be the true pair, and let $Y^n$ be the output. There are four possible causes of an error.

*The true pair is not typical.* The three words are $n$ independent draws of $(X_1, X_2, Y)$. The chance of this event goes to 0.

*Only $m_1$ is wrong.* For $m_1 \ne 1$ the word $X_1^n(m_1)$ is independent of $\big( X_2^n(1), Y^n \big)$. We use @lem:mbch-conditional-typical with a constant $U$, with $X = X_1$, and with the pair $(X_2, Y)$ as the output. Its typical set has fewer conditions than ours. The chance is at most $2^{-n (a - 4 \varepsilon)}$, since $I(X_1; X_2, Y) = I(X_1; Y \mid X_2) = a$ by @eq:mutu-independent-condition. The $M_1 - 1$ wrong words together add at most $2^{-n (a - R_1 - 4 \varepsilon)}$.

*Only $m_2$ is wrong.* In the same way this adds at most $2^{-n (b - R_2 - 4 \varepsilon)}$.

*Both are wrong.* For $m_1 \ne 1$ and $m_2 \ne 1$ the pair of words is independent of $Y^n$. The lemma with $X = (X_1, X_2)$ gives at most $2^{-n (c - 4 \varepsilon)}$ for each of the at most $2^{n (R_1 + R_2)}$ pairs.

If $R_1 = 0$, there is no wrong $m_1$, and only the first and the third cause exist. So the condition $R_2 < b$ is enough. The case $R_2 = 0$ is the same with exchanged roles. In all cases choose $\varepsilon$ so small that the exponents that occur are negative. Then the mean error over all tables goes to 0, and for each $n$ at least one pair of codebooks is not worse than the mean.

*Part 2: time sharing.* Let $r = \sum_{i=1}^k \lambda_i q_i$ be a point of $\mathcal{R}$, with points $q_i$ in pentagons, $\lambda_i > 0$ and $\sum_i \lambda_i = 1$. Let $0 < t < 1$. The pair $(0, 0)$ is achievable with one message for each sender. Each other point $t q_i$ satisfies one of the conditions @eq:mbch-strict: if both coordinates of $q_i$ are positive, then $a$, $b$ and $c$ are positive, and the factor $t$ makes all bounds strict. So $t q_i$ is achievable. Let $n_i = \lfloor \lambda_i n \rfloor$. In a word of the length $n$ use a code for $t q_i$ on $n_i$ places, for $i = 1, \ldots, k$, one after the other. On the at most $k$ places that are left both senders send a fixed letter. A message is now a list of $k$ messages. The errors add up to at most the sum of $k$ average errors, and this goes to 0, because $n_i \to \infty$.

Let $r_j$ and $q_{ij}$ be the coordinates for the sender $j$. Then
$$ \log M_j \ge \sum_{i=1}^k n_i \, t \, q_{ij} \ge n t \, r_j - t \sum_{i=1}^k q_{ij} . $$ {#eq:mbch-rounding}
The last sum does not depend on $n$. So for each $t' < t$ the rates $t' r_1$ and $t' r_2$ are reached for all large $n$, and $t' r$ is achievable. We can take $t'$ as close to 1 as we like, so $r$ lies in the closure.
:::

@fig:mbch-errors shows the three kinds of wrong pairs in a square of all pairs. Two strips are thin, with $M_1 - 1$ and $M_2 - 1$ cells. The rest is large.

::: figure fig:mbch-errors {fig=p5-mbch-errors width=0.8}
All pairs of messages for $M_1 = M_2 = 8$. The black cell is the true pair. In its row only $m_1$ is wrong, in its column only $m_2$ is wrong. In the 49 other cells both are wrong.
:::

::: example ex:mbch-adder-exponents (Two equal rates for the adder)
Take the adder with fair bits and $R_1 = R_2 = 0.7$. The bounds are $1$, $1$ and $1.5$. The first two kinds of error have the exponent $1 - 0.7 = 0.3$, up to $4 \varepsilon$. The third kind has $1.5 - 1.4 = 0.1$. So for long words the bound is governed by the pairs in which both messages are wrong. For $R_1 = 0.95$ and $R_2 = 0.4$ the exponents are 0.05, 0.6 and 0.15, and now the pairs with a wrong $m_1$ matter most.
:::

::: remark rem:mbch-maximal (Average and maximal error)
For one sender we could throw out the bad half of the messages and pass to a small maximal error. This fails here. A bad *pair* of messages cannot be thrown out, because each sender only knows its own message. Gunter Dueck showed in 1978 that for some channels the region for the maximal error is smaller [@dueck1978; @elgamalkim2010]. So the words "average error" in the theorem matter.
:::

::: check chk:mbch-mac-coding
1. Where does the proof use that $X_1^n$ and $X_2^n$ are drawn independently?
2. For the adder with fair bits, which of the three exponents are 0 at the point $(1, \frac12)$?
3. Two senders share the time with $\lambda = \frac13$ and $n = 100$. How many places does each code get, and how many are left?
4. In the lemma let $X = Y$ and let $U$ be constant. What does the bound say?
:::
