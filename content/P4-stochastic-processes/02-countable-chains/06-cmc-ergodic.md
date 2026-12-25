---
title: The ergodic theorem
---

P1 stated the ergodic theorem for finite chains and sketched its proof (@thm:markov-ergodic). The excursions give the full proof on a countable set. Each excursion from a fixed state adds an independent term to the sum, and the strong law does the rest. For a law $\pi$ on $S$ and a function $f : S \to \mathbb{R}$ with $\sum_y \pi(y) |f(y)| < \infty$ we write $\pi(f) = \sum_y \pi(y) f(y)$.

::: theorem thm:cmc-ergodic (Ergodic theorem for Markov chains) {lean="none: the ergodic theorem for chains needs recurrence theory, which Mathlib does not have"}
Let $P$ be irreducible and positive recurrent, with the stationary law $\pi$. Let $f : S \to \mathbb{R}$ satisfy $\sum_y \pi(y) |f(y)| < \infty$. Then for each initial law $\mu$,
$$ \frac1n \sum_{k=0}^{n-1} f(X_k) \to \pi(f) \quad \mathbb{P}_\mu\text{-almost surely} . $$ {#eq:cmc-ergodic}
:::

::: proof
First let $f \ge 0$, and let $\mu = \delta_x$ for a fixed state $x$. Let
$$ Y_k = \sum_{j = \tau_x^{(k-1)}}^{\tau_x^{(k)} - 1} f(X_j) $$
be the sum of $f$ over the $k$-th excursion from $x$. It is a function of $E_k$, so by @prop:cmc-excursions-iid the $Y_k$ are i.i.d. under $\mathbb{P}_x$. The sum $Y_1$ counts $f(y)$ once for each visit to $y$ in the first excursion, so $\mathbb{E}_x[Y_1] = \sum_y \mu_x(y) f(y)$ by @eq:cmc-excursion-measure. By @thm:cmc-invariant-measure and @eq:cmc-kac, $\mu_x = m_x \pi$, so $\mathbb{E}_x[Y_1] = m_x \pi(f) < \infty$. By the strong law for i.i.d. variables with a finite mean (@prop:slaw-iid-truncation), $(Y_1 + \cdots + Y_k)/k \to m_x \pi(f)$ almost surely.

Let $N = V_x(n)$ be the number of visits to $x$ before the time $n$. The times $0, \ldots, n - 1$ contain the first $N - 1$ excursions and lie in the first $N$. Since $f \ge 0$,
$$ \sum_{k=1}^{N-1} Y_k \le \sum_{j=0}^{n-1} f(X_j) \le \sum_{k=1}^{N} Y_k . $$
By @eq:cmc-visit-fraction, $N / n \to 1/m_x$, and in particular $N \to \infty$. Write the left side divided by $n$ as $\frac{N - 1}{n}$ times the mean of $Y_1, \ldots, Y_{N-1}$. It tends to $\frac{1}{m_x} \, m_x \pi(f) = \pi(f)$, and so does the right side. For a general $f$, apply this to $f^+$ and $f^-$, which have finite means under $\pi$, and subtract.

Now let $A$ be the event that the averages of $f$ tend to $\pi(f)$, and let $y \in S$. Under $\mathbb{P}_y$ the hitting time $T = \tau_x$ is finite almost surely, by @prop:cmc-recurrent-closed. For $n > T$,
$$ \frac1n \sum_{k=0}^{n-1} f(X_k) = \frac1n \sum_{k=0}^{T - 1} f(X_k) + \frac{n - T}{n} \cdot \frac{1}{n - T} \sum_{j=0}^{n - T - 1} f(X_{T + j}) . $$
The first term is a finite sum divided by $n$, so it tends to $0$, and $(n - T)/n \to 1$. So $\mathbf{1}_A = \mathbf{1}_A \circ \theta_T$ on $\{T < \infty\}$. Since $X_T = x$, the strong Markov property (@thm:mkv-strong-markov) gives $\mathbb{P}_y(A) = \mathbb{P}_x(A) = 1$. Finally $\mathbb{P}_\mu(A) = \sum_y \mu(y) \mathbb{P}_y(A) = 1$.
:::

This is the **ergodic theorem for Markov chains**. The proof does not use the period, so the theorem holds for periodic chains too. If $f \ge 0$ and $\pi(f) = \infty$, the same sandwich with @prop:slaw-infinite-mean shows that the averages tend to $\infty$. With $f = \mathbf{1}_{\{y\}}$ the theorem says that the fraction $V_y(n)/n$ of the time spent at $y$ tends to $\pi(y)$ from each start. This extends @eq:cmc-visit-fraction, which needed the start at $y$. Since $0 \le V_y(n)/n \le 1$, dominated convergence then gives
$$ \frac1n \sum_{k=0}^{n-1} P^k(x, y) \to \pi(y) \quad \text{for all } x, y \in S . $$ {#eq:cmc-cesaro}

::: example ex:cmc-rain-ergodic (What the rain chain predicts)
For the rain chain @eq:cmc-rain-chain, @thm:cmc-ergodic with $f = \mathbf{1}_{\{1\}}$ says that the fraction of wet days tends to $\pi(1) = 269/1343 \approx 0.2003$, from a wet start and from a dry start. The $10^6$ simulated days of @ex:cmc-rain-spells have the fraction $0.1998$. The record has $536$ wet days out of $2708$, a fraction of $0.1979$. The theorem is about the model, and the record is not a path of the model. It is $30$ winters of about $90$ days, each with its own start. The agreement of $0.1979$ with $0.2003$ does not test the model either, since $a$ and $b$ were fitted to the same days. The lengths of the spells test it (@exr:cmc-winters-compute). The same theorem for functions of two consecutive states justifies the estimates $a$ and $b$ of @sec:cmc-opening (@exr:cmc-pairs).
:::

For the reflected walk with $p = 0.4$ and $f(x) = x$, the mean under $\pi(k) = \frac13 (\frac23)^k$ is $\pi(f) = \sum_k k \, \pi(k) = 2$. @fig:cmc-ergodic draws the running averages of five paths from different starts. The path of $10^6$ steps from $0$ of the index of this chapter has the average $1.980$.

::: figure fig:cmc-ergodic {fig=p4-cmc-ergodic width=1.0}
The running averages $\frac1n (X_0 + \cdots + X_{n-1})$ of the reflected walk with $p = 0.4$, from the states $0$, $0$, $10$, $20$ and $40$, from numpy seed $8$, on a log scale in $n$. All five are within $0.15$ of $\pi(f) = 2$ at $n = 10^5$. The path from $40$ still has an average above $3$ at $n = 1000$.
:::

::: pitfall pit:cmc-slow-start (The limit does not depend on the start, but the speed does)
From $40$ the reflected walk with $p = 0.4$ needs on average $40/(1 - 2p) = 200$ steps to reach $0$, by Wald's identity, and the expected sum of the $X_k$ over these steps is $4500$. By first step analysis, the mean sum from $h$ is $(5h^2 + 25h)/2$. Divided by $n$, this first piece tends to $0$, as the proof shows. But at $n = 1000$ it still adds $4.5$ to the average in the mean, against the limit $2$. Long simulations often drop the first part of each path for this reason. The theorem says nothing about the size of this term at a given $n$.
:::

A chain that is not positive recurrent has no stationary law, and it spends a vanishing fraction of the time at each state.

::: proposition prop:cmc-null-fraction (Chains that are not positive recurrent) {lean="none: the proof rests on the ergodic theorem for Markov chains, which is not in Lean yet"}
Let $P$ be irreducible and not positive recurrent. For each initial law $\mu$ and each state $y$, $V_y(n)/n \to 0$ $\mathbb{P}_\mu$-almost surely. So for each finite set $F \subseteq S$, the fraction of the times $k < n$ with $X_k \in F$ tends to $0$.
:::

::: proof
Let the chain be transient. By @prop:markov-returns-geometric, the number of visits to $y$ is finite $\mathbb{P}_y$-almost surely. Under $\mathbb{P}_\mu$, the path after the first visit to $y$ is a chain from $y$, by the strong Markov property at $\tau_y$. So the number of visits is finite $\mathbb{P}_\mu$-almost surely, and $V_y(n)$ stays bounded. Let the chain be null recurrent. Then $V_y(n)/n \to 1/m_y = 0$ $\mathbb{P}_y$-almost surely, by @eq:cmc-visit-fraction. The last part of the proof of @thm:cmc-ergodic, with $x = y$ and $f = \mathbf{1}_{\{y\}}$, carries this to $\mathbb{P}_\mu$. For the finite set $F$, add the fractions for $y \in F$.
:::

So for every irreducible chain and every start, $V_y(n)/n \to 1/m_y$, with $1/\infty = 0$. A transient state has $m_y = \infty$, since $\tau_y^+ = \infty$ with a positive probability. The simple random walk on $\mathbb{Z}$ with the seed $4$ spends a fraction $0.0003$ of $10^6$ steps at $0$. The walk is null recurrent, and $P^{2n}(0, 0) \approx 1/\sqrt{\pi n}$ predicts a fraction of the order $10^{-3}$.

::: check chk:cmc-ergodic
1. For the reflected walk with $p = 0.4$, find the limit of the fraction of the times $k < n$ with $X_k \ge 3$.
2. The chain on $\{0, 1\}$ with $P(0, 1) = P(1, 0) = 1$ has the period $2$. What does @thm:cmc-ergodic say about it, and does $P^n(0, 0)$ converge?
3. For the reflected walk with $p = 0.4$ and $f(x) = 2^x$, does @thm:cmc-ergodic apply? What do the averages do?
:::
