---
title: Backward martingales and the strong law
---

Toss a fair coin three times, with $X_k = 1$ for heads, and suppose that you learn only $S_3 = 2$. Each of the three sequences $110$, $101$ and $011$ has the probability $\frac18$, and $X_1 = 1$ in two of them. So $\mathbb{E}[X_1 \mid S_3 = 2] = \frac23 = S_3 / 3$. The same symmetry gives $\mathbb{E}[X_1 \mid S_n] = S_n / n$ for each $n$. As $n$ grows, the condition $S_n$ forgets more about $X_1$, and the guess $S_n / n$ should tend to the mean. Here the σ-algebras decrease, and the martingale runs backward in time. @fig:mconv-backward draws this for four coins, and for long runs.

::: figure fig:mconv-backward {fig=p3-mconv-backward width=1.0 panels=2}
The backward filtration $\mathcal{G}_n = \sigma(S_n, X_{n+1}, X_{n+2}, \ldots)$ of fair coins. (a) The $16$ outcomes of four coins. In column $n$, two outcomes share a cell when they have the same $S_n$ and the same later coins, and each cell shows $\mathbb{E}[X_1 \mid \mathcal{G}_n] = S_n / n$. The cells grow with $n$. (b) $S_n / n$ for five runs from numpy seed $12$, for $n \le 10^4$, with the mean $\frac12$ dashed.
:::

::: definition def:mconv-backward (Backward martingale)
Let $\mathcal{G}_0 \supseteq \mathcal{G}_1 \supseteq \mathcal{G}_2 \supseteq \cdots$ be σ-algebras, and let $\mathcal{G}_\infty = \bigcap_n \mathcal{G}_n$. A sequence $(X_n)_{n \ge 0}$ of integrable variables is a **backward martingale** if each $X_n$ is $\mathcal{G}_n$-measurable and
$$ \mathbb{E}[X_n \mid \mathcal{G}_{n+1}] = X_{n+1} \qquad \text{for each } n \ge 0 . $$
:::

::: lean def:mconv-backward
:::

By the tower property, $X_n = \mathbb{E}[X_0 \mid \mathcal{G}_n]$ for each $n$. So a backward martingale is closed by $X_0$, and it is uniformly integrable by @prop:mconv-cexp-ui. For each $N$, the finite sequence $X_N, X_{N-1}, \ldots, X_0$ is a martingale for $\mathcal{G}_N \subseteq \cdots \subseteq \mathcal{G}_0$.

::: theorem thm:mconv-backward (Backward martingale convergence) {lean="none: Mathlib has no convergence theorem for backward martingales, and this library has not proved it yet"}
Let $(X_n)$ be a backward martingale. Then $X_n \to \mathbb{E}[X_0 \mid \mathcal{G}_\infty]$ almost surely and in $L^1$.
:::

::: proof
Fix rationals $a < b$. Let $V_N$ be the number of upcrossings of $[a, b]$ by the martingale $X_N, X_{N-1}, \ldots, X_0$. By @thm:mconv-upcrossing, $(b - a) \, \mathbb{E}[V_N] \le \mathbb{E}[(X_0 - a)^+]$. As $N$ grows, $V_N$ increases to the number $V_\infty$ of times that the sequence $(X_n)$, read from large $n$ down to $0$, goes from below $a$ to above $b$. By monotone convergence $\mathbb{E}[V_\infty] < \infty$, so $V_\infty < \infty$ almost surely. On $\{\liminf_n X_n < a < b < \limsup_n X_n\}$, $V_\infty = \infty$. As in the proof of @thm:mconv-doob, $X_n$ converges almost surely in $[-\infty, \infty]$, to $X_\infty$ say.

By Fatou's lemma, $\mathbb{E}\lvert X_\infty \rvert \le \liminf_n \mathbb{E}\lvert X_n \rvert \le \mathbb{E}\lvert X_0 \rvert$, so $X_\infty$ is finite almost surely. The family $(X_n)$ is uniformly integrable, so $X_n \to X_\infty$ in $L^1$ by @thm:pexp-vitali. For each $m$, $X_\infty$ is the limit of $X_n$ with $n \ge m$, which are $\mathcal{G}_m$-measurable, so $X_\infty$ is $\mathcal{G}_\infty$-measurable. For $A \in \mathcal{G}_\infty \subseteq \mathcal{G}_n$, $\mathbb{E}[X_n ; A] = \mathbb{E}[X_0 ; A]$, and the convergence in $L^1$ gives $\mathbb{E}[X_\infty ; A] = \mathbb{E}[X_0 ; A]$. So $X_\infty = \mathbb{E}[X_0 \mid \mathcal{G}_\infty]$.
:::

Unlike @thm:mconv-doob, this theorem needs no condition: the closing variable $X_0$ is given from the start.

## A third proof of the strong law

Chapter 4 proved the strong law with truncation (@thm:slaw-kolmogorov), and N6 proved it with Fubini's theorem (N6, @thm:fub-strong-law). The backward martingale gives a third proof, which also gives convergence in $L^1$.

::: proposition prop:mconv-slln (The strong law by backward martingales)
Let $X_1, X_2, \ldots$ be i.i.d. and integrable, with the mean $\mu$, and $S_n = X_1 + \cdots + X_n$. Then $S_n / n \to \mu$ almost surely and in $L^1$.
:::

::: proof
Let $\mathcal{G}_n = \sigma(S_n, X_{n+1}, X_{n+2}, \ldots)$. Since $S_{n+1} = S_n + X_{n+1}$, these σ-algebras decrease. The σ-algebra $\sigma(X_{n+1}, X_{n+2}, \ldots)$ is independent of $\sigma(X_1, S_n)$ by the grouping lemma (@thm:indep-grouping), so part 2 of @prop:cexp-independent gives $\mathbb{E}[X_1 \mid \mathcal{G}_n] = \mathbb{E}[X_1 \mid S_n]$.

For $k \le n$, the pairs $(X_k, S_n)$ and $(X_1, S_n)$ have the same law, since a swap of $X_1$ and $X_k$ does not change the law of the sequence or the sum. So $\mathbb{E}[X_k \mid S_n] = g(S_n)$ with one function $g$ for each $k \le n$. Their sum over $k \le n$ is $\mathbb{E}[S_n \mid S_n] = S_n$, so $\mathbb{E}[X_1 \mid \mathcal{G}_n] = S_n / n$.

By @thm:mconv-backward, $S_n / n \to L$ almost surely and in $L^1$. For each $k$, $L = \lim_n (X_{k+1} + \cdots + X_n)/n$, so $L$ is a tail variable of the sequence. By @prop:indep-tail-constant it is a constant $c$, and $c = \mathbb{E}[L] = \lim_n \mathbb{E}[S_n / n] = \mu$ by the convergence in $L^1$.
:::

::: lean prop:mconv-slln
:::

Each event of $\mathcal{G}_\infty$ is exchangeable (@def:indep-exchangeable), since a permutation of $X_1, \ldots, X_n$ does not change $S_n$ or the later variables. So the Hewitt-Savage law (@thm:indep-hewitt-savage) also shows that $\mathcal{G}_\infty$ is trivial, and gives $L = \mu$ in a second way.

The same method proves a theorem of de Finetti [@definetti1937]. Pólya's urn is not an i.i.d. sequence, but its draws are exchangeable: by @eq:mconv-mixture, given $M_\infty = \theta$ they are independent coins with the probability $\theta$ of red. De Finetti's theorem says that each infinite exchangeable sequence of $0$s and $1$s has this form.

::: proposition prop:mconv-de-finetti (De Finetti's theorem) {lean="none: the proof needs the conditional law of an exchangeable sequence given its limit frequency, which Mathlib does not have"}
Let $X_1, X_2, \ldots$ be random variables with values in $\{0, 1\}$ whose joint law does not change under finite permutations of the terms. Then there is a random variable $\Theta$ with values in $[0, 1]$ such that, given $\Theta = \theta$, the $X_k$ are independent with $\mathbb{P}(X_k = 1) = \theta$.
:::

We only sketch the proof. Let $\mathcal{E}_n$ be the σ-algebra of events that do not change under permutations of $X_1, \ldots, X_n$. The $\mathcal{E}_n$ decrease, and symmetry gives $\mathbb{E}[X_1 \mid \mathcal{E}_n] = S_n / n$. The proof applies @thm:mconv-backward to them, and $\Theta = \lim_n S_n / n$. The coin with a random bias of Chapter 9 (@prop:cexp-random-bias) is the case where $\Theta$ is uniform, and it has the same law as the urn from one red and one blue ball.

::: check chk:mconv-backward
1. Check $\mathbb{E}[X_1 \mid S_3 = 1] = \frac13$ for three fair coins by listing the outcomes.
2. Why is a backward martingale always uniformly integrable, while a forward one need not be?
3. In the proof of @prop:mconv-slln, where is the identical law of the $X_k$ used?
:::
