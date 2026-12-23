---
title: List decoding capacity
---

The Johnson bound holds for every code with a given distance, and some codes do much better. What is the largest fraction $\rho$ for which a code of rate $R$ can have short lists?

::: theorem thm:ldec-capacity (Random codes have short lists) {lean="none: rests on thm:chan-ball-entropy"}
Let $A$ have $q \ge 2$ letters, let $0 < \rho < \theta$ and $0 < \varepsilon < 1 - h_q(\rho)$. Put $L = \lceil 1/\varepsilon \rceil$ and $M = \lceil q^{(1 - h_q(\rho) - \varepsilon)n} \rceil$. Choose words $X_1, \dots, X_M \in A^n$ independently, each uniform in $A^n$. With probability at least $1 - 2q^{-\varepsilon n}$, every ball of radius $\lfloor \rho n \rfloor$ contains $X_i$ for at most $L$ indices $i$. In this case $\{X_1, \dots, X_M\}$ is a $(\rho, L)$-list decodable code with at least $M/L$ words.
:::

::: proof
Let $V = V_q(n, \lfloor \rho n \rfloor)$. By @thm:chan-ball-entropy and since $h_q$ increases on $[0, \theta]$, $V \le q^{h_q(\rho) n}$. If the first claim fails, there are a center $y$ and a set of $L + 1$ indices $i$ with $X_i \in B(y, \lfloor \rho n \rfloor)$. For fixed $y$ and fixed indices this has the probability $(V/q^n)^{L+1}$, because the words are independent. There are $q^n$ centers and $\binom{M}{L+1} \le M^{L+1}/(L + 1)!$ sets of indices. The exponent in $M$ is positive, so $M \le 2q^{(1 - h_q(\rho) - \varepsilon)n}$. The probability that one of these events happens is at most the sum of their probabilities. So it is at most
$$ q^n \cdot \frac{2^{L+1}}{(L + 1)!} \, q^{(1 - h_q(\rho) - \varepsilon) n (L + 1)} \, q^{(h_q(\rho) - 1) n (L + 1)} = \frac{2^{L+1}}{(L + 1)!} \, q^{n - \varepsilon n (L + 1)} . $$ {#eq:ldec-union}
Since $L \ge 1$, the fraction is at most 2. Since $L \ge 1/\varepsilon$, we have $\varepsilon (L + 1) \ge 1 + \varepsilon$, and the exponent is at most $-\varepsilon n$.

Now let the claim hold. The set $C = \{X_1, \dots, X_M\}$ has at most $L$ elements in each ball. The ball around $X_i$ contains $X_j$ for each $j$ with $X_j = X_i$. So a word occurs at most $L$ times, and $|C| \ge M/L$.
:::

So for large $n$ almost every choice gives a code of rate at least $1 - h_q(\rho) - \varepsilon - (\log_q L)/n$. We do not get an explicit code. The next proposition says that a higher rate is impossible.

::: proposition prop:ldec-capacity-converse (Above the capacity some lists are long) {lean="none: rests on thm:chan-ball-entropy"}
Let $0 < \rho < \theta$ and $0 < \varepsilon \le h_q(\rho)$. There is $n_0$ such that the following holds for $n \ge n_0$. If $C \subseteq A^n$ has at least $q^{(1 - h_q(\rho) + \varepsilon)n}$ words, then some ball of radius $\lfloor \rho n \rfloor$ holds at least $q^{\varepsilon n/2}$ codewords.
:::

::: proof
Let $e = \lfloor \rho n \rfloor$. The mean of $|C \cap B(y, e)|$ over all $y \in A^n$ is $|C| \, V_q(n, e)/q^n$, as in @eq:ldec-average. Some $y$ has at least the mean value. By @thm:chan-ball-entropy the mean is at least
$$ \frac{1}{n + 1} \, q^{(h_q(e/n) - h_q(\rho) + \varepsilon) n} . $$
Now $e/n \to \rho$ and $h_q$ is continuous. For large $n$ we have $h_q(e/n) \ge h_q(\rho) - \varepsilon/4$ and $n + 1 \le q^{\varepsilon n/4}$, and the mean is at least $q^{\varepsilon n/2}$.
:::

The two results meet at one number. The **list decoding capacity** for the fraction $\rho$ of errors is the rate $1 - h_q(\rho)$.

::: example ex:ldec-capacity (One fifth of the bits are wrong)
Let $q = 2$ and $\rho = 0.2$. The list decoding capacity is $1 - h(0.2) \approx 0.278$. To correct a fraction $0.2$ of errors with one answer, a code needs a relative distance above $0.4$. By @prop:ldec-elias-bassalygo such codes have rates at most $1 - h(J_2(0.4)) \approx 0.150$ in the limit. So lists allow nearly twice the rate.
:::

For large $q$ the entropy function is nearly the identity. By @eq:cbd-large-q
$$ 1 - \rho - \frac{1}{\log_2 q} \le 1 - h_q(\rho) \le 1 - \rho . $$ {#eq:ldec-large-q}
So for rate $R$ and large $q$ the fraction of errors can be near $1 - R$. Unique decoding stops at $(1 - R)/2$ by the Singleton bound. @fig:ldec-tradeoff compares the capacity with the algorithms of the next sections.

::: figure fig:ldec-tradeoff {fig=d5-ldec-tradeoff width=0.8}
The fraction of errors against the rate, for long Reed-Solomon codes and for the capacity with large $q$. From below at $R = 0.1$: unique decoding, the estimate for Sudan's algorithm, its exact radius, the Guruswami-Sudan algorithm, and capacity.
:::

The number $1 - h(\rho)$ is also the limit in @thm:chan-shannon-bsc. There the errors are random, and the decoder gives one answer. Here all patterns of $\rho n$ errors are allowed, and the answer is a short list. P5 (Information Theory) studies the capacity of channels in general.

::: check chk:ldec-capacity
1. In @thm:ldec-capacity let $q = 2$, $\rho = 0.1$ and $\varepsilon = 0.03$. Find $L$. The value $h(0.1) \approx 0.469$ is given. What is the rate of the code for large $n$?
2. Why does the proof of @thm:ldec-capacity count indices and not words?
3. Can a code of rate $0.6$ over a large alphabet be $(0.5, L)$-list decodable for a fixed $L$ and all large $n$? Use @prop:ldec-capacity-converse with a small $\varepsilon \le h_q(0.5)$.
:::
