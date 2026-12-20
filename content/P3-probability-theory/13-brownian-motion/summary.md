---
title: Summary
---

- The rescaled walk $W_n(t) = S_{\lfloor nt \rfloor}/\sqrt{n}$ has Gaussian finite-dimensional limits with the covariance $\min(s, t)$ (@prop:brown-walk-fdd).
- A Gaussian process has Gaussian vectors at finitely many times, and its mean and covariance fix these laws (@def:brown-gaussian-process). Brownian motion is the Gaussian process with the mean $0$, the covariance $\min(s, t)$ and continuous paths (@def:brown-brownian). Equivalently it has independent increments $B_t - B_s \sim N(0, t - s)$ (@prop:brown-increments).
- Lévy's construction adds midpoints with normal corrections. The series of Schauder functions converges uniformly by a Gaussian tail bound and Borel-Cantelli, and its sum is Brownian motion (@def:brown-schauder, @prop:brown-gaussian-tail, @thm:brown-levy-construction). Its law on $C[0, \infty)$ is the Wiener measure (@def:brown-wiener-measure).
- $\mathbb{E}\sup_{s \le T} B_s^2 \le 4T$ and $B_t/t \to 0$ (@prop:brown-lln). Symmetry, scaling $c^{-1/2} B_{ct}$, shifts and time inversion $t B_{1/t}$ give new Brownian motions (@thm:brown-invariance). Events of $\mathcal{F}_{0+}$ have the probability $0$ or $1$ (@prop:brown-blumenthal).
- The sums of squared increments tend to $t$ (@thm:brown-quadratic-variation). So the paths have unbounded variation on every interval (@prop:brown-unbounded-variation). The paths also have a derivative nowhere (@thm:brown-nowhere-differentiable).
- $B_t$, $B_t^2 - t$ and $e^{\theta B_t - \theta^2 t/2}$ are martingales (@prop:brown-martingales). The exit from $(-a, b)$ is at $-a$ with the probability $b/(a + b)$, and the mean exit time is $ab$ (@prop:brown-exit).
- The reflection principle gives the law of the maximum of a walk, $\mathbb{P}(M_n \ge a) = \mathbb{P}(S_n \ge a) + \mathbb{P}(S_n > a)$ (@thm:brown-walk-reflection). In the limit $\mathbb{P}(\max_{s \le t} B_s \ge a) = 2\,\mathbb{P}(B_t \ge a)$ (@prop:brown-maximum).
- A path on a grid has the exact law at the grid times, by cumulative sums, by Lévy's midpoints or by the bridge law @eq:brown-bridge. The grid maximum misses the true maximum by a bias of the order $n^{-1/2}$.
- The rescaled walks converge in law on $C[0, 1]$ to the Wiener measure (@prop:brown-donsker).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $S_k$, $W_n(t)$ | the simple random walk and its rescaled form | @sec:brown-scaling-walks |
| $B_t$ | a Brownian motion | @sec:brown-definition |
| $N(0, t)$ | the normal law with the mean $0$ and the variance $t$ | @sec:brown-scaling-walks |
| $\mu(t)$ | the mean function of a process | @sec:brown-definition |
| $c(s, t)$ | the covariance function of a process | @sec:brown-definition |
| $D_n$ | the dyadic points $k 2^{-n}$ of level $n$ in $[0, 1]$ | @sec:brown-levy |
| $s_0$, $s_{n,k}$ | the Schauder functions | @sec:brown-levy |
| $Z_0$, $Z_{n,k}$ | the normal coefficients of Lévy's series | @sec:brown-levy |
| $F_n$ | the part of level $n$ of Lévy's series | @sec:brown-levy |
| $\varphi$ | the density of $N(0, 1)$ | @sec:brown-levy |
| $\Phi$ | the distribution function of $N(0, 1)$ | @sec:brown-martingales |
| $C$, $\mathcal{C}$, $\mathbb{W}$ | the continuous paths, their coordinate σ-algebra, and the Wiener measure | @sec:brown-levy |
| $\mathcal{F}_t$ | the σ-algebra of the path up to $t$ | @sec:brown-martingales |
| $\mathcal{F}_{0+}$ | the germ σ-algebra at $0$ | @sec:brown-invariance |
| $M_t$ | the maximum of $B$ on $[0, t]$ | @sec:brown-invariance |
| $M_n$ | the maximum of $S$ up to $n$ | @sec:brown-martingales |
| $Q(f, \pi)$, $\lvert \pi \rvert$ | the sum of squared increments along a partition, and its mesh | @sec:brown-paths |
| $\tau$ | the exit time from an interval | @sec:brown-martingales |
| $\widetilde{W}_n$ | the polygon of the rescaled simple random walk on $[0, 1]$ | @sec:brown-next |
