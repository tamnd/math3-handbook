---
title: The strong Markov property
---

A walk steps up with the probability $0.6$ and down with the probability $0.4$. Let $\tau$ be its first visit to $3$. The time $\tau$ is random, but the walk does not look ahead to decide it. After $\tau$ the walk should start afresh from $3$, so that $X_{\tau + 20} - X_\tau$ has the law of the walk after $20$ steps from $0$. @fig:mkv-strong-markov tests this. The mean of $\tau$ in the simulation is $14.82$, against $3 / 0.2 = 15$ by Wald's identity (@thm:mart-wald), and the mean gain after $\tau$ is $4.05$, against $20 \cdot 0.2 = 4$.

::: figure fig:mkv-strong-markov {fig=p3-mkv-strong-markov width=1.0 panels=2}
The walk with up steps of probability $0.6$, cut at its first visit $\tau$ to $3$, from numpy seed $13$. (a) One path: the part before $\tau$ in grey, and $20$ steps after $\tau$ in colour. (b) The frequencies of $X_{\tau + 20} - X_\tau$ in $10\,000$ runs, with the law of the walk after $20$ steps from $0$ as dots. They differ by at most $0.006$.
:::

::: theorem thm:mkv-strong-markov (Strong Markov property) {lean="none: the proof needs the shift of a path and the simple Markov property for the shifted path, which this library has not stated yet"}
Let $(X_n)$ be the canonical chain with the kernel $P$ and the initial law $\mu$, and let $\tau$ be a stopping time for $(\mathcal{F}_n)$. For each bounded measurable $F$ on $\Omega$ and each $A \in \mathcal{F}_\tau$,
$$ \mathbb{E}_\mu\big[F \circ \theta_\tau ; A \cap \{\tau < \infty\}\big] = \mathbb{E}_\mu\big[\mathbb{E}_{X_\tau}[F] ; A \cap \{\tau < \infty\}\big] . $$
So given $\mathcal{F}_\tau$ and $\tau < \infty$, the path $X \circ \theta_\tau = (X_\tau, X_{\tau + 1}, \ldots)$ has the law $\mathbb{P}_{X_\tau}$.
:::

::: proof
By the definition of $\mathcal{F}_\tau$ (@def:mart-past-at-stopping), $A_n = A \cap \{\tau = n\}$ lies in $\mathcal{F}_n$. On $\{\tau = n\}$ we have $\theta_\tau = \theta_n$ and $X_\tau = X_n$. So by @eq:mkv-simple-markov,
$$ \mathbb{E}_\mu[F \circ \theta_\tau ; A_n] = \mathbb{E}_\mu[F \circ \theta_n ; A_n] = \mathbb{E}_\mu\big[\mathbb{E}_{X_n}[F] ; A_n\big] = \mathbb{E}_\mu\big[\mathbb{E}_{X_\tau}[F] ; A_n\big] . $$
The sets $A_n$ are disjoint with the union $A \cap \{\tau < \infty\}$, and $F$ is bounded. Sum over $n$ by dominated convergence (N6, @thm:mct-dominated).
:::

This is the **strong Markov property**. For a fixed $\tau = n$ it is @eq:mkv-simple-markov. It fails for times that look ahead. Let $\sigma$ be the last $n \le 10$ with $X_n = 0$, for the walk from $0$. On $\{\sigma \le 8\}$ the walk is not at $0$ at the time $\sigma + 2$. A fresh walk from $0$ is back at $0$ at time $2$ with the probability $2 \cdot 0.6 \cdot 0.4 = 0.48$.

Two uses on a countable set $S$. Let $T_y = \min\{n \ge 1 : X_n = y\}$, and let $T_y^{(k)}$ be the time of the $k$-th visit to $y$ after time $0$. Then $T_y^{(k+1)} = T_y^{(k)} + T_y \circ \theta_{T_y^{(k)}}$ on $\{T_y^{(k)} < \infty\}$, and $X_{T_y^{(k)}} = y$. The theorem with $F = \mathbf{1}_{\{T_y < \infty\}}$ and $A = \Omega$ gives
$$ \mathbb{P}_y\big(T_y^{(k+1)} < \infty\big) = \mathbb{P}_y\big(T_y^{(k)} < \infty\big) \, \mathbb{P}_y(T_y < \infty) . $$
So the number of returns to $y$ is geometric, as in P1, @prop:markov-returns-geometric. In the same way, with $\tau = T_y$, $A = \{T_y = j\}$ and $F = \mathbf{1}_{\{X_{n-j} = y\}}$, we get the first passage decomposition
$$ P^n(x, y) = \sum_{j=1}^{n} \mathbb{P}_x(T_y = j) \, P^{n-j}(y, y) \quad (n \ge 1) . $$ {#eq:mkv-first-passage}

## Martingales of a chain

::: proposition prop:mkv-chain-martingale (Martingales of a chain)
Let $(X_n)$ be a Markov chain with the kernel $P$, and let $f$ be bounded and measurable. Then
$$ M_n = f(X_n) - f(X_0) - \sum_{k=0}^{n-1} (Pf - f)(X_k) $$
is a martingale for $(\mathcal{F}_n)$.
:::

::: proof
$M_n$ is bounded by $(2n + 2) \sup \lvert f \rvert$ and adapted. Its increment is $M_{n+1} - M_n = f(X_{n+1}) - Pf(X_n)$, and part 3 of @prop:mkv-kernel-compose gives $\mathbb{E}[f(X_{n+1}) \mid \mathcal{F}_n] = Pf(X_n)$.
:::

::: lean prop:mkv-chain-martingale
:::

The operator $P - I$ plays the part of a derivative: $f(X_n)$ drifts at the rate $(Pf - f)(X_n)$. A function with $Pf = f$ on a set $D$ is harmonic on $D$, and then $f(X_n)$ has no drift while the chain is in $D$.

::: proposition prop:mkv-harmonic-hitting (Harmonic functions and hitting)
Let $A \in \mathcal{E}$, let $H_A = \min\{n \ge 0 : X_n \in A\}$, and let $f$ be bounded and measurable with $Pf = f$ on $E \setminus A$. Then $f(X_{n \wedge H_A})$ is a martingale under each $\mathbb{P}_x$. If $\mathbb{P}_x(H_A < \infty) = 1$, then
$$ f(x) = \mathbb{E}_x\big[f(X_{H_A})\big] . $$
:::

::: proof
The increment $f(X_{(n+1) \wedge H_A}) - f(X_{n \wedge H_A})$ is $\mathbf{1}_{\{H_A > n\}} (M_{n+1} - M_n)$, with $M$ from @prop:mkv-chain-martingale, since $Pf(X_n) = f(X_n)$ on $\{H_A > n\}$. The event $\{H_A > n\}$ lies in $\mathcal{F}_n$, so this is a martingale transform (@thm:mart-transform). So $\mathbb{E}_x[f(X_{n \wedge H_A})] = f(x)$. As $n \to \infty$, $f(X_{n \wedge H_A}) \to f(X_{H_A})$ on $\{H_A < \infty\}$, and bounded convergence gives the formula.
:::

::: lean prop:mkv-harmonic-hitting
:::

For a walk on $\{0, \ldots, 6\}$ with up steps of probability $p$ and $A = \{0, 6\}$, let $f(0) = 0$ and $f(6) = 1$. With $r = (1 - p)/p \ne 1$, the function $f(i) = (r^i - 1)/(r^6 - 1)$ is harmonic on $\{1, \ldots, 5\}$, and the walk reaches $A$ almost surely. So $f(i) = \mathbb{P}_i(\text{reach } 6 \text{ before } 0)$, the gambler's ruin of P1, @prop:gamblers-ruin. The Go function `HitBefore` runs $10^5$ walks with $p = 0.4$ and seed $2$. It finds $0.0490$, $0.2285$ and $0.6355$ from $1$, $3$ and $5$, against the exact $0.04812$, $0.22857$ and $0.63459$ of `HitExact`.

With the convergence theorem the martingale also shows that a bounded function $f$ with $Pf = f$ on all of $S$ is constant, for an irreducible recurrent chain. By @thm:mconv-doob the bounded martingale $f(X_n)$ converges almost surely. Fix a state $y$. Under $\mathbb{P}_y$ the chain returns to $y$ infinitely often (P1, @prop:markov-returns-geometric). By the strong Markov property the excursions between these returns are independent, and each one visits $x$ with the same probability $\mathbb{P}_y(T_x < T_y) > 0$. So the chain visits each state $x$ infinitely often, and $f(X_n)$ takes the values $f(x)$ and $f(y)$ infinitely often. A convergent sequence has one limit, so $f(x) = f(y)$ for all $x, y$.

::: check chk:mkv-strong-markov
1. Is $\tau + 1$ a stopping time when $\tau$ is one? Is $\tau - 1$?
2. In @fig:mkv-strong-markov, why is $X_\tau - X_{\tau - 1} = 1$ for each run, while $X_{\tau + 1} - X_\tau = 1$ only with the probability $0.6$?
3. For the fair walk on $\{0, \ldots, 6\}$, show that $f(i) = i / 6$ is harmonic on $\{1, \ldots, 5\}$, and find $\mathbb{P}_2(\text{reach } 6 \text{ before } 0)$.
:::
