---
title: Hitting times and returns
---

Throughout the chapter $S$ is a countable set and $P$ is a transition matrix on $S$. P3 built the canonical chain on the space $S^{\mathbb{N}}$ of paths, with the coordinates $X_n$, the laws $\mathbb{P}_x$ of the chain from $x$, and the shifts $\theta_n$ (@def:mkv-canonical). Its existence is the theorem of Ionescu Tulcea (@thm:mkv-ionescu-tulcea). @thm:kext-ionescu-tulcea proves it again for Polish state spaces, and a countable set with the discrete topology is one. For a law $\mu$ on $S$ we write $\mathbb{P}_\mu = \sum_x \mu(x) \, \mathbb{P}_x$, and $\mathcal{F}_n$ is the $\sigma$-algebra of $X_0, \ldots, X_n$.

## Hitting and return times

P1 used the hitting time $H_A$ of a set and the return time $T_i$ of a state, for chains given by their transition probabilities (@def:hitting-probability). On the canonical chain these times are stopping times, and the strong Markov property applies to them. We use the letter $\tau$ for them.

::: definition def:cmc-hitting-time (Hitting time)
Let $A \subseteq S$. The **hitting time** of $A$ is
$$ \tau_A = \inf\{n \ge 0 : X_n \in A\} , $$
with $\inf \emptyset = \infty$. We write $\tau_x = \tau_{\{x\}}$.
:::

::: lean def:cmc-hitting-time
:::

The time $\tau_A$ is a stopping time (@def:mart-stopping-time), since $\{\tau_A \le n\} = \bigcup_{k \le n} \{X_k \in A\}$ lies in $\mathcal{F}_n$. The hitting probability of P1 is $h_x = \mathbb{P}_x(\tau_A < \infty)$.

::: definition def:cmc-return-time (Return times)
Let $x \in S$. The **first return time** to $x$ is
$$ \tau_x^+ = \inf\{n \ge 1 : X_n = x\} , $$
and $m_x = \mathbb{E}_x[\tau_x^+]$, a number in $[1, \infty]$, is the mean return time to $x$. Let $\tau_x^{(0)} = 0$ and $\tau_x^{(k)} = \inf\{n > \tau_x^{(k-1)} : X_n = x\}$ for $k \ge 1$.
:::

::: lean def:cmc-return-time
:::

The only difference between $\tau_x$ and $\tau_x^+$ is the time $0$. Under $\mathbb{P}_x$ we have $\tau_x = 0$, while $\tau_x^+ = 1 + \tau_x \circ \theta_1$ is the time of the first visit after the start. So $\tau_x^{(1)} = \tau_x^+$, and $\tau_x^{(k)}$ is the time of the $k$-th visit to $x$ after the time $0$. Each $\tau_x^{(k)}$ is a stopping time, and $\tau_x^{(k)} = \tau_x^{(k-1)} + \tau_x^+ \circ \theta_{\tau_x^{(k-1)}}$ on $\{\tau_x^{(k-1)} < \infty\}$. P3 wrote $T_y$ for $\tau_y^+$ and $T_y^{(k)}$ for $\tau_y^{(k)}$.

In this notation a state $x$ is recurrent when $\mathbb{P}_x(\tau_x^+ < \infty) = 1$ (@def:recurrent-state). The strong Markov property (@thm:mkv-strong-markov) says that for a stopping time $T$ and a bounded measurable function $F$ on the paths,
$$ \mathbb{E}_\mu\big[F \circ \theta_T \, \mathbf{1}_{\{T < \infty\}} \,\big|\, \mathcal{F}_T\big] = \mathbb{E}_{X_T}[F] \, \mathbf{1}_{\{T < \infty\}} \quad \text{almost surely} . $$ {#eq:cmc-strong-markov}
With $T = \tau_x^{(k-1)}$ and $F = \mathbf{1}_{\{\tau_x^+ < \infty\}}$ it gives $\mathbb{P}_x(\tau_x^{(k)} < \infty) = \mathbb{P}_x(\tau_x^+ < \infty)^k$. This is @prop:markov-returns-geometric: a recurrent state is visited infinitely often, and a transient state finitely often, with probability $1$.

## Recurrent classes are closed

P1 showed that recurrence is a property of a communicating class (@prop:markov-recurrence-class). On an infinite set we need more: a chain from a recurrent state cannot leave its class, and it hits each state of the class.

::: proposition prop:cmc-recurrent-closed (Recurrent classes are closed) {lean="none: Mathlib has no strong Markov property and no recurrence theory for Markov chains"}
Let $x$ be recurrent, and let $\mathbb{P}_x(\tau_y < \infty) > 0$. Then $\mathbb{P}_y(\tau_x < \infty) = 1$, $\mathbb{P}_x(\tau_y < \infty) = 1$, and $y$ is recurrent. In particular, if $P$ is irreducible and recurrent, then $\mathbb{P}_\mu(\tau_y < \infty) = 1$ for each initial law $\mu$ and each state $y$.
:::

::: proof
The case $y = x$ is clear. Let $y \ne x$. Under $\mathbb{P}_x$ all the times $\tau_x^{(k)}$ are finite almost surely. Suppose that $\mathbb{P}_x(\tau_y < \tau_x^+) = 0$. By @eq:cmc-strong-markov at the times $\tau_x^{(k)}$, each excursion between two visits to $x$ then misses $y$ almost surely, and so does the whole path. This contradicts $\mathbb{P}_x(\tau_y < \infty) > 0$. So $\mathbb{P}_x(\tau_y < \tau_x^+) > 0$.

On the event $\{\tau_y < \tau_x^+\}$, which lies in $\mathcal{F}_{\tau_y}$, the path does not come back to $x$ if the path after $\tau_y$ never hits $x$. By @eq:cmc-strong-markov at $\tau_y$, where $X_{\tau_y} = y$,
$$ 0 = \mathbb{P}_x(\tau_x^+ = \infty) \ge \mathbb{P}_x(\tau_y < \tau_x^+) \, \mathbb{P}_y(\tau_x = \infty) . $$
So $\mathbb{P}_y(\tau_x = \infty) = 0$. Then $x$ and $y$ reach each other, so they lie in the same class, and $y$ is recurrent by @prop:markov-recurrence-class. The first part with $x$ and $y$ in exchanged roles gives $\mathbb{P}_x(\tau_y < \infty) = 1$. If $P$ is irreducible and recurrent, then $\mathbb{P}_x(\tau_y < \infty) = 1$ for all $x$ and $y$, and $\mathbb{P}_\mu(\tau_y < \infty) = \sum_x \mu(x) \mathbb{P}_x(\tau_y < \infty) = 1$.
:::

So a recurrent class $C$ is closed: if $x \in C$ and $P(x, y) > 0$, then $\mathbb{P}_x(\tau_y < \infty) > 0$, and $y \in C$. A chain that enters a recurrent class stays in it and visits each of its states infinitely often. A transient class can be closed too. The walk on $\mathbb{Z}$ that steps up with the probability $p \ne \frac12$ is irreducible, so its one class is closed, but it is transient (@exr:cmc-walk-transient). On a finite set this cannot happen, since a finite closed class is recurrent.

In the rain chain of @sec:cmc-opening both states are recurrent. From a dry day the wait for rain is geometric: $\mathbb{P}_0(\tau_1 > n) = (1 - a)^n$. For the reflected walk the answer depends on $p$. @sec:cmc-positive shows that it is positive recurrent for $p < \frac12$, and @exr:cmc-reflected-walk treats $p \ge \frac12$. The next sections study the times $\tau_x^{(k)}$ of a recurrent state.

::: check chk:cmc-hitting
1. Show that $\tau_x^+$ is a stopping time, and that $\tau_x^+ = 1 + \tau_x \circ \theta_1$.
2. For the rain chain @eq:cmc-rain-chain, find $\mathbb{P}_1(\tau_0 > n)$ and $\mathbb{E}_1[\tau_0]$.
3. A chain on $\{0, 1, 2\}$ has $P(0, 0) = P(0, 1) = \frac12$, $P(1, 2) = 1$ and $P(2, 1) = 1$. Which classes are closed, and which are recurrent?
:::
