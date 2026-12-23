---
title: The theorem of Shannon, McMillan and Breiman
---

The entropy $h_\mu(T, \xi)$ is a limit of means over all points. Section 8.1 asked about single words: a typical word of length $n$ should have the probability $e^{-hn}$, up to a small error in the exponent. For a Bernoulli shift this is the strong law of large numbers, since $-\log \mu(\xi_0^{n-1}(x))$ is the sum of the independent terms $-\log p_{x_j}$. In general it is also a sum, but its terms depend on $n$. We need one function that bounds all of them.

::: lemma lem:kse-maximal (The supremum of the information)
Let $H(\xi) < \infty$, let $\mathcal{A}_1 \subseteq \mathcal{A}_2 \subseteq \dots$ be σ-algebras in $\mathcal{B}$, and let $\mathcal{A}_\infty$ be the σ-algebra that they generate. Then
$$ \int \sup_n I(\xi \mid \mathcal{A}_n) \, d\mu \le H(\xi) + 1 , $$ {#eq:kse-chung}
and $I(\xi \mid \mathcal{A}_n) \to I(\xi \mid \mathcal{A}_\infty)$ almost everywhere and in $L^1(\mu)$.
:::

::: proof
Let $A \in \xi$ and $f_n = -\log \mu(A \mid \mathcal{A}_n)$. On $A$ this is $I(\xi \mid \mathcal{A}_n)$. For $t \ge 0$ let $B_n$ be the set where $f_n > t$ and $f_1, \dots, f_{n-1} \le t$. Then $B_n \in \mathcal{A}_n$, and
$$ \mu(A \cap B_n) = \int_{B_n} \mu(A \mid \mathcal{A}_n) \, d\mu \le e^{-t} \mu(B_n) . $$
The sets $B_1, B_2, \dots$ are disjoint, and their union is $\{ \sup_n f_n > t \}$. So $\mu(A \cap \{ \sup_n f_n > t \})$ is at most $e^{-t}$, and it is at most $\mu(A)$. With $a = \mu(A)$,
$$ \int_A \sup_n f_n \, d\mu = \int_0^\infty \mu\big( A \cap \{ \sup_n f_n > t \} \big) \, dt \le \int_0^\infty \min(a, e^{-t}) \, dt = -a \log a + a . $$
The sum over $A$ is @eq:kse-chung.

By Lévy's theorem (@thm:mconv-levy-upward) $\mu(A \mid \mathcal{A}_n) \to \mu(A \mid \mathcal{A}_\infty)$ almost everywhere, and the limit is positive almost everywhere on $A$. So the logarithms converge almost everywhere on $A$. The supremum is integrable, and dominated convergence gives the limit in $L^1(\mu)$.
:::

::: theorem thm:kse-smb (Shannon, McMillan and Breiman)
Let $(X, \mathcal{B}, \mu, T)$ be an ergodic system and $\xi$ a partition with $H(\xi) < \infty$. Then
$$ -\frac1n \log \mu\big( \xi_0^{n-1}(x) \big) \to h_\mu(T, \xi) $$ {#eq:kse-smb}
for almost every $x$, and in $L^1(\mu)$. This is the **Shannon-McMillan-Breiman theorem**.
:::

::: proof
Let $g_0 = I(\xi)$, $g_k = I(\xi \mid \xi_1^k)$ for $k \ge 1$, and $g = I(\xi \mid \xi_1^\infty)$. By @lem:kse-maximal $g_k \to g$ almost everywhere, and $\sup_k g_k$ is integrable. The integral of $g$ is $h_\mu(T, \xi)$ by part 2 of @prop:kse-rate. The chain rule for information gives
$$ I(\xi_0^{n-1}) = I(\xi \mid \xi_1^{n-1}) + I(\xi_1^{n-1}) = g_{n-1} + I(\xi_0^{n-2}) \circ T , $$
where part 6 of @thm:kse-entropy-rules gives the last term. Repeat this:
$$ -\log \mu\big( \xi_0^{n-1}(x) \big) = \sum_{j=0}^{n-1} g_{n-1-j}(T^j x) = \sum_{j=0}^{n-1} g(T^j x) + \sum_{j=0}^{n-1} (g_{n-1-j} - g)(T^j x) . $$ {#eq:kse-breiman}
The first sum divided by $n$ tends to $h_\mu(T, \xi)$ almost everywhere and in $L^1(\mu)$, by @thm:bkh-birkhoff. We show that the second sum divided by $n$ tends to $0$.

Let $G_N = \sup_{k \ge N} \lvert g_k - g \rvert$. These functions are integrable and decrease to $0$ almost everywhere, so $\int G_N \, d\mu \to 0$. For $n > N$ we split the sum at $j = n - N$. In the first part the index $n - 1 - j$ is at least $N$, so
$$ \frac1n \sum_{j=0}^{n-1} \lvert g_{n-1-j} - g \rvert \circ T^j \le \frac1n \sum_{j=0}^{n-N-1} G_N \circ T^j + \frac1n \sum_{j=n-N}^{n-1} G_0 \circ T^j . $$ {#eq:kse-breiman-split}
The first sum on the right tends to $\int G_N \, d\mu$ almost everywhere. The second has $N$ terms, and each term $\frac1n G_0(T^{n-i}x)$ tends to $0$ almost everywhere (@exr:bkh-next-term). So the upper limit of the left side is at most $\int G_N \, d\mu$ for each $N$, and this tends to $0$. The integral of the right side is at most $\int G_N \, d\mu + \frac Nn \int G_0 \, d\mu$, and this gives the convergence in $L^1(\mu)$.
:::

@fig:kse-smb shows the limit for a Markov shift. If $T$ is not ergodic, the same proof gives the limit $\mathbb{E}[g \mid \mathcal{I}]$, where $\mathcal{I}$ is the [[invariant-sigma-algebra|invariant σ-algebra]]. It may depend on $x$.

::: figure fig:kse-smb {fig=n16-kse-smb width=0.85}
The information per symbol, $-\frac1n \log_2 \mu(\xi_0^{n-1}(x))$, for $n \ge 32$, along ten random sequences of the Markov shift of @ex:kse-rate. One of the ten curves is thick. The level line is the entropy, $0.5575$ bits.
:::

::: corollary cor:kse-typical (Typical words)
Let the system be ergodic, let $H(\xi) < \infty$, let $h = h_\mu(T, \xi)$ and $0 < \varepsilon < 1$. Call a cell $C$ of $\xi_0^{n-1}$ typical if
$$ e^{-n(h + \varepsilon)} \le \mu(C) \le e^{-n(h - \varepsilon)} . $$ {#eq:kse-typical}

1. If $n$ is large, the typical cells have together a measure above $1 - \varepsilon$. Their number is at least $(1 - \varepsilon) \, e^{n(h - \varepsilon)}$ and at most $e^{n(h + \varepsilon)}$.
2. If $n$ is large, any $e^{n(h - 2\varepsilon)}$ cells or fewer have together a measure below $2\varepsilon$.
:::

@exr:kse-typical asks for the proof. Let $N_n$ be the least number of words of length $n$ with a total mass of at least $0.99$. Then $\frac1n \log N_n \to h$, and the same holds for each mass between $0$ and $1$. So about $nh / \log 2$ bits are enough to number the typical words, and fewer are not enough.

::: check chk:kse-smb
1. For the coin $(0.9, 0.1)$ write $-\frac1n \log \mu(\xi_0^{n-1}(x))$ with the share of ones in the word $x_0 \dots x_{n-1}$. Which law gives the limit?
2. Let $\mu$ be the mean of the Bernoulli measures for $(\frac12, \frac12)$ and $(0.9, 0.1)$. What is the limit in @eq:kse-smb for a random $x$?
:::
