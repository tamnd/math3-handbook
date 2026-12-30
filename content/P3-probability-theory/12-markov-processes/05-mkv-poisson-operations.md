---
title: Thinning, superposition and the inspection paradox
---

Customers arrive at the rate $\lambda = 5$, and each one buys with the probability $0.3$, by an independent coin. Do the buyers form a Poisson process, and do they tell us anything about the others? The Go function `ThinStats` runs this $10^5$ times on $[0, 1]$ with seed $5$. The buyers have the mean count $1.4980$ and the variance $1.4991$, and the others $3.5013$ and $3.5089$. The two counts have the covariance $-0.0081$. So both counts look Poisson, with the means $1.5$ and $3.5$, and the two look independent, although they come from one stream.

::: theorem thm:mkv-thinning (Thinning) {lean="none: the proof needs the law of the increments of the Poisson process, which this library has not proved yet"}
Let $(N_t)$ be a Poisson process of rate $\lambda$ with the arrival times $T_1 < T_2 < \cdots$, and let $\xi_1, \xi_2, \ldots$ be independent coins with $\mathbb{P}(\xi_n = 1) = p$, independent of $(N_t)$. Let $N^1_t$ count the $n$ with $T_n \le t$ and $\xi_n = 1$, and let $N^2_t = N_t - N^1_t$. Then $N^1$ and $N^2$ are independent Poisson processes of the rates $p \lambda$ and $(1 - p) \lambda$.
:::

::: proof
Part 1 of @def:mkv-poisson-process is clear for both processes. Fix $0 = t_0 < t_1 < \cdots < t_k$, and let $\Delta_j = t_j - t_{j-1}$. The increments of $N$ over the $k$ intervals are independent with the laws $\operatorname{Poisson}(\lambda \Delta_j)$. Given these counts $n_1, \ldots, n_k$, the coins of the arrivals in the $k$ intervals are disjoint blocks of the sequence $(\xi_n)$. So the numbers of buyers in the intervals are independent with the laws $\operatorname{Bin}(n_j, p)$. With $q = 1 - p$, the probability that the intervals hold $a_j$ arrivals of $N^1$ and $b_j$ arrivals of $N^2$ for each $j$ is
$$ \prod_{j=1}^{k} e^{-\lambda \Delta_j} \frac{(\lambda \Delta_j)^{a_j + b_j}}{(a_j + b_j)!} \binom{a_j + b_j}{a_j} p^{a_j} q^{b_j} = \prod_{j=1}^{k} e^{-p \lambda \Delta_j} \frac{(p \lambda \Delta_j)^{a_j}}{a_j!} \cdot e^{-q \lambda \Delta_j} \frac{(q \lambda \Delta_j)^{b_j}}{b_j!} , $$
since $e^{-\lambda \Delta_j} = e^{-p \lambda \Delta_j} e^{-q \lambda \Delta_j}$. So the $2k$ increments are independent with the laws $\operatorname{Poisson}(p \lambda \Delta_j)$ and $\operatorname{Poisson}(q \lambda \Delta_j)$. This proves parts 2 and 3 for $N^1$ and $N^2$. The finite-dimensional laws of the pair are products, so the two processes are independent.
:::

This is **thinning**. With $m$ colours of the probabilities $p_1, \ldots, p_m$ in place of a coin, the same computation gives $m$ independent Poisson processes of the rates $p_i \lambda$. This is the colouring theorem [@kingman1993, Chapter 5]. The converse operation merges processes.

::: proposition prop:mkv-superposition (Superposition) {lean="none: the proof needs the joint law of the increments of the two processes, which this library has not proved yet"}
Let $N^1$ and $N^2$ be independent Poisson processes of the rates $\lambda_1$ and $\lambda_2$. Then $N = N^1 + N^2$ is a Poisson process of rate $\lambda_1 + \lambda_2$. Its first arrival comes from $N^1$ with the probability $\lambda_1 / (\lambda_1 + \lambda_2)$.
:::

::: proof
Each arrival time of $N^2$ has a density and is independent of $N^1$, so it falls on one of the countably many arrival times of $N^1$ with the probability $0$. So almost surely $N$ rises by jumps of size $1$. For $s < t$, $N_t - N_s$ is the sum of independent counts with the laws $\operatorname{Poisson}(\lambda_1 (t - s))$ and $\operatorname{Poisson}(\lambda_2 (t - s))$. For independent $X \sim \operatorname{Poisson}(a)$ and $Y \sim \operatorname{Poisson}(b)$ the binomial theorem gives
$$ \mathbb{P}(X + Y = k) = \sum_{j=0}^{k} e^{-a} \frac{a^j}{j!} e^{-b} \frac{b^{k-j}}{(k-j)!} = e^{-(a+b)} \frac{(a + b)^k}{k!} . $$
The increments of $N$ over disjoint intervals are functions of disjoint groups of the independent increments of $N^1$ and $N^2$, so they are independent. The first arrivals of $N^1$ and $N^2$ are independent with the laws $\operatorname{Exp}(\lambda_1)$ and $\operatorname{Exp}(\lambda_2)$, and the first one is from $N^1$ with the probability $\int_0^\infty \lambda_1 e^{-\lambda_1 s} e^{-\lambda_2 s} \, ds = \lambda_1 / (\lambda_1 + \lambda_2)$.
:::

@fig:mkv-thinning shows both operations.

::: figure fig:mkv-thinning {fig=p3-mkv-thinning width=1.0 panels=2}
Thinning and superposition on $[0, 4]$, from numpy seed $5$. (a) The arrivals of a process of rate $5$ in the top row, each sent to the middle row with the probability $0.3$ and to the bottom row otherwise. (b) Processes of the rates $1$ and $2$ in the top rows, and their union, a process of rate $3$, in the bottom row.
:::

## The inspection paradox

Buses come as a Poisson process of rate $1$, so the mean gap between buses is $1$. You arrive at the time $t = 10$. What is the mean length of the gap that you fall into? The Go function `Inspection` runs $10^5$ processes with seed $6$. The mean first gap is $1.0004$, but the mean gap that covers the time $10$ is $2.0028$. A long gap is more likely to cover a fixed time than a short one, so the gap you see is biased toward long ones.

::: proposition prop:mkv-inspection (The inspection paradox) {lean="none: the proof needs the joint law of the arrival times around a fixed time, which this library has not proved yet"}
Let $(N_t)$ be a Poisson process of rate $\lambda$, fix $t > 0$, and let $L_t = T_{N_t + 1} - T_{N_t}$ be the length of the gap that covers $t$. Then $L_t = A_t + R_t$, with $A_t = t - T_{N_t}$ and $R_t = T_{N_t + 1} - t$, and

1. $R_t \sim \operatorname{Exp}(\lambda)$ is independent of $A_t$, and $A_t$ has the law of $\min(E, t)$ for $E \sim \operatorname{Exp}(\lambda)$;
2. $\mathbb{E}[L_t] = (2 - e^{-\lambda t}) / \lambda$;
3. on $[0, t]$ the law of $L_t$ has the density $\lambda^2 x e^{-\lambda x}$ of the sum of two independent variables with the law $\operatorname{Exp}(\lambda)$.
:::

::: proof
The time $R_t$ is the first arrival of the shifted process $N_{t+u} - N_t$. By @thm:mkv-poisson-increments it has the law $\operatorname{Exp}(\lambda)$ and is independent of $\mathcal{F}_t$, and $A_t$ is measurable for $\mathcal{F}_t$. For $0 \le a < t$, $A_t > a$ means that there is no arrival in $(t - a, t]$, so $\mathbb{P}(A_t > a) = e^{-\lambda a}$, while $A_t \le t$ always. This is the law of $\min(E, t)$, and part 1 is proved. Part 2 follows from $\mathbb{E}[\min(E, t)] = \int_0^t e^{-\lambda a} \, da = (1 - e^{-\lambda t}) / \lambda$. For part 3, take $E$ independent of $R_t$. For $x \le t$ the event $\{\min(E, t) + R_t \le x\}$ forces $E < t$, so it equals $\{E + R_t \le x\}$ up to a null set. So $L_t$ and $E + R_t$ have the same distribution function on $[0, t]$, and the convolution of two exponential densities is $\lambda^2 x e^{-\lambda x}$, the density of $\operatorname{Gamma}(2, \lambda)$ (P1, @def:gamma-law).
:::

For $\lambda = 1$ and $t = 10$, part 2 gives $2 - e^{-10} = 1.99995$, against the simulated $2.0028$. @fig:mkv-inspection shows the gap and its law.

::: figure fig:mkv-inspection {fig=p3-mkv-inspection width=1.0 panels=2}
The inspection paradox for a process of rate $1$. (a) The arrivals of one process on $[0, 20]$, from numpy seed $15$, with the gap that covers $t = 10$ marked. (b) The length of the covering gap in $100\,000$ runs, from numpy seed $6$, with bins of width $0.25$, against the density $x e^{-x}$. The dashed density $e^{-x}$ is the law of a typical gap.
:::

::: check chk:mkv-poisson-operations
1. Calls come at the rate $4$ per hour, and each one is long with the probability $\frac14$. Find the probability of no long call in two hours.
2. In @prop:mkv-superposition, given $N_1 = 5$, what is the law of $N^1_1$?
3. For $x > t$, show that $\mathbb{P}(L_t > x) = (1 + \lambda t) e^{-\lambda x}$. Why is this less than the tail $(1 + \lambda x) e^{-\lambda x}$ of the density in part 3 of @prop:mkv-inspection?
:::
