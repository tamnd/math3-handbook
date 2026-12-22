---
title: Recurrence and invariant laws
---

The questions of Chapter 2 return: does the chain come back to a state, and does it have a stationary law? The jump chain answers the first question. The second one depends on the clocks as well. In this section $Q$ is irreducible, which means that $\Pi$ is irreducible. If $S$ has at least two states, then $q(x) > 0$ for all $x$. We assume this, since a chain on one state never moves.

## Recurrence {#sec:ctq-recurrence}

A state $x$ is recurrent for the minimal chain if the set of times $\{t : X_t = x\}$ is unbounded almost surely under $\mathbb{P}_x$, and transient if this set is bounded almost surely.

::: proposition prop:ctq-recurrence (Recurrence by the jump chain)
Each state is either recurrent or transient, and it has the same type for the minimal chain and for the jump chain. All states have the same type. For all $x$,
$$ \int_0^\infty P_t(x, x) \, dt = \frac{1}{q(x)} \sum_{n=0}^{\infty} \Pi^n(x, x) , $$ {#eq:ctq-green}
and $x$ is recurrent exactly when this is infinite. A recurrent chain does not explode. Moreover $P_t(x, y) > 0$ for all $x, y \in S$ and all $t > 0$.
:::

::: proof
Let $x$ be recurrent for the jump chain. By @prop:ctq-nonexplosion the chain from $x$ does not explode, so $J_n \to \infty$. The jump chain is in $x$ at infinitely many $n$, so $X$ is in $x$ at arbitrarily large times. Let $x$ be transient for the jump chain. Then $Y_n = x$ for finitely many $n$ only. The last visit ends at a finite jump time, so the set of times is bounded. The jump chain is irreducible, so all its states have the same type (P1, @prop:markov-recurrence-class). The left side of @eq:ctq-green is the mean total time in $x$. Each visit of the jump chain to $x$ adds a holding time with the mean $1/q(x)$, which gives the right side. By P1, @thm:recurrence-criterion the sum is infinite exactly for recurrent $x$. Finally, let $x = y_0, y_1, \ldots, y_n = y$ be a path with positive rates. Then @eq:ctq-path-weight is positive for each $t > 0$, and $P_t(x, y)$ is at least this number.
:::

## Mean return times {#sec:ctq-return}

Let $H_x = \inf \{t \ge J_1 : X_t = x\}$ be the time of the first return to $x$, with $H_x = \infty$ if there is none, and let $m_x = \mathbb{E}_x[H_x]$. A recurrent state is positive recurrent if $m_x < \infty$, and null recurrent if $m_x = \infty$. This matches Chapter 2, but $m_x$ now contains the holding times.

An equation $\pi Q = 0$ for a law $\pi$ means that for each $y$ the flow into $y$ equals the flow out:
$$ \sum_{x \ne y} \pi(x) q(x, y) = \pi(y) q(y) . $$ {#eq:ctq-balance}
In terms of $\nu(x) = \pi(x) q(x)$ this is $\nu \Pi = \nu$. So $\pi Q = 0$ holds exactly when $\nu$ is an invariant measure of the jump chain. The measure $\nu$ counts jumps, and $\pi$ weighs each visit with its mean length $1/q(x)$.

::: theorem thm:ctq-invariant (Invariant laws and positive recurrence)
Let $Q$ be irreducible and non-explosive. The following are equivalent.

1. Some state is positive recurrent.
2. Every state is positive recurrent.
3. There is a law $\pi$ on $S$ with $\pi Q = 0$.

In this case $\pi$ is unique, $\pi P_t = \pi$ for all $t \ge 0$, and
$$ \pi(x) = \frac{1}{q(x) \, m_x} \quad \text{for each } x \in S . $$ {#eq:ctq-kac}
:::

::: proof
For $x \in S$ let $\mu_x(y)$ be the mean number of visits of the jump chain to $y$ before its first return to $x$, where the time $0$ counts (@eq:cmc-excursion-measure). Given the jump chain, each visit to $y$ lasts for a mean time $1/q(y)$. So
$$ \lambda_x(y) = \mu_x(y) / q(y) , \qquad \sum_y \lambda_x(y) = \mathbb{E}_x[\min(H_x, \zeta)] , $$ {#eq:ctq-occupation}
where $\lambda_x(y)$ is the mean time that the chain from $x$ spends in $y$ before $\min(H_x, \zeta)$.

(1 implies 3.) Let $x$ be positive recurrent. Then the jump chain is recurrent, and $\mu_x$ is an invariant measure with $\mu_x(x) = 1$ by @thm:cmc-invariant-measure. So $\lambda_x Q = 0$. The total mass of $\lambda_x$ is $m_x < \infty$. So $\pi = \lambda_x / m_x$ is a law with $\pi Q = 0$ and $\pi(x) = 1/(q(x) m_x)$.

(3 implies 2, and uniqueness.) Let $\pi$ be a law with $\pi Q = 0$, and let $\nu(y) = \pi(y) q(y)$, so $\nu \Pi = \nu$. If $\nu(x) > 0$ and $\Pi(x, y) > 0$, then $\nu(y) > 0$. So $\nu > 0$ everywhere, since $\Pi$ is irreducible. Fix $x$, and let $\tau$ be the first return time of the jump chain to $x$. We claim that for each $n \ge 1$ and $y \ne x$,
$$ \nu(y) \ge \nu(x) \sum_{k=1}^{n} \mathbb{P}_x(Y_k = y, k < \tau) . $$
For $n = 1$ this is $\nu(y) \ge \nu(x) \Pi(x, y)$. If it holds for $n$, insert it in $\nu(y) = \nu(x) \Pi(x, y) + \sum_{z \ne x} \nu(z) \Pi(z, y)$, and the claim for $n + 1$ follows by the Markov property. So $\nu \ge \nu(x) \mu_x$, and
$$ \mathbb{E}_x[\min(H_x, \zeta)] = \sum_y \frac{\mu_x(y)}{q(y)} \le \frac{1}{\nu(x)} \sum_y \pi(y) = \frac{1}{\pi(x) q(x)} < \infty . $$
So $\min(H_x, \zeta) < \infty$ almost surely. Here we use that $Q$ is non-explosive: $\zeta = \infty$, so $H_x < \infty$ almost surely, and $m_x < \infty$. Hence $x$ is positive recurrent. The jump chain is recurrent, so $\nu = \nu(x) \mu_x$ by @thm:cmc-invariant-measure. Then $\pi$ is a multiple of $\lambda_x$, and as a law it is $\lambda_x / m_x$. This proves uniqueness and @eq:ctq-kac. It is clear that 2 implies 1.

($\pi P_t = \pi$.) Fix $x$ and write $H = H_x$. The event $\{s < H\}$ lies in $\mathcal{F}_s$, so by @lem:ctq-markov
$$ (\lambda_x P_t)(y) = \int_0^\infty \mathbb{P}_x(s < H, X_{s+t} = y) \, ds = \mathbb{E}_x \int_t^{H + t} \mathbf{1}\{X_s = y\} \, ds . $$
Compare this with the integral from $0$ to $H$, which has the mean $\lambda_x(y)$. We lose the part from $0$ to $t$ and gain the part from $H$ to $H + t$. After $H$ the chain starts again from $x$, so both parts have the same finite mean. So $\lambda_x P_t = \lambda_x$.
:::

A law $\pi$ with $\pi P_t = \pi$ for all $t$ is a [[stationary-distribution|stationary law]]: a chain with $X_0 \sim \pi$ has the law $\pi$ at each time. For the help desk with $\pi(0) = \frac19$, which Section 6.7 finds, @eq:ctq-kac gives $m_0 = 9 / \lambda = 13.5$ minutes. So the desk becomes empty every $13.5$ minutes on average, and it then stays empty for $1.5$ minutes.

The proof uses non-explosion in one place only, for the step from 3 to 2. It is needed there.

::: example ex:ctq-false-law (A law with πQ = 0 for a chain that explodes)
Let $S = \{0, 1, 2, \ldots\}$ with the birth rates $\lambda_k = 2 \cdot 4^k$ for $k \ge 0$ and the death rates $\mu_k = 4^k$ for $k \ge 1$. The law $\pi(k) = 2^{-(k+1)}$ satisfies
$$ \pi(k) \lambda_k = 2^{-(k+1)} \cdot 2 \cdot 4^k = 2^{k} = 2^{-(k+2)} \cdot 4^{k+1} = \pi(k+1) \mu_{k+1} . $$
So $\pi Q = 0$ (P3, @prop:mkv-birth-death-stationary). But the jump chain goes up with the probability $\frac23$ from each $k \ge 1$. It lies above a random walk with the mean step $\frac13$, so by the strong law $Y_n \ge n/4$ for all large $n$. Hence it is transient, and $R \le \sum_n 1/q(Y_n) < \infty$ since $q(k) \ge 4^k$. The chain explodes almost surely, and no state is recurrent.

The law $\pi$ is not stationary. The sum of $\pi P_t$ is $\mathbb{P}_\pi(\zeta > t)$, which tends to $0$ as $t \to \infty$.
:::

::: pitfall pit:ctq-invariant (Solve πQ = 0, then check explosion)
A normalized solution of $\pi Q = 0$ proves nothing about the long run until explosion is excluded. Bounded rates, a recurrent jump chain or the condition @eq:ctq-drift-condition are enough.
:::

::: check chk:ctq-invariant
1. A chain on two states has the rates $q(1, 2) = 1$ and $q(2, 1) = 3$. Find $\pi$, $m_1$ and the stationary law of the jump chain.
2. All rates $q(x)$ are equal to $1$. Compare the laws $\pi$ of $X$ and of the jump chain.
3. In @ex:ctq-false-law, where does the proof that 3 implies 2 fail?
:::
