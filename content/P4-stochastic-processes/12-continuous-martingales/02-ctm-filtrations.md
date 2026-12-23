---
title: Filtrations and stopping times
---

P3 Chapter 10 has a filtration $\mathcal{F}_0 \subseteq \mathcal{F}_1 \subseteq \cdots$ and stopping times with integer values. With a real time a new question appears: may we look into the instant after $t$?

Fix a probability space $(\Omega, \mathcal{F}, \mathbb{P})$. A filtration in continuous time is a family $(\mathcal{F}_t)_{t \ge 0}$ of σ-algebras with $\mathcal{F}_s \subseteq \mathcal{F}_t \subseteq \mathcal{F}$ for $s \le t$. A process $X$ is adapted if $X_t$ is $\mathcal{F}_t$-measurable for each $t$.

::: definition def:ctm-right-continuous (Right-continuous filtration)
Put $\mathcal{F}_{t+} = \bigcap_{s > t} \mathcal{F}_s$. The filtration is a **right-continuous filtration** if $\mathcal{F}_{t+} = \mathcal{F}_t$ for all $t \ge 0$.
:::

::: lean def:ctm-right-continuous
:::

The family $(\mathcal{F}_{t+})$ is always right-continuous, since $\bigcap_{s > t} \mathcal{F}_{s+} = \mathcal{F}_{t+}$. The natural filtration $\mathcal{F}_t = \sigma(B_u : u \le t)$ of a Brownian motion is not. On the space of continuous paths take the event that $B$ is above $B_t$ at some time in each interval $(t, t + \varepsilon)$. It is in $\mathcal{F}_{t+}$, but the path up to $t$ does not decide it. Chapter 11 has the details.

::: definition def:ctm-usual-conditions (Usual conditions)
Let $\mathcal{F}$ be complete. The filtration satisfies the **usual conditions** if it is right-continuous and $\mathcal{F}_0$ contains every subset of every event of probability $0$.
:::

::: lean def:ctm-usual-conditions
:::

Each filtration can be enlarged to one with the usual conditions. Complete $\mathcal{F}$, and let $\bar{\mathcal{F}}_t$ be the class of the sets that differ from a set of $\mathcal{F}_{t+}$ by a null set. If $A \in \bar{\mathcal{F}}_{t + 1/n}$ for all $n$, choose $A_n \in \mathcal{F}_{(t + 1/n)+}$ that differs from $A$ by a null set. Then $A$ differs by a null set from $\limsup_n A_n$, which is in $\mathcal{F}_{t+}$. So $\bar{\mathcal{F}}$ is right-continuous.

::: definition def:ctm-stopping-time (Stopping time in continuous time)
A map $\tau \colon \Omega \to [0, \infty]$ is a stopping time for $(\mathcal{F}_t)$ if $\{\tau \le t\} \in \mathcal{F}_t$ for all $t \ge 0$. Its past $\mathcal{F}_\tau$ is the σ-algebra of the $A \in \mathcal{F}$ with $A \cap \{\tau \le t\} \in \mathcal{F}_t$ for all $t \ge 0$. For a stopping time $\tau$ of $(\mathcal{F}_{t+})$, its past in this larger filtration is written $\mathcal{F}_{\tau+}$.
:::

::: lean def:ctm-stopping-time
:::

Each stopping time for $(\mathcal{F}_t)$ is one for $(\mathcal{F}_{t+})$. The larger class has a simple test: $\tau$ is a stopping time for $(\mathcal{F}_{t+})$ if and only if $\{\tau < t\} \in \mathcal{F}_t$ for all $t > 0$. One direction is $\{\tau < t\} = \bigcup_n \{\tau \le t - \frac1n\}$, and the other is $\{\tau \le t\} = \bigcap_{n \ge m} \{\tau < t + \frac1n\}$ for each $m$. In the same way, $A \in \mathcal{F}_{\tau+}$ if and only if $A \cap \{\tau < t\} \in \mathcal{F}_t$ for all $t > 0$. As in discrete time, $\sigma \wedge \tau$ is a stopping time, and $\sigma \le \tau$ implies $\mathcal{F}_\sigma \subseteq \mathcal{F}_\tau$ and $\mathcal{F}_{\sigma+} \subseteq \mathcal{F}_{\tau+}$.

The main examples are the hitting times $T_A = \inf\{t \ge 0 : X_t \in A\}$, with $\inf \emptyset = \infty$. If $X_0 \in A$, then $T_A = 0$.

::: proposition prop:ctm-hitting-times (Hitting times) {lean="none: hitting times of closed sets for continuous paths need a countable approximation argument, which is not in Lean yet"}
Let $X$ be adapted with values in $\mathbb{R}^d$, and let all its paths be continuous.

1. If $A$ is closed, then $T_A$ is a stopping time for $(\mathcal{F}_t)$, and $X_{T_A} \in A$ on $\{T_A < \infty\}$.
2. If $A$ is open, then $T_A$ is a stopping time for $(\mathcal{F}_{t+})$.
:::

::: proof
1. Let $A \ne \emptyset$. The set $\{s : X_s \in A\}$ is closed, so it contains its infimum if it is not empty. Hence $T_A \le t$ if and only if $X_s \in A$ for some $s \le t$. Let $d(x)$ be the distance from $x$ to $A$, which is continuous, and let $Q_t$ consist of $t$ and the rational numbers in $[0, t]$. The continuous function $s \mapsto d(X_s)$ has a minimum on $[0, t]$. So $\{T_A \le t\} = \{\inf_{q \in Q_t} d(X_q) = 0\}$, and this event is in $\mathcal{F}_t$.
2. $T_A < t$ if and only if $X_s \in A$ for some $s < t$. Since $A$ is open and the path is continuous, there is then a rational such $s$. So $\{T_A < t\} = \bigcup_{q < t} \{X_q \in A\} \in \mathcal{F}_t$, with rational $q$.
:::

In part 2 the filtration $(\mathcal{F}_t)$ does not suffice. Let a path reach the level $1$ for the first time at $t$. The first time above $1$ is $t$ if the path goes above $1$ at once, and it is later if the path turns back.

A random time $\tau$ has too many values for the methods of P3. We approximate it from above by times on a dyadic grid (@fig:ctm-dyadic).

::: lemma lem:ctm-dyadic (Approximation from above)
Let $\tau$ be a stopping time for $(\mathcal{F}_{t+})$. Let $\tau_n = 2^{-n} \big( \lfloor 2^n \tau \rfloor + 1 \big)$ on $\{\tau < \infty\}$ and $\tau_n = \infty$ elsewhere. Then $\tau_n$ is a stopping time for $(\mathcal{F}_t)$, and $\tau < \tau_n \le \tau + 2^{-n}$ if $\tau < \infty$. The times $\tau_n$ decrease to $\tau$, and $\bigcap_n \mathcal{F}_{\tau_n} = \mathcal{F}_{\tau+}$.
:::

::: proof
Let $k = \lfloor 2^n t \rfloor$ and $r = k 2^{-n} \le t$. Then $\{\tau_n \le t\} = \{\tau < r\} \in \mathcal{F}_r$. For $A \in \mathcal{F}_{\tau+}$ also $A \cap \{\tau_n \le t\} = A \cap \{\tau < r\} \in \mathcal{F}_r$, so $A \in \mathcal{F}_{\tau_n}$. The bounds are clear, and a finer grid gives a smaller $\tau_n$. If $A$ is in all $\mathcal{F}_{\tau_n}$, then $A \cap \{\tau < t\} = \bigcup_n (A \cap \{\tau_n < t\}) \in \mathcal{F}_t$, so $A \in \mathcal{F}_{\tau+}$.
:::

::: lean lem:ctm-dyadic
:::

::: figure fig:ctm-dyadic {fig=p4-ctm-dyadic width=1.0}
A simulated path from numpy seed $89$, with the first time $\tau$ at the level $\frac12$ and the grid times $\tau_1 > \tau_2 > \tau_3 > \tau_4$ after it. At $\tau_n$ we know that $\tau$ is over. The last grid time before $\tau$ would need knowledge of the future.
:::

If $X$ is adapted, all its paths are right-continuous and $\tau < \infty$, then $X_\tau = \lim_n X_{\tau_n}$. Each $X_{\tau_n}$ is $\mathcal{F}_{\tau_n}$-measurable, so $X_\tau$ is $\mathcal{F}_{\tau+}$-measurable. If $\tau$ is a stopping time for $(\mathcal{F}_t)$, then $X_\tau$ is even $\mathcal{F}_\tau$-measurable. On $\{\tau < t\}$ it is the limit of the $\mathcal{F}_t$-measurable variables $X_{\min(\tau_n, t)}$, and on $\{\tau = t\}$ it is $X_t$.

::: definition def:ctm-martingale (Martingale in continuous time)
An adapted process $(M_t)_{t \ge 0}$ of integrable variables is a **martingale in continuous time** if $\mathbb{E}[M_t \mid \mathcal{F}_s] = M_s$ almost surely for all $s < t$. With $\ge$ in the place of $=$ it is a submartingale, and with $\le$ a supermartingale.
:::

::: lean def:ctm-martingale
:::

For the natural filtration of $B$ the processes $B_t$, $B_t^2 - t$ and $e^{\theta B_t - \theta^2 t/2}$ are martingales by @prop:brown-martingales. If $N_t$ counts the points of a Poisson process of rate $\lambda$ in $[0, t]$, then $N_t - \lambda t$ is a martingale for its natural filtration, since the increments are independent with the mean $0$. Its paths jump.

::: definition def:ctm-cadlag (Càdlàg path)
A function on $[0, \infty)$ is a **càdlàg path** if it is right-continuous at each $t \ge 0$ and has a finite limit from the left at each $t > 0$.
:::

::: lean def:ctm-cadlag
:::

The word abbreviates the French "continue à droite, limite à gauche". The definition of a martingale says nothing about the paths, and this matters.

::: example ex:ctm-bad-version (A martingale with bad paths)
Let $U$ be uniform on $[0, 1]$. Put $M_t = 1$ if $t = U$ and $M_t = 0$ otherwise. For each fixed $t$, $M_t = 0$ almost surely. So $M$ is a martingale for the σ-algebras that contain only the events of probability $0$ and $1$. But $\sup_{t \le 1} M_t = 1$ and $\mathbb{E}[M_1^+] = 0$. No maximal inequality can hold here.
:::

::: check chk:ctm-filtrations
1. Let $\tau$ be a stopping time and $c > 0$. Is $\tau + c$ a stopping time? Is $\max(\tau - c, 0)$?
2. For a Brownian motion $B$ and $A = (0, \infty)$, what is $T_A$ almost surely? Is $B_{T_A} \in A$?
3. Is $\lfloor 2^n \tau \rfloor 2^{-n}$ a stopping time?
:::
