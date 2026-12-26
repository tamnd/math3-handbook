---
title: Summary
---

- A process of finite variation is continuous, adapted and of bounded variation on each $[0, t]$ (@def:qvs-finite-variation). One integrates against it path by path, and the paths of $\int H \, dA$ are continuous and of bounded variation (@prop:qvs-stieltjes-pathwise). Continuous adapted processes are progressive in the sense of @def:qvs-progressive, and for a progressive $H$ the integral is again a process of finite variation (@prop:qvs-continuous-progressive).
- A continuous local martingale becomes a martingale when stopped along a localizing sequence (@def:qvs-local-martingale). Bounded local martingales are martingales, and local martingales bounded below are supermartingales (@prop:qvs-supermartingale). A continuous local martingale of finite variation is constant (@thm:qvs-fv-constant).
- $1 / \lvert B_t \rvert$ for a Brownian motion in $\mathbb{R}^3$ started at distance $1$ from $0$ is a strict local martingale, with the mean $2\Phi(1/\sqrt t) - 1$ (@def:qvs-strict, @ex:qvs-inverse-norm).
- Each continuous local martingale $M$ has a unique continuous increasing adapted process $\langle M \rangle$ with $\langle M \rangle_0 = 0$ and $M^2 - \langle M \rangle$ a continuous local martingale. Along partitions with mesh tending to $0$ the sums of squared increments tend to $\langle M \rangle$ in probability, uniformly on compact time sets (@thm:qvs-bracket). For Brownian motion $\langle B \rangle_t = t$. If $\langle M \rangle = 0$ then $M$ is constant (@cor:qvs-bracket-zero).
- The covariation $\langle M, N \rangle$ is the polarization of the bracket, and $MN - \langle M, N \rangle$ is a continuous local martingale (@def:qvs-covariation). The Kunita-Watanabe inequality bounds integrals against $\langle M, N \rangle$ by integrals against $\langle M \rangle$ and $\langle N \rangle$ (@thm:qvs-kunita-watanabe).
- The continuous martingales bounded in $L^2$ with the start $0$ form a Hilbert space $\mathbb{H}^2$ with the norm $(\mathbb{E}[M_\infty^2])^{1/2}$ (@thm:qvs-h2-complete). A continuous local martingale $M$ with $M_0 = 0$ is in $\mathbb{H}^2$ exactly when $\mathbb{E}[\langle M \rangle_\infty] < \infty$, and then $\mathbb{E}[M_\infty^2] = \mathbb{E}[\langle M \rangle_\infty]$ (@prop:qvs-h2-bracket).
- A continuous semimartingale is $X = X_0 + M + A$ with $M$ a continuous local martingale and $A$ of finite variation, both $0$ at $0$ (@def:qvs-semimartingale). The two parts are unique (@prop:qvs-unique-decomposition), and $\langle X \rangle = \langle M \rangle$ is the limit of the sums of squares of $X$ (@thm:qvs-semimartingale-bracket).
- For the compensated Poisson process $M_t = N_t - \lambda t$ both $M_t^2 - \lambda t$ and $M_t^2 - N_t$ are martingales, and the sums of squares tend to $N_t$, not to $\lambda t$ (@prop:qvs-poisson-brackets). With jumps the bracket of the sums and the continuous bracket differ.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $Q(x, \pi)$ | the sum of the squared increments of $x$ along the partition $\pi$ | @sec:qvs-opening |
| $V(x, \pi)$ | the sum of the absolute increments of $x$ along the partition $\pi$ | @sec:qvs-opening |
| $\lvert \pi \rvert$ | the mesh of the partition $\pi$, its longest piece | @sec:qvs-opening |
| $A_t$ | a process of finite variation, and in @sec:qvs-semimartingales the finite variation part of $X$ | @sec:qvs-finite-variation |
| $V_t$ | the variation of the path of $A$ on $[0, t]$ | @sec:qvs-finite-variation |
| $H_s$ | a progressive process, the integrand | @sec:qvs-finite-variation |
| $M_t$ | a continuous local martingale, and in @sec:qvs-poisson the compensated Poisson process | @sec:qvs-local-martingales |
| $M^T$ | the process $M$ stopped at the time $T$, with the value $M_{T \wedge t}$ at the time $t$ | @sec:qvs-local-martingales |
| $T_n$ | the $n$-th time of a localizing sequence | @sec:qvs-local-martingales |
| $\Phi$ | the distribution function of the standard normal law | @sec:qvs-local-martingales |
| $\langle M \rangle_t$ | the quadratic variation process of $M$, its bracket | @sec:qvs-bracket |
| $Q_s(M, \pi)$ | the sum of the squared increments of $M$ along $\pi$, stopped at the time $s$ | @sec:qvs-bracket |
| $\langle M, N \rangle_t$ | the quadratic covariation of $M$ and $N$ | @sec:qvs-covariation |
| $\mathbb{H}^2$ | the space of the continuous martingales with the start $0$ that are bounded in $L^2$ | @sec:qvs-h2 |
| $M_\infty$ | the almost sure limit of $M_t$ as $t \to \infty$ | @sec:qvs-h2 |
| $X_t$ | a continuous semimartingale | @sec:qvs-semimartingales |
| $N_t$ | a second continuous local martingale, and in @sec:qvs-poisson a Poisson process of rate $\lambda$ | @sec:qvs-covariation |
| $\lambda$ | the rate of the Poisson process $N$ | @sec:qvs-poisson |
