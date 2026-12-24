---
title: Sums along a path
---

Let $\pi$ be a partition $0 = t_0 < t_1 < \cdots < t_n = t$ of $[0, t]$ with the mesh $\lvert \pi \rvert = \max_k (t_k - t_{k-1})$. For a function or a path $x$ on $[0, t]$ put
$$ Q(x, \pi) = \sum_{k=1}^n (x_{t_k} - x_{t_{k-1}})^2 , \qquad V(x, \pi) = \sum_{k=1}^n \lvert x_{t_k} - x_{t_{k-1}} \rvert . $$ {#eq:qvs-sums}
The first is the sum of the squared increments along $\pi$, the second the sum of the absolute increments. @fig:qvs-partition shows the increments of a Brownian path along a partition.

::: figure fig:qvs-partition {fig=p6-qvs-partition width=0.95}
A Brownian path on $[0, 1]$ and the partition into $8$ equal pieces. The vertical bars are the increments $B_{t_k} - B_{t_{k-1}}$, and the dashed polygon joins the points of the path above the partition. $Q(B, \pi)$ adds the squares of the bars, $V(B, \pi)$ their lengths.
:::

::: example ex:qvs-opening-sums (Sums on one path)
Take one Brownian path on $[0, 1]$ on a grid of $1000$ steps (Go, seed $1$), and the partitions $\pi_n$ into $n$ equal pieces. The increments along $\pi_n$ are independent with the law $N(0, \frac1n)$, so $\mathbb{E}[Q(B, \pi_n)] = 1$, and since the variance of $(\Delta B)^2$ is $2 (\Delta t)^2$, the standard deviation of $Q(B, \pi_n)$ is $\sqrt{2/n}$. Since $\mathbb{E} \lvert \Delta B \rvert = \sqrt{2 \Delta t / \pi}$, the mean of $V(B, \pi_n)$ is $\sqrt{2n/\pi}$.

| $n$ | $Q(B, \pi_n)$ | $\sqrt{2/n}$ | $V(B, \pi_n)$ | $\sqrt{2n/\pi}$ |
| --- | --- | --- | --- | --- |
| $10$ | $0.3410$ | $0.4472$ | $1.5436$ | $2.5231$ |
| $100$ | $0.9444$ | $0.1414$ | $7.7039$ | $7.9788$ |
| $1000$ | $0.9518$ | $0.0447$ | $24.3971$ | $25.2313$ |

The sums of squares settle near $1$, and their spread shrinks like $n^{-1/2}$. The sums of absolute increments grow like $\sqrt n$.
:::

@fig:qvs-sums shows the two sums on one path for all $n$ up to $4096$.

::: figure fig:qvs-sums {fig=p6-qvs-sums width=0.95 panels=2}
One Brownian path on $[0, 1]$, cut into $n$ equal pieces for $n = 1, 2, 4, \ldots, 4096$. (a) The sum of the squared increments against $n$, which settles at $1$. (b) The sum of the absolute increments against $n$, with the dashed curve $\sqrt{2n/\pi}$ of its mean; both axes are logarithmic.
:::

P3 proved that $Q(B, \pi_n) \to t$ in mean square for all partitions of $[0, t]$ with mesh tending to $0$ (@thm:brown-quadratic-variation). P4 proved that $V(B, \pi_n) \to \infty$, so that no Brownian path has finite variation on an interval (@prop:bpth-infinite-variation), and that the Stieltjes integral of a Brownian path against itself does not exist (@ex:bpth-stieltjes). A smooth path behaves the other way. If $f$ has a continuous derivative on $[0, t]$, then $Q(f, \pi_n) \to 0$ (@exr:qvs-smooth-sums), and for an $L$-Lipschitz function $Q(f, \pi) \le L^2 t \lvert \pi \rvert$ (@exr:qvs-lipschitz-lean).

So two questions arise. Which processes have a limit of the sums of squares, and what is the limit? For the continuous local martingales of @sec:qvs-local-martingales the limit exists and is a continuous increasing process $\langle M \rangle$, the bracket (@thm:qvs-bracket). Adding a process of finite variation does not change the limit (@thm:qvs-semimartingale-bracket). For a process with jumps the answer has two parts, and @sec:qvs-poisson shows them on the Poisson process.

::: check chk:qvs-opening
1. For the partition of $[0, 1]$ into $4$ equal pieces, find the mean and the variance of $Q(B, \pi)$.
2. Let $f(s) = s^2$ on $[0, 1]$. Compute $Q(f, \pi_n)$ for the partition into $n$ equal pieces, and show that it tends to $0$.
:::
