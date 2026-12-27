---
title: Clouds of codewords
---

A sender can give the weak receiver a coarse message and the strong receiver a fine one, in the same signal. Think of a sign on a hill. From far away one sees only its colour. From nearby one also reads the text. The colour carries the message $m_2$, and the text carries $m_1$. Now we build codewords of this kind.

## Two steps of random coding

Let the channel be degraded, with $X \to Y \to Z$ as in the last section. Take a law $p(u)$ on a finite set and laws $p(x \mid u)$ on the input alphabet. Then $U \to X \to Y \to Z$: given $X$, the outputs do not depend on $U$. The letter $U$ is not sent. It is only a tool of the code. Let $\mathcal{D}$ be the set of all pairs $(r_1, r_2)$ of numbers $\ge 0$ with
$$ r_1 \le I(X; Y \mid U) , \qquad r_2 \le I(U; Z) $$ {#eq:mbch-degraded-pairs}
for at least one choice of the finite set, $p(u)$ and $p(x \mid u)$.

For each message $m_2$ draw a word $u^n(m_2)$ with independent letters of the law $p(u)$. This is the centre of a cloud. Around it draw for each $m_1$ a word $x^n(m_1, m_2)$, with the letter $i$ of the law $p(x \mid u_i(m_2))$. All draws are independent apart from this. The sender transmits $x^n(m_1, m_2)$. This is a **superposition code**, and @fig:mbch-clouds shows a small one.

::: figure fig:mbch-clouds {fig=p5-mbch-clouds width=1.0 panels=2}
Left: a superposition code with four clouds of six words. The crosses are the centres $u^n(m_2)$, and the dots are the words $x^n(m_1, m_2)$. Right: one cloud. The output of the weak receiver lies in the large disk around the sent word, and this disk holds the whole cloud. The output of the strong receiver lies in the small disk.
:::

::: theorem thm:mbch-degraded-coding (Coding for a degraded broadcast channel) {lean="none: not in Mathlib"}
Let $W$ be a degraded broadcast channel. Each point of the closure of $\mathcal{D}$ lies in the capacity region, for the average error over all pairs of messages.
:::

::: proof
The capacity region is closed. So take $(r_1, r_2) \in \mathcal{D}$ and $0 < t < 1$. It is enough to show that $R_1 = t r_1$ and $R_2 = t r_2$ are achievable. If $R_1 > 0$, then $R_1 < I(X; Y \mid U)$. If $R_2 > 0$, then $R_2 < I(U; Z)$. Draw a superposition code with $M_j = \lceil 2^{n R_j} \rceil$. By symmetry the mean error over all tables is the same for each pair of messages, so let $(1, 1)$ be sent. The letters $(U_i, X_i, Y_i, Z_i)$ at the $n$ places are then independent draws of $(U, X, Y, Z)$.

*The weak receiver* looks for the only $m_2$ for which $(u^n(m_2), z^n)$ is jointly typical in the sense of @def:ccth-jointly-typical. The true pair is typical with a chance that goes to 1. For $m_2 \ne 1$ the word $U^n(m_2)$ is independent of $Z^n$. So by @thm:ccth-joint-aep the wrong messages add at most $2^{n R_2} \, 2^{-n (I(U; Z) - 3 \varepsilon)}$ to the error.

*The strong receiver* looks for the only pair $(m_1, m_2)$ for which the triple $(u^n(m_2), x^n(m_1, m_2), y^n)$ is typical in the sense of @eq:mbch-typical. Again the true triple is typical with a chance that goes to 1. There are two kinds of wrong pairs.

*Right cloud, wrong word.* For $m_1 \ne 1$ the word $X^n(m_1, 1)$ has the law $p(x \mid u_i)$ in the letter $i$, given any values of $U^n(1)$ and $Y^n$. By @lem:mbch-conditional-typical these words add at most $2^{n R_1} \, 2^{-n (I(X; Y \mid U) - 4 \varepsilon)}$.

*Wrong cloud.* For $m_2 \ne 1$ the pair of words $(U^n(m_2), X^n(m_1, m_2))$ is independent of $Y^n$, for each $m_1$. The lemma with a constant in place of $U$ and with $(U, X)$ in place of $X$ gives the exponent $I(U, X; Y) - 4 \varepsilon$. There are at most $2^{n R_2} M_1 \le 2 \cdot 2^{n (R_1 + R_2)}$ such pairs. By the chain rule (@thm:mutu-chain-rule) and the data processing inequality (@thm:mutu-data-processing) for $U \to Y \to Z$
$$ I(U, X; Y) = I(U; Y) + I(X; Y \mid U) \ge I(U; Z) + I(X; Y \mid U) . $$ {#eq:mbch-cloud-exponent}
If $R_2 > 0$, the right side is larger than $R_1 + R_2$, also when $R_1 = 0$. If $R_2 = 0$, there is no wrong cloud.

So for small $\varepsilon$ both mean errors go to 0, and so does their sum. By @eq:mbch-two-errors at least one table for each $n$ has an average error $e$ that is not above this sum.
:::

The proof shows what "degraded" is good for. The weak receiver can tell the clouds apart. The strong one has a better copy, so it can tell them apart too, and then it sees the words inside the cloud. It learns both messages. For two receivers of which neither is better, the first step can fail.

There is a parallel to @sec:mbch-gaussian-mac. The strong receiver could first find only $m_2$, with $I(U; Y)$ bits per place, and then $m_1$. This is successive decoding again. But here one sender makes both layers.

## Clouds for two binary symmetric channels

::: example ex:mbch-bsc-clouds (A cloud of radius beta)
Take @ex:mbch-two-bsc with $p_1 < p_2$. Let $U$ be a fair bit, let $0 \le \beta \le \frac12$, and let $X$ be $U$ with each bit flipped with the chance $\beta$. A word of a cloud differs from the centre at about $\beta n$ places.

From $U$ to $Z$ there are two binary symmetric channels in a row, with the noise $\beta * p_2$ together. From $U$ to $Y$ the noise is $\beta * p_1$. So $H(Y \mid U) = h(\beta * p_1)$ and $H(Y \mid U, X) = H(Y \mid X) = h(p_1)$, and @eq:mbch-degraded-pairs reads
$$ r_1 \le h(\beta * p_1) - h(p_1) , \qquad r_2 \le 1 - h(\beta * p_2) . $$ {#eq:mbch-bsc-pairs}
For $\beta = 0$ each cloud is one point, and only the weak receiver gets bits. For $\beta = \frac12$ the clouds fill everything, and only the strong one does.

Let $p_1 = 0.05$ and $p_2 = 0.2$. The two capacities are 0.7136 and 0.2781 (@prop:cpty-examples). For $\beta = 0.1$ the noises are $\beta * p_1 = 0.14$ and $\beta * p_2 = 0.26$. The rates are $h(0.14) - h(0.05) = 0.298$ and $1 - h(0.26) = 0.173$. How good is this? Turns that give the weak receiver 0.173 use the part $0.173 / 0.2781 = 0.623$ of the time for it. In the rest the strong one gets $0.377 \cdot 0.7136 = 0.269$. So the clouds give the strong receiver 11 percent more, at no cost for the weak one.
:::

Is this the best possible? The weak receiver loses because the choice inside the cloud looks like noise to it. Perhaps a cleverer cloud hurts less. The next section shows that it does not.

::: check chk:mbch-superposition
1. What does the weak receiver learn about $m_1$ with the decoder of the proof?
2. For $p_1 = 0.05$, $p_2 = 0.2$ and $\beta = 0.3$ find the pair of rates.
3. Which step of the proof uses that the channel is degraded?
4. Let $p_1 = 0$ and $p_2 = 0.11$. Which two rates does $\beta = 0.11$ give?
:::
