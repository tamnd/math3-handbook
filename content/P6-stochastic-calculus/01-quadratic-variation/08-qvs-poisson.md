---
title: A process with jumps
---

All processes so far had continuous paths. This section looks at one process with jumps, to see which parts of the theory need continuity. In this section only, $N$ is a [[poisson-process|Poisson process]] of rate $\lambda$ (@def:mkv-poisson-process), and $\mathcal{F}_t = \sigma(N_s : s \le t)$. Let $s < t$. By items 2 and 3 of @def:mkv-poisson-process, $N_t - N_s$ is independent of $(N_{s_1}, \ldots, N_{s_k})$ for all $s_1 < \cdots < s_k \le s$, so it is independent of $\mathcal{F}_s$ by @thm:salg-pi-lambda. It has the Poisson law of mean $\lambda (t - s)$, whose variance is also $\lambda (t - s)$. The compensated process is $M_t = N_t - \lambda t$.

::: proposition prop:qvs-poisson-brackets (The two brackets of the compensated Poisson process)
1. $M$ is a martingale, and so is $M_t^2 - \lambda t$.
2. Almost surely, for each $t$ and all partitions $\pi$ of $[0, t]$ with mesh tending to $0$, $Q(M, \pi) \to N_t$.
3. $M_t^2 - N_t$ is a martingale.
:::

::: proof
1. Each $N_t$ has all moments. For $s < t$ the increment $M_t - M_s = (N_t - N_s) - \lambda (t - s)$ is independent of $\mathcal{F}_s$ with mean $0$ and variance $\lambda (t - s)$. So $\mathbb{E}[M_t - M_s \mid \mathcal{F}_s] = 0$, and
$$ \mathbb{E}[M_t^2 - M_s^2 \mid \mathcal{F}_s] = \mathbb{E}[(M_t - M_s)^2 \mid \mathcal{F}_s] + 2 M_s \, \mathbb{E}[M_t - M_s \mid \mathcal{F}_s] = \lambda (t - s) . $$
2. By @def:mkv-poisson-process, almost surely every path has finitely many jumps on each $[0, t]$, all of size $1$, and none at time $0$. Fix such a path and $t$, and let $g > 0$ be the smallest distance between two jump times in $[0, t]$ ($g = t$ if there are fewer than two). Let $\pi$ have mesh less than $g$, with the pieces $(t_{k-1}, t_k]$ of the lengths $h_k$. Each piece holds at most one jump, so $\Delta_k N = N_{t_k} - N_{t_{k-1}}$ is $0$ or $1$, and $(\Delta_k N)^2 = \Delta_k N$. Hence
$$ Q(M, \pi) = \sum_k (\Delta_k N - \lambda h_k)^2 = N_t - 2\lambda \sum_k h_k \, \Delta_k N + \lambda^2 \sum_k h_k^2 . $$
The middle sum is at most $\lvert \pi \rvert N_t$ and the last at most $\lvert \pi \rvert t$, so both tend to $0$.
3. $M_t^2 - N_t = (M_t^2 - \lambda t) - (N_t - \lambda t)$ is a difference of two martingales, by part 1.
:::

Write $[M]_t = N_t$ for the limit of the sums of squares, and $\langle M \rangle_t = \lambda t$ for the continuous increasing process that makes $M^2 - \langle M \rangle$ a martingale. For a continuous local martingale @thm:qvs-bracket says these are one process. With jumps they differ: $[M]$ jumps where $M$ jumps, and $\langle M \rangle$ is continuous. Both $M^2 - [M]$ and $M^2 - \langle M \rangle$ are martingales, and their difference $N_t - \lambda t = M_t$ is a martingale of finite variation that is not constant. So @thm:qvs-fv-constant fails without continuity, and with it the uniqueness in @thm:qvs-bracket. @fig:qvs-poisson shows the two brackets on one path.

::: figure fig:qvs-poisson {fig=p6-qvs-poisson width=0.95}
A path of the compensated Poisson process $M_t = N_t - 2t$ of rate $2$ on $[0, 1]$ (solid), which jumps up by $1$ and falls with slope $2$ between the jumps. The step function $[M]_t = N_t$ (dashed) jumps with $M$, and $\langle M \rangle_t = 2t$ (dotted) is a straight line.
:::

::: example ex:qvs-poisson-rate-two (Rate 2 on the unit interval)
Let $\lambda = 2$ and $t = 1$. Then $\langle M \rangle_1 = 2$, a number, while $[M]_1 = N_1$ is random, with the mean $2$ and the variance $2$. On one path from the Go package (seed $11$, a grid of $100000$ steps) there are $N_1 = 5$ jumps. The sums of squares along the partitions into $n = 10$, $100$, $1000$ and $100000$ equal pieces are $3.4000$, $4.8400$, $4.9840$ and $4.9998$. Each jump falls in its own piece already for $n = 10$, and then the formula of the proof gives exactly $5 - 2 \cdot 2 \cdot 5 / n + 4 / n = 5 - 16 / n$, which is $3.4$, $4.84$ and $4.984$ for $n = 10$, $100$ and $1000$. Over $100000$ paths the values of $N_1$ have the mean $2.0013$ and the variance $1.9937$.
:::

Jumps change more than the bracket. The integral of Chapter 2 against $M$ needs integrands that cannot see a jump before it happens, and Itô's formula of Chapter 3 gets a sum over the jumps. The theory of semimartingales with jumps handles this with predictable processes, and it is longer at every step. The equations driven by a Brownian motion, which are the subject of this volume, need only continuous processes. So from Chapter 2 on all processes are continuous, and $\langle M \rangle$ is the only bracket.

::: check chk:qvs-poisson
1. For the rate $\lambda = 2$, find $\operatorname{Var}(M_1)$ and $\mathbb{E}[N_1^2]$.
2. On a path with $N_1 = 4$, what is the limit of $Q(M, \pi)$ along partitions of $[0, 1]$ with mesh tending to $0$?
:::
