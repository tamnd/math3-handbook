---
title: What is known and what is open
---

For one sender and one receiver the theory gives one number, the capacity. For three or more partners few regions are known. This last section adds one case that is solved, one surprise, and three open questions.

## Two receivers with normal noise

The sender transmits real numbers $x_1, \ldots, x_n$. The near receiver sees $Y_i = x_i + A_i$ and the far one $Z_i = x_i + B_i$. The $A_i$ are independent with the law $\mathcal{N}(0, N_1)$, the $B_i$ are independent with the law $\mathcal{N}(0, N_2)$, and $0 < N_1 < N_2$. The noise does not depend on the messages. The code has to satisfy $\sum_i x_i(m_1, m_2)^2 \le nP$ for each pair of messages. This is a limit for each whole word. As before $C(t) = \frac12 \log(1 + t)$.

This is a broadcast channel as in @sec:mbch-broadcast, with real letters. The clouds of @sec:mbch-superposition are a sum here. The sender adds a strong signal for the far receiver and a weak one for the near receiver, with the shares $1 - \alpha$ and $\alpha$ of the power.

::: proposition prop:mbch-gaussian-broadcast (Two receivers with normal noise) {lean="none: not in Mathlib"}
For $0 \le \alpha \le 1$ each pair of numbers $R_1, R_2 \ge 0$ with
$$ R_1 \le C\Big( \frac{\alpha P}{N_1} \Big) , \qquad R_2 \le C\Big( \frac{(1 - \alpha) P}{\alpha P + N_2} \Big) $$ {#eq:mbch-power-split}
lies in the capacity region, for the average error.
:::

::: proof
The region is closed, and the bounds are continuous in $\alpha$. So let $0 < \alpha < 1$, and let both inequalities be strict. For a small $\delta > 0$ let $U$ and $V$ be independent, each made from $k$ fair signs as in @eq:gchn-sign-sum, with the mean squares $(1 - \alpha) P - \delta$ and $\alpha P - \delta$. Put $X = U + V$. Let $A$ and $B$ be noise as above, independent of $(U, V)$. By @lem:mbch-normal-sums the three numbers
$$ \begin{aligned} I_1 &= h(V + A) - h(A) , \\ I_2 &= h(X + B) - h(V + B) , \\ I_3 &= h(X + A) - h(A) \end{aligned} $$ {#eq:mbch-three-numbers}
come as close as we like to $C(\frac{\alpha P}{N_1})$, to $C(\frac P{N_2}) - C(\frac{\alpha P}{N_2})$ and to $C(\frac P{N_1})$, for small $\delta$ and large $k$. The second limit is the bound for $R_2$ in @eq:mbch-power-split. The third one is
$$ C\Big( \frac P{N_1} \Big) = C\Big( \frac{\alpha P}{N_1} \Big) + C\Big( \frac{(1 - \alpha) P}{\alpha P + N_1} \Big) , $$
which is larger than $R_1 + R_2$, since $N_1 < N_2$. So we can fix $\delta$ and $k$ with $I_1 > R_1$, $I_2 > R_2$ and $I_3 > R_1 + R_2$.

*The code.* Let $M_j = \lceil 2^{n R_j} \rceil$. Draw words $u^n(m_2)$ with independent letters of the law of $U$, and words $v^n(m_1, m_2)$ with independent letters of the law of $V$. The codewords are $x^n(m_1, m_2) = u^n(m_2) + v^n(m_1, m_2)$.

*The far receiver.* Let $g_2$ and $q_2$ be the densities of $V + B$ and $X + B$. The far receiver takes the first $m_2$ with
$$ \sum_{i=1}^n \log \frac{g_2(z_i - u_i(m_2))}{q_2(z_i)} > \log M_2 + n \varepsilon . $$ {#eq:mbch-far-test}
For the true $m_2$ the terms are independent with the mean $I_2$ and a finite variance. A false word $u^n(m_2)$ is independent of $Z^n$. As in @eq:mbch-mean-one the mean of each factor $g_2 / q_2$ is 1, so all false words together pass with a chance of at most $2^{-n \varepsilon}$.

*The near receiver.* Let $g_1$ and $q_1$ be the densities of $V + A$ and $X + A$. The near receiver takes the first pair $(m_1, m_2)$ with
$$ \sum_i \log \frac{\varphi_{N_1}(y_i - x_i)}{g_1(y_i - u_i)} > \log M_1 + n \varepsilon , \qquad \sum_i \log \frac{\varphi_{N_1}(y_i - x_i)}{q_1(y_i)} > \log (M_1 M_2) + n \varepsilon . $$ {#eq:mbch-near-tests}
The true pair passes with a chance that goes to 1, since $I_1 > R_1$ and $I_3 > R_1 + R_2$. If only $m_1$ is wrong, the word $v^n$ is independent of $(u^n, y^n)$, and the first test stops it. If $m_2$ is wrong, the word $x^n$ is independent of $y^n$, and the second test stops it. This is the count of @thm:mbch-gaussian-mac.

*Power.* The mean square of a letter of $x^n$ is $P - 2 \delta$. So a word breaks the limit with a chance that goes to 0. As in @sec:mbch-gaussian-mac we count such pairs of messages as errors, choose a table that is not worse than the mean, and replace the words above the limit by the word 0. The receivers keep the old words in their tests.
:::

::: example ex:mbch-power-split (A near and a far phone)
Let $P = 10$, $N_1 = 1$ and $N_2 = 5$. The two capacities are $C(10) = 1.730$ and $C(2) = 0.792$. With $\alpha = 0.2$ the near phone gets $C(2) = 0.792$, and the far one gets $C(\frac87) = 0.550$. Turns with the power 10 in each step give the far phone only 0.429, if the near one gets 0.792. If each turn uses the power that the other one saves, as in @ex:mbch-two-phones, the far phone gets at most 0.443.
:::

The pairs of the proposition are the whole region [@bergmans1974; @elgamalkim2010]. We state this without proof. The proof of the converse uses the entropy power inequality for vectors, which this volume does not have.

## Feedback helps two senders

For one sender feedback does not raise the capacity (@thm:cnvs-feedback). Gaarder and Wolf found in 1975 that this fails for two senders [@gaarderwolf1975]. Here is their scheme for the adder.

::: example ex:mbch-feedback (The adder with feedback)
Let both senders see the output after each step. Each of them has $k$ fair bits. In the first $k$ steps they send their bits as they are. If the sum is 0 or 2, the receiver knows both bits. Let $S$ be the number of steps with the sum 1. At these places the receiver only knows that the bits differ.

From the feedback each sender finds the bits of the other one. So now both know Anna's bits at the $S$ places. They act as one sender that can make each of the sums 0, 1 and 2 at will, and send these $S$ bits with $\log 3 = 1.585$ bits per step and no error.

Fix a small $\varepsilon > 0$ and use $\lceil (\frac12 + \varepsilon) k / \log 3 \rceil$ steps for this. The mean of $S$ is $\frac k2$, so by @thm:chebyshev-inequality the chance that $S > (\frac12 + \varepsilon) k$ goes to 0. For $k \to \infty$ and $\varepsilon \to 0$ each rate comes close to
$$ \frac1{1 + \frac1{2 \log 3}} = 0.760 . $$ {#eq:mbch-feedback-rate}
The sum 1.520 is above 1.5, the largest sum without feedback (@ex:mbch-adder-region).
:::

The feedback does not make the channel better. It lets the senders work together. For two receivers it can also help [@elgamalkim2010], but not if the channel is physically degraded (@exr:mbch-feedback-degraded).

## Three open questions

All sentences here describe the state on 27 December 2026. The preprints named below are not refereed, and we do not use them.

*Two receivers in general.* No proved formula for the region of an arbitrary broadcast channel is in the books. Katalin Marton gave in 1979 a set of achievable pairs that contains the clouds [@marton1979], and a book of 2011 leaves open whether it is the whole region [@elgamalkim2011]. A preprint of August 2026 claims that for some channels the region is strictly larger [@huangliu2026]. A preprint of December 2026 claims a formula for the region of an arbitrary broadcast channel [@saleksmith2026].

*A helper on the way.* In the relay channel a third station hears the sender and helps the receiver. Edward van der Meulen introduced it in 1971 [@vandermeulen1971]. Thomas Cover and Abbas El Gamal found the capacity in 1979 for degraded relays and gave general bounds [@covergamal1979]. The capacity is not known in general. A preprint of September 2026 gives a counterexample to one proposed formula [@shiu2026].

*Two pairs that disturb each other.* In the interference channel two senders each have their own receiver, and each receiver also hears the wrong sender. The best known general coding method is the one of Te Sun Han and Kingo Kobayashi of 1981 [@hankobayashi1981; @elgamalkim2010]. Chandra Nair, Lingxiao Xia and Mehdi Yazdanpanah showed in 2015 that for some channels it does not reach the whole region [@nairxia2015]. For normal noise a preprint, first posted in January 2025 and last changed in November 2026, claims that this method is optimal if the disturbance is weak [@khandani2025].

::: check chk:mbch-open
1. Let $P = 10$, $N_1 = 1$, $N_2 = 5$ and $\alpha = 0.5$. Which pair of rates does @prop:mbch-gaussian-broadcast give?
2. In @eq:mbch-far-test, why is $g_2$ not a normal density?
3. In @ex:mbch-feedback, what does the receiver know after the first $k$ steps, and what is missing?
4. Is the converse for two normal receivers proved in this chapter?
:::
