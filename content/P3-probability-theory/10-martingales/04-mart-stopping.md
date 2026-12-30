---
title: Stopping times
---

A player must decide to stop at time $n$ from what she knows at time $n$. "Stop the first time the fortune is $5$" is such a rule. "Stop at the highest fortune" is not.

::: definition def:mart-stopping-time (Stopping time)
A **stopping time** for $(\mathcal{F}_n)$ is a map $\tau \colon \Omega \to \{0, 1, 2, \ldots\} \cup \{\infty\}$ with $\{\tau = n\} \in \mathcal{F}_n$ for each $n \ge 0$.
:::

::: lean def:mart-stopping-time
:::

An equivalent condition is $\{\tau \le n\} \in \mathcal{F}_n$ for each $n$, since $\{\tau \le n\} = \bigcup_{k \le n} \{\tau = k\}$. Then $\{\tau \ge n\} = \{\tau \le n - 1\}^c \in \mathcal{F}_{n-1}$: whether the player is still in the game at round $n$ is known before round $n$.

The main examples are hitting times. Let $(X_n)$ be adapted, let $B$ be a Borel set, and let $\tau_B = \min\{n \ge 0 : X_n \in B\}$, with $\min \emptyset = \infty$. Then
$$ \{\tau_B = n\} = \{X_0 \notin B\} \cap \cdots \cap \{X_{n-1} \notin B\} \cap \{X_n \in B\} \in \mathcal{F}_n , $$
so $\tau_B$ is a stopping time. So is a constant. The time $\nu \le 60$ at which a walk has its highest value is not, since $\{\nu = n\}$ depends on the steps after time $n$.

## The past at a stopping time

An event $A$ is known at the time $\tau$ when, on $\{\tau = n\}$, it is known at time $n$.

::: definition def:mart-past-at-stopping (The σ-algebra of a stopping time)
For a stopping time $\tau$, the **σ-algebra of the past** at $\tau$ is
$$ \mathcal{F}_\tau = \big\{ A \in \mathcal{F} : A \cap \{\tau = n\} \in \mathcal{F}_n \text{ for each } n \ge 0 \big\} . $$
For an adapted $(X_n)$, the variable $X_\tau$ is $X_{\tau(\omega)}(\omega)$ on $\{\tau < \infty\}$. The **stopped process** is $X^\tau_n = X_{\tau \wedge n}$, where $\tau \wedge n = \min(\tau, n)$.
:::

::: lean def:mart-past-at-stopping
:::

::: proposition prop:mart-stopping-rules (Rules for stopping times)
Let $\tau$ and $\sigma$ be stopping times, and let $(X_n)$ be adapted.

1. $\tau \wedge \sigma$ and $\tau \vee \sigma = \max(\tau, \sigma)$ are stopping times.
2. $\mathcal{F}_\tau$ is a σ-algebra, and $\tau$ is $\mathcal{F}_\tau$-measurable. If $\tau = m$ is constant, then $\mathcal{F}_\tau = \mathcal{F}_m$.
3. If $\tau \le \sigma$, then $\mathcal{F}_\tau \subseteq \mathcal{F}_\sigma$.
4. If $\tau < \infty$, then $X_\tau$ is $\mathcal{F}_\tau$-measurable.
:::

::: proof
1. $\{\tau \wedge \sigma \le n\} = \{\tau \le n\} \cup \{\sigma \le n\}$ and $\{\tau \vee \sigma \le n\} = \{\tau \le n\} \cap \{\sigma \le n\}$ are in $\mathcal{F}_n$.

2. $\Omega \in \mathcal{F}_\tau$ since $\{\tau = n\} \in \mathcal{F}_n$. If $A \in \mathcal{F}_\tau$, then $A^c \cap \{\tau = n\} = \{\tau = n\} \setminus (A \cap \{\tau = n\}) \in \mathcal{F}_n$. Countable unions pass through the intersection with $\{\tau = n\}$. For each $m$, $\{\tau = m\} \cap \{\tau = n\}$ is $\emptyset$ or $\{\tau = n\}$, so $\{\tau = m\} \in \mathcal{F}_\tau$. If $\tau = m$, then $A \cap \{\tau = n\}$ is $A$ for $n = m$ and $\emptyset$ otherwise.

3. Let $A \in \mathcal{F}_\tau$. Then
$$ A \cap \{\sigma = n\} = \bigcup_{k \le n} \big(A \cap \{\tau = k\}\big) \cap \{\sigma = n\} , $$
since $\tau \le \sigma$. Each set $A \cap \{\tau = k\}$ with $k \le n$ is in $\mathcal{F}_k \subseteq \mathcal{F}_n$, so the union is in $\mathcal{F}_n$.

4. For a Borel set $B$, $\{X_\tau \in B\} \cap \{\tau = n\} = \{X_n \in B\} \cap \{\tau = n\} \in \mathcal{F}_n$.
:::

::: lean prop:mart-stopping-rules
:::

## Stopped processes

Stopping a process is a betting strategy: bet $1$ in each round while the game goes on, and $0$ afterwards.

::: proposition prop:mart-stopped (Stopped martingales)
Let $\tau$ be a stopping time and $(X_n)$ adapted, and let $H_k = \mathbf{1}\{\tau \ge k\}$. Then $H$ is predictable, and $X_{\tau \wedge n} = X_0 + (H \cdot X)_n$. So if $(X_n)$ is a martingale, then $(X_{\tau \wedge n})$ is a martingale for $(\mathcal{F}_n)$, and $\mathbb{E}[X_{\tau \wedge n}] = \mathbb{E}[X_0]$ for each $n$. The same holds with submartingales and supermartingales, with the inequalities $\mathbb{E}[X_{\tau \wedge n}] \ge \mathbb{E}[X_0]$ and $\le$.
:::

::: proof
$\{\tau \ge k\} \in \mathcal{F}_{k-1}$, so $H$ is predictable, and $0 \le H_k \le 1$. The sum $\sum_{k=1}^n \mathbf{1}\{\tau \ge k\} (X_k - X_{k-1})$ telescopes to $X_{\tau \wedge n} - X_0$. Now apply @thm:mart-transform. The constant $X_0$ adds a martingale.
:::

::: lean prop:mart-stopped
:::

For the fair walk and $\tau = \min\{n : S_n = 1\}$, the stopped walk $S_{\tau \wedge n}$ is a martingale with the mean $0$. It converges to $S_\tau = 1$ almost surely. Large negative values with small probabilities keep the mean at $0$. The next section gives conditions that prevent this.

::: check chk:mart-stopping
1. Let $\tau$ be a stopping time. Is $\tau + 1$ a stopping time? If $\tau \ge 1$, is $\tau - 1$ one?
2. Is the last time $\max\{n \le 10 : X_n \in B\}$ a stopping time?
3. Show that $\{\tau \le \sigma\} \in \mathcal{F}_\tau$ for stopping times $\tau$ and $\sigma$.
:::
