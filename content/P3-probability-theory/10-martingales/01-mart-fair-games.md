---
title: Fair games and betting strategies
---

Let $X_1, X_2, \ldots$ be independent fair signs, $\mathbb{P}(X_k = 1) = \mathbb{P}(X_k = -1) = \frac12$, and $S_n = X_1 + \cdots + X_n$ with $S_0 = 0$. A player who bets $1$ on each toss has the fortune $S_n$ after $n$ tosses. Each rule of the opening table decides from the tosses seen so far.

## The doubling strategy

The player bets $1$, doubles the stake after each loss, and stops after the first win. If the first win comes at toss $k$, she has lost $1 + 2 + \cdots + 2^{k-2} = 2^{k-1} - 1$ and wins $2^{k-1}$, so her gain is $1$. A first win comes with probability $1$, so the gain is $1$ almost surely.

The catch is the money she needs on the way. With at most $m$ bets, she wins $1$ with probability $1 - 2^{-m}$ and loses $2^m - 1$ with probability $2^{-m}$, and the mean gain is $(1 - 2^{-m}) - (2^m - 1) 2^{-m} = 0$. @fig:mart-doubling shows a player who repeats this game with $m = 10$. Without a bound on the bets, the last stake $2^{k-1}$ has the mean $\sum_{k \ge 1} 2^{k-1} 2^{-k} = \infty$.

::: figure fig:mart-doubling {fig=p3-mart-doubling width=1.0}
The total gain of a player who plays the doubling strategy with at most ten bets in $3000$ rounds, from numpy seed $4$. Each round wins $1$ with probability $1 - 2^{-10}$ and loses $1023$ with probability $2^{-10}$. The three drops are the three lost rounds, and the total after $3000$ rounds is $-72$.
:::

## Stopping when ahead

The second rule bets $1$ until the fortune first reaches $1$. Let $\tau = \min\{n : S_n = 1\}$. By P1, @prop:gamblers-ruin with $p = \frac12$, the walk from $0$ reaches $1$ before $-N$ with probability $\frac{N}{N + 1}$, and the mean time to leave $(-N, 1)$ is $N$. Let $N \to \infty$: $\tau < \infty$ and $S_\tau = 1$ almost surely, but $\mathbb{E}[\tau] = \infty$. Again the mean changes only through something unbounded: before $\tau$ the walk can go far below $0$. The next three sections make fair games (@sec:mart-martingales), strategies (@sec:mart-transforms) and times to stop (@sec:mart-stopping) precise.

::: check chk:mart-fair-games
1. In the doubling strategy with at most $m = 3$ bets, list the outcomes, their probabilities and the gains, and check that the mean gain is $0$.
2. With $\tau = \min\{n : S_n = 1\}$, we will see that $\mathbb{E}[S_{\tau \wedge n}] = 0$ for each $n$, while $S_{\tau \wedge n} \to 1$. Which values of $S_{\tau \wedge n}$ keep the mean at $0$?
:::
