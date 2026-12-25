---
title: Excursions
---

A recurrent chain that starts at $x$ comes back to $x$ again and again. The returns cut the path into pieces, and each piece starts at $x$ and ends one step before the next visit to $x$. By the strong Markov property each piece forgets the pieces before it. So the pieces are independent and have the same law, and the limit theorems for sums of independent variables apply to them. This is the tool of the chapter. Chapter 7 uses it again for renewal processes.

::: definition def:cmc-excursion (Excursion of a chain)
Let $x$ be a recurrent state of a chain on $S$, and let $0 = \tau_x^{(0)} < \tau_x^{(1)} < \cdots$ be the times of the visits to $x$ under $\mathbb{P}_x$ (@def:cmc-return-time). For $k \ge 1$ the $k$-th **excursion of a chain** from $x$ is the finite sequence
$$ E_k = \big(X_{\tau_x^{(k-1)}}, X_{\tau_x^{(k-1)} + 1}, \ldots, X_{\tau_x^{(k)} - 1}\big) , $$ {#eq:cmc-excursion}
and $L_k = \tau_x^{(k)} - \tau_x^{(k-1)}$ is its length.
:::

::: lean def:cmc-excursion
:::

Each excursion starts at $x$ and does not visit $x$ again. It takes its values in the set $W$ of the finite sequences of states, which is countable. So each $E_k$ is a random element of a countable set, and its law is a list of probabilities. Since $x$ is recurrent, all the times $\tau_x^{(k)}$ are finite with probability $1$ (@prop:markov-returns-geometric), so all the excursions are defined. @fig:cmc-excursions cuts a path of the reflected walk into its excursions from $0$.

::: figure fig:cmc-excursions {fig=p4-cmc-excursions width=1.0 panels=2}
The reflected walk with $p = 0.4$ from $0$, from numpy seed $3$. (a) The first $120$ steps, with the excursions from $0$ shaded in turn. An excursion of length $1$ is a step from $0$ to $0$. (b) The frequencies of the lengths of the first $20\,000$ excursions of one path (bars), against the law of the length (dots). The two differ by at most $0.01$.
:::

::: proposition prop:cmc-excursions-iid (Excursions are i.i.d.) {lean="none: the proof needs the strong Markov property for chains, which Mathlib does not have"}
Let $x$ be a recurrent state. Under $\mathbb{P}_x$ the excursions $E_1, E_2, \ldots$ from $x$ are independent, and they all have the law of $E_1$. In particular the lengths $L_1, L_2, \ldots$ are i.i.d. with the law of $\tau_x^+$.
:::

::: proof
Write $T_k = \tau_x^{(k)}$. Each $T_k$ is a stopping time, since $\{T_k = n\}$ is decided by the number of visits to $x$ among $X_1, \ldots, X_n$. Fix $k \ge 1$ and finite sequences $w_1, \ldots, w_{k+1}$ in $W$. The excursions $E_1, \ldots, E_k$ are functions of $X_0, \ldots, X_{T_k}$, so the event $A = \{E_1 = w_1, \ldots, E_k = w_k\}$ lies in $\mathcal{F}_{T_k}$. The excursion $E_{k+1}$ is the first excursion of the path $X \circ \theta_{T_k}$, that is $E_{k+1} = E_1 \circ \theta_{T_k}$. On $\{T_k < \infty\}$ we have $X_{T_k} = x$. The strong Markov property (@thm:mkv-strong-markov) with $F = \mathbf{1}_{\{E_1 = w_{k+1}\}}$ gives
$$ \mathbb{P}_x(A \cap \{E_{k+1} = w_{k+1}\}) = \mathbb{P}_x(A) \, \mathbb{P}_x(E_1 = w_{k+1}) , $$
since $T_k < \infty$ almost surely. By induction on $k$,
$$ \mathbb{P}_x(E_1 = w_1, \ldots, E_k = w_k) = \prod_{j=1}^{k} \mathbb{P}_x(E_1 = w_j) $$
for all $k$ and all $w_j$. This is the independence of $E_1, \ldots, E_k$, with the common law of $E_1$. The length $L_k$ is a function of $E_k$, and $L_1 = \tau_x^+$.
:::

::: example ex:cmc-rain-excursions (Excursions from a wet day)
In the rain chain @eq:cmc-rain-chain, an excursion from the wet state has the length $1$ when the next day is wet, with the probability $1 - b$. Otherwise it is one wet day followed by a dry spell, whose length is geometric with the mean $1/a$. So
$$ m_{\text{wet}} = \mathbb{E}_{\text{wet}}[\tau_{\text{wet}}^+] = (1 - b) + b \Big(1 + \frac1a\Big) = 1 + \frac{b}{a} = \frac{1343}{269} \approx 4.993 . $$
This is $1/\pi(1)$, by @eq:cmc-rain-wet. The record has $506$ pairs of successive wet days in the same winter. The gap is $1$ day in $265$ of them, a fraction of $0.524$ against $1 - b = 0.5$. The mean gap is $4.42$ days. As with the dry spells of @ex:cmc-rain-spells, the gaps that cross the end of a winter are lost, and they are the long ones.
:::

For the reflected walk @eq:cmc-reflected-walk an excursion from $0$ has the length $1$ when the walk stays at $0$, with the probability $1 - p$. Otherwise it steps to $1$, and its length is $1$ plus the time the walk needs to come down from $1$ to $0$. For $p < \frac12$ this time has the mean $1/(1 - 2p)$, by Wald's identity (@thm:mart-wald) applied to the walk on $\mathbb{Z}$ with the steps $\pm 1$. Wald's identity needs a finite mean of this time, and @exr:cmc-descent proves it. So
$$ m_0 = (1 - p) + p \Big(1 + \frac{1}{1 - 2p}\Big) = \frac{1 - p}{1 - 2p} , $$ {#eq:cmc-reflected-m0}
which is $3$ for $p = 0.4$.

::: pitfall pit:cmc-first-excursion (The first piece of a path from another state)
Let the chain be irreducible and recurrent. Under $\mathbb{P}_\mu$ with $\mu \ne \delta_x$, the path before the first visit to $x$ is not an excursion from $x$, and its law differs from the law of $E_1$. The pieces after that visit are i.i.d. excursions from $x$, by the strong Markov property at $\tau_x$, and they are independent of the first piece. Limit theorems for the pieces must treat the first one apart. In the proof of @thm:cmc-ergodic its length is finite, so it does not change any limit of an average.
:::

The first use of @prop:cmc-excursions-iid counts the visits. Let $V_x(n) = \sum_{k=0}^{n-1} \mathbf{1}_{\{X_k = x\}}$ be the number of visits to $x$ before the time $n$. Under $\mathbb{P}_x$ the times $\tau_x^{(k)} = L_1 + \cdots + L_k$ are sums of i.i.d. lengths with the mean $m_x$ in $[1, \infty]$. By the strong law for i.i.d. variables with a finite mean (@prop:slaw-iid-truncation), or by @prop:slaw-infinite-mean when $m_x = \infty$, $\tau_x^{(k)} / k \to m_x$ almost surely. The visits before the time $n$ are those at the times $\tau_x^{(k)} < n$, so $\tau_x^{(V_x(n) - 1)} < n \le \tau_x^{(V_x(n))}$. Divide by $V_x(n)$, which tends to infinity, and let $n \to \infty$. Then
$$ \frac{V_x(n)}{n} \to \frac{1}{m_x} \quad \mathbb{P}_x\text{-almost surely} , $$ {#eq:cmc-visit-fraction}
with $1/\infty = 0$. So a recurrent state is visited a positive fraction of the time exactly when its mean return time is finite.

::: check chk:cmc-excursions
1. For the rain chain, find the law of the length of an excursion from the dry state, and check that its mean is $1/\pi(0) = 1343/1074$.
2. Is the sequence of the lengths of the dry spells of the rain chain i.i.d.? Which excursions are they part of?
3. Why does the proof of @prop:cmc-excursions-iid need $x$ to be recurrent?
:::
