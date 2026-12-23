---
title: Modifications
---

Two processes on one probability space can agree in a weak sense, at each fixed time, or in a strong sense, along the whole path.

::: definition def:bmc-modification (Modification)
Let $X = (X_t)_{t \in T}$ and $Y = (Y_t)_{t \in T}$ be processes on one probability space with values in the same space. If $\mathbb{P}(X_t = Y_t) = 1$ for each $t \in T$, then $Y$ is a **modification of a process** $X$, also called a version of it.
:::

::: lean def:bmc-modification
:::

::: definition def:bmc-indistinguishable (Indistinguishable processes)
The processes $X$ and $Y$ are **indistinguishable** if there is an event $\Omega_0$ with $\mathbb{P}(\Omega_0) = 1$ such that $X_t(\omega) = Y_t(\omega)$ for all $\omega \in \Omega_0$ and all $t \in T$.
:::

::: lean def:bmc-indistinguishable
:::

In the first definition the null set $\{X_t \ne Y_t\}$ may depend on $t$. In the second, one null set serves for all times. We ask for an event $\Omega_0$, since the set $\{X_t = Y_t \text{ for all } t\}$ need not be an event when $T$ is uncountable.

Indistinguishable processes are modifications of each other. A modification has the same finite-dimensional laws as the process: for $t_1, \ldots, t_m$ the vectors $(X_{t_i})$ and $(Y_{t_i})$ agree outside a union of $m$ null sets.

::: example ex:bmc-jump (A modification with a jump)
Let $B$ be a Brownian motion with every path continuous, let $U$ be uniform on $[0, 1]$ and independent of $B$, and put $B'_t = B_t + \mathbf{1}_{\{t = U\}}$. For each $t$, $\mathbb{P}(B'_t \ne B_t) = \mathbb{P}(U = t) = 0$, so $B'$ is a modification of $B$. But each path of $B'$ differs from the path of $B$ at one time $U(\omega)$. So $\{B'_t = B_t \text{ for all } t\}$ is empty, and the two are not indistinguishable. @fig:bmc-modification shows one pair of paths.
:::

::: figure fig:bmc-modification {fig=p4-bmc-modification width=1.0 panels=2}
A simulated Brownian path $B$ in (a) and its modification $B'$ in (b), from numpy seed $3$. The path of $B'$ has the value $B_U + 1$ at the random time $U$, here $U = 0.832$, and it agrees with $B$ at all other times.
:::

A grid of fixed times misses the jump with probability $1$. The jump is visible to one who looks at all times, and continuity in the time variable excludes it.

::: proposition prop:bmc-indistinguishable (Regular modifications are indistinguishable)
Let $X$ and $Y$ be real processes on $[0, \infty)$, and let $Y$ be a modification of $X$. If almost every path of $X$ and almost every path of $Y$ is right-continuous, then $X$ and $Y$ are indistinguishable.
:::

::: proof
Let $\Omega_0$ be an event of probability $1$ on which three things hold: the path of $X$ is right-continuous, the path of $Y$ is right-continuous, and $X_q = Y_q$ for all rational $q \ge 0$. The last condition is a countable intersection of events of probability $1$, so such an event exists. Let $\omega \in \Omega_0$ and $t \ge 0$. Choose rational $q_n > t$ with $q_n \to t$. Then
$$ X_t(\omega) = \lim_n X_{q_n}(\omega) = \lim_n Y_{q_n}(\omega) = Y_t(\omega) . $$
:::

::: lean prop:bmc-indistinguishable
:::

The same proof works on $[0, 1]^d$ for processes with continuous paths, since the rational points are dense. So a process has at most one continuous modification, up to indistinguishability. It remains to find one.

Right-continuity of both processes is needed on the same side. The Poisson process $N$ and its left limits $N_{t-}$ are modifications of each other, one right-continuous and the other left-continuous, and @exr:bmc-left-limits shows that they are not indistinguishable.

::: check chk:bmc-modifications
1. Let $T$ be countable. Show that a modification of $X$ is indistinguishable from $X$.
2. Let $Z \sim N(0, 1)$, $X_t = tZ$ and $Y_t = -tZ$. Do $X$ and $Y$ have the same finite-dimensional laws? Is $Y$ a modification of $X$?
3. In @ex:bmc-jump, let $U$ take the values $\frac13$ and $\frac23$ with probability $\frac12$ each. Is $B'$ still a modification of $B$?
:::
