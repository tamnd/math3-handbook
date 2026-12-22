---
title: Summary
---

- For a continuous adapted process, the hitting time of a closed set is a stopping time for $(\mathcal{F}_t)$, and that of an open set is one for $(\mathcal{F}_{t+})$ (@prop:ctm-hitting-times). Each stopping time is the limit from above of stopping times on dyadic grids (@lem:ctm-dyadic).
- Under the usual conditions each martingale has a càdlàg modification (@thm:ctm-cadlag). For right-continuous paths the inequalities of Doob and the convergence theorem hold as in discrete time (@prop:ctm-doob, @prop:ctm-convergence).
- For a right-continuous martingale and bounded stopping times $\sigma \le \tau$, $\mathbb{E}[M_\tau \mid \mathcal{F}_{\sigma+}] = M_\sigma$ almost surely (@thm:ctm-optional-stopping). For $\tau < \infty$ without a bound, uniform integrability of $(M_{\tau \wedge t})$ gives $\mathbb{E}[M_\tau] = \mathbb{E}[M_0]$ (@cor:ctm-unbounded).
- $B_t + \mu t$ with $\mu \ne 0$ leaves $(-b, a)$ at $a$ with the probability $\frac{e^{2 \mu b} - 1}{e^{2 \mu b} - e^{-2 \mu a}}$ (@prop:ctm-wald).
- After an almost surely finite stopping time a Brownian motion starts afresh, independently of $\mathcal{F}_{\tau+}$ (@thm:ctm-strong-markov). So almost surely no zero is isolated (@cor:ctm-zero-set-perfect).
- The path reflected after a stopping time is a Brownian motion (@thm:ctm-reflection). This gives the law of $(M_t, B_t)$ (@cor:ctm-maximum), the passage times (@prop:ctm-first-passage) and the arcsine law of the last zero (@prop:ctm-arcsine-last-zero).
- For $f \in C^2$ with compact support and $\mathbb{E}_x[\tau] < \infty$, Dynkin's formula gives the mean of $f(B_\tau)$ (@thm:ctm-dynkin). Brownian motion visits each open set at arbitrarily large times for $d \le 2$, and tends to infinity for $d \ge 3$, both almost surely (@prop:ctm-recurrence).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{F}_{t+}$ | the intersection of the $\mathcal{F}_s$ with $s > t$ | @sec:ctm-filtrations |
| $\mathcal{F}_\tau$, $\mathcal{F}_{\tau+}$ | the past at a stopping time, for $(\mathcal{F}_t)$ and for $(\mathcal{F}_{t+})$ | @sec:ctm-filtrations |
| $\tau_n$ | the next time after $\tau$ on the grid of mesh $2^{-n}$ | @sec:ctm-filtrations |
| $X_t$, $\mu$ | the motion $B_t + \mu t$ and its drift | @sec:ctm-opening |
| $W$ | the motion after a stopping time | @sec:ctm-strong-markov |
| $\widetilde{B}$ | the path reflected after $\tau$ | @sec:ctm-reflection |
| $M_t$ | a martingale, and in @sec:ctm-reflection the maximum of $B$ on $[0, t]$ | @sec:ctm-filtrations |
| $T_a$ | the first time at the level $a$ | @sec:ctm-reflection |
| $g$ | the last zero before the time $1$ | @sec:ctm-reflection |
| $S_\rho$ | the first time at the distance $\rho$ from $0$ | @sec:ctm-dynkin |
| $\mathbb{P}_x$, $\mathbb{E}_x$ | probability and mean for the start $x$ | @sec:ctm-strong-markov |
