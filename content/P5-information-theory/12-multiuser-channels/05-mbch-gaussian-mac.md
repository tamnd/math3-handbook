---
title: Two senders with normal noise
---

Two phones send to one antenna at the same time and in the same band. The antenna receives the sum of the two signals plus noise. In @exr:gchn-time-slots the phones took turns. Now both may talk all the time.

Let $N, P_1, P_2 > 0$. In this section the inputs and the output are real numbers, and
$$ Y_i = x_{1i}(m_1) + x_{2i}(m_2) + Z_i , \qquad i = 1, \ldots, n , $$ {#eq:mbch-gaussian-channel}
where the $Z_i$ are independent with the law $\mathcal{N}(0, N)$, and also independent of the messages. Codes, average errors and the capacity region are defined as in @def:mbch-mac. The sets of outputs on which the decoder chooses a pair are of the kind of @sec:gchn-channel. In addition each word has to satisfy the power limit of its sender,
$$ \sum_{i=1}^n x_{1i}(m_1)^2 \le n P_1 , \qquad \sum_{i=1}^n x_{2i}(m_2)^2 \le n P_2 $$ {#eq:mbch-gaussian-power}
for all $m_1$ and $m_2$. The limit is for a whole word, not for one place.

Put $C(t) = \frac12 \log(1 + t)$. This is the capacity for one sender whose power is $t$ times the noise power.

::: theorem thm:mbch-gaussian-mac (Two senders with normal noise) {lean="none: not in Mathlib"}
The capacity region is the pentagon $\mathcal{P}(a, b, c)$ with
$$ a = C\Big( \frac{P_1}N \Big) , \qquad b = C\Big( \frac{P_2}N \Big) , \qquad c = C\Big( \frac{P_1 + P_2}N \Big) . $$ {#eq:mbch-gaussian-region}
:::

Here $\max(a, b) \le c \le a + b$, since $1 + s + t \le (1 + s)(1 + t)$ for $s, t \ge 0$. One pentagon is the whole region, and no time sharing is needed. The proof needs one fact about sums of fair signs. It is @lem:gchn-levels in a slightly wider form.

::: lemma lem:mbch-normal-sums (Sums of many small steps) {lean="none: not in Mathlib"}
Let $D_1, D_2, \ldots$ be independent with one law that has finitely many values, the mean 0 and the variance $v > 0$. Let $T_k = \frac1{\sqrt k} (D_1 + \cdots + D_k)$, and let $Z$ be independent of $T_k$ with the law $\mathcal{N}(0, N)$. Then
$$ h(T_k + Z) - h(Z) \to C\Big( \frac vN \Big) \qquad \text{for } k \to \infty . $$ {#eq:mbch-normal-sums}
:::

::: proof
In @lem:gchn-levels the steps are $\pm \sqrt v$. Its proof uses only that $T_k$ has finitely many values, the mean square $v$, and a distribution function that tends to the one of $\mathcal{N}(0, v)$ uniformly. All this holds here, by @thm:clt-mgf. So the densities of $T_k + Z$ tend to the density of $\mathcal{N}(0, v + N)$ uniformly, and their entropies tend to the entropy of this law.
:::

::: proof (The region of two normal senders)
*Coding, choices.* Let $R_1, R_2 > 0$ with $R_1 < a$, $R_2 < b$ and $R_1 + R_2 < c$. For $0 < \delta < \min(P_1, P_2)$ let $X_1$ and $X_2$ be independent, each made from $k$ fair signs as in @eq:gchn-sign-sum, with the mean squares $P_1 - \delta$ and $P_2 - \delta$. The sum $X_1 + X_2$ has the form $T_k$ of the lemma: one step is the sum of one step of $X_1$ and one step of $X_2$, with the variance $P_1 + P_2 - 2 \delta$. So for small $\delta$ and large $k$ the three numbers
$$ J_1 = h(X_1 + Z) - h(Z) , \quad J_2 = h(X_2 + Z) - h(Z) , \quad J_3 = h(X_1 + X_2 + Z) - h(Z) $$
satisfy $J_1 > R_1$, $J_2 > R_2$ and $J_3 > R_1 + R_2$. Fix such $\delta$ and $k$. They do not depend on $n$.

*Three tests.* Let $q_1$, $q_2$ and $q$ be the densities of $X_1 + Z$, $X_2 + Z$ and $X_1 + X_2 + Z$ (@lem:gchn-output). Draw $M_j = \lceil 2^{n R_j} \rceil$ words with independent letters of the law of $X_j$, for $j = 1, 2$. The receiver takes the first pair of words, in a fixed order of the pairs, that passes all three tests
$$ \begin{aligned} \sum_i \log \frac{\varphi_N(y_i - x_{1i} - x_{2i})}{q_1(y_i - x_{2i})} &> \log M_1 + n \varepsilon , \\ \sum_i \log \frac{\varphi_N(y_i - x_{1i} - x_{2i})}{q_2(y_i - x_{1i})} &> \log M_2 + n \varepsilon , \\ \sum_i \log \frac{\varphi_N(y_i - x_{1i} - x_{2i})}{q(y_i)} &> \log (M_1 M_2) + n \varepsilon . \end{aligned} $$ {#eq:mbch-three-tests}
If no pair passes, it gives up.

*The true pair.* For the true pair the terms of the three sums are independent, with the means $J_1$, $J_2$ and $J_3$ and with finite variances, as in the proof of @thm:gchn-coding. For small $\varepsilon$ the right sides are at most $n (J_l - \varepsilon)$ for $l = 1, 2, 3$ and large $n$. So by @thm:chebyshev-inequality the chance that the true pair fails a test goes to 0.

*Only $m_1$ is wrong.* The false word $X_1'^n$ is independent of $(X_2^n, Y^n)$. Given $X_{2i} = x_2$, the output $Y_i$ has the density $q_1(y - x_2)$. So the mean of $\varphi_N(Y_i - X_{1i}' - x_2) / q_1(Y_i - x_2)$ is
$$ \sum_x \mathbb{P}(X_1 = x) \int \varphi_N(y - x - x_2) \, dy = 1 . $$ {#eq:mbch-mean-one}
The $n$ factors are independent. By @thm:markov-inequality a false word passes the first test with a chance of at most $2^{-n \varepsilon} / M_1$, and all false words together with at most $2^{-n \varepsilon}$. In the same way the second test stops the false $m_2$. If both are wrong, the pair is independent of $Y^n$, and the mean of $\varphi_N(Y_i - X_{1i}' - X_{2i}') / q(Y_i)$ is 1. So the third test stops these pairs. The mean error over all tables goes to 0.

*Power.* A word with $\sum_i x_{ji}^2 > n P_j$ breaks the limit. We count all pairs of messages with such a word as errors. The squares have the mean $P_j - \delta$ and a finite variance. So by @thm:chebyshev-inequality this adds a chance that goes to 0 too. Choose a pair of tables for which the new average error is not above its mean. Replace each word that breaks the limit by the word 0. The receiver goes on to test with the old words, so its rule does not change. The pairs with this word were counted as errors already, and nothing changes for the others. So the average error does not grow, and all words satisfy @eq:mbch-gaussian-power. Hence $(R_1, R_2)$ is achievable. These pairs come close to each point of the pentagon.

*Converse.* Let a code have the average error $e$ and the power limits. Let $m_1$ and $m_2$ be uniform, and let $v_{1i}$ and $v_{2i}$ be the variances of $x_{1i}(m_1)$ and $x_{2i}(m_2)$. Then $\sum_i v_{1i} \le n P_1$ and $\sum_i v_{2i} \le n P_2$.

*The bound for $R_1$.* Let $M_1 \ge 2$. Fix $m_2$, and let $e(m_2)$ be the average error for $m_1$ in this case. Use @lem:gchn-product-bound for the $M_1$ words $x_1^n(m_1) + x_2^n(m_2)$. Let $Q_i$ be the normal law with the mean and the variance of $Y_i$, so the variance is $v_{1i} + N$. A shift of both laws does not change a divergence. By @eq:gchn-normal-divergence the mean over $m_1$ of $D( \mathcal{N}(x_{1i} + x_{2i}, N) \,\Vert\, Q_i )$ is
$$ \frac12 \log \frac{v_{1i} + N}N = C\Big( \frac{v_{1i}}N \Big) , $$ {#eq:mbch-divergence-mean}
since the second term of that formula has the mean 0. So $(1 - e(m_2)) \log M_1 - 1 \le \sum_i C(v_{1i} / N)$. Since $C$ is concave and rises, @prop:jensen-finite gives $\sum_i C(v_{1i} / N) \le n \, C(P_1 / N)$. Now take the mean over $m_2$. The mean of $e(m_2)$ is at most $e$, hence $(1 - e) \log M_1 - 1 \le n a$. The bound for $R_2$ is the same.

*The sum.* If $M_1 M_2 = 1$, there is nothing to prove. Else use the lemma once more, for the $M_1 M_2$ words $x_1^n(m_1) + x_2^n(m_2)$. The messages are independent, so the variance of $x_{1i}(m_1) + x_{2i}(m_2)$ is $v_{1i} + v_{2i}$. With normal $Q_i$ of the mean and the variance of $Y_i$ we get
$$ (1 - e) \log (M_1 M_2) - 1 \le \sum_{i=1}^n C\Big( \frac{v_{1i} + v_{2i}}N \Big) \le n \, C\Big( \frac{P_1 + P_2}N \Big) . $$ {#eq:mbch-gaussian-sum}
For errors that go to 0 each achievable pair satisfies the three bounds.
:::

The converse uses only that $\sum_i v_{ji} \le n P_j$. So it also holds if each sender limits only the mean of its power over its messages. The coding half gives words that all satisfy the strict limit. Hence both forms of the limit have the same region.

## One after the other

At a corner of the pentagon a simpler receiver is enough. The corner $(c - b, b)$ has the first coordinate
$$ c - b = C\Big( \frac{P_1 + P_2}N \Big) - C\Big( \frac{P_2}N \Big) = C\Big( \frac{P_1}{P_2 + N} \Big) . $$ {#eq:mbch-successive}
This is the capacity for the sender 1 when the signal of the sender 2 is only more noise. So the receiver first finds $m_1$ and treats $x_2^n$ as noise. Then it knows $x_1^n(m_1)$, subtracts it, and finds $m_2$ as if there were no sender 1. This is **successive decoding**.

For the random codes of the proof this works for all rates with $R_1 < c - b$ and $R_2 < b$. The first step compares $q_2(y_i - x_{1i})$ with $q(y_i)$. For the true word the sum of $\log \frac{q_2(y_i - x_{1i})}{q(y_i)}$ has the mean $n (J_3 - J_2)$, and for a false word @eq:mbch-mean-one holds with these two densities. The second step is the second test of the proof. The points between the two corners need the joint decoder of the proof, or time sharing between the corners.

::: example ex:mbch-two-phones (Two phones)
Let $P_1 = P_2 = 10$ and $N = 1$, as in @fig:mbch-gaussian. Then $a = b = C(10) = 1.730$ and $c = C(20) = 2.196$. The corners are $(1.730, 0.466)$ and $(0.466, 1.730)$, since $C(\frac{10}{11}) = 0.466$.

If the phones take turns with one half of the time each, a phone may use the power 20 in its turn, because the limit is for the whole word. Each of them gets $\frac12 C(20) = 1.098$, and the sum is 2.196. This is the largest sum of the pentagon. If the hardware allows only the power 10 in each step, each phone gets $\frac12 C(10) = 0.865$.
:::

::: figure fig:mbch-gaussian {fig=p5-mbch-gaussian width=0.8}
The region for $P_1 = P_2 = 10$ and $N = 1$. The curve shows the pairs from turns, with a share $\lambda$ of the time for the sender 1. It touches the upper side in one point. The dashed line shows the turns with the power 10 in each step.
:::

When do turns lose nothing? With a share $\lambda \in (0, 1)$ of the time the sender 1 has the power $\frac{P_1}\lambda$ in its turn, and the sum of the rates is
$$ \lambda \, C\Big( \frac{P_1}{\lambda N} \Big) + (1 - \lambda) \, C\Big( \frac{P_2}{(1 - \lambda) N} \Big) \le C\Big( \frac{P_1 + P_2}N \Big) $$ {#eq:mbch-turns}
by @prop:jensen-finite. The function $C$ is strictly concave, so equality needs $\frac{P_1}\lambda = \frac{P_2}{1 - \lambda}$, that is $\lambda = \frac{P_1}{P_1 + P_2}$. So the turns reach the largest sum at exactly one point. At this point the weaker phone gets the smaller share of the time and of the bits. The corner at which its message is found last gives it its full rate, with the same sum.

::: check chk:mbch-gaussian-mac
1. Let $N = 1$, $P_1 = 3$ and $P_2 = 12$. Find the three bounds and the two corners.
2. Why may a phone use twice its power in its turn in @ex:mbch-two-phones?
3. Where does the converse use that the messages are independent?
4. For the values of question 1, which share $\lambda$ makes the turns reach the largest sum? What rates do the senders get?
:::
