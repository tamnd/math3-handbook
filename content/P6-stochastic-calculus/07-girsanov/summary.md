---
title: Summary
---

- A drift is a change of weights on the paths: $B_t - t/2$ reaches $1$ with probability $e^{-1} = 0.3679$, which is the mean of the weight $e^{-1/2 - T_1/8}$ of the passage time $T_1$ of $B$ (@eq:girs-opening). The weights estimate it from $10000$ passage times with the standard error $0.0022$, against $0.0048$ for plain paths (@ex:girs-opening-weights).
- For $\mathbb{Q} \ll \mathbb{P}$ the density process $Z_t = \mathbb{E}[d\mathbb{Q}/d\mathbb{P} \mid \mathcal{F}_t]$ is a uniformly integrable martingale (@def:girs-density-process), conditional means under $\mathbb{Q}$ follow the formula of Bayes (@prop:girs-bayes), and a continuous positive density process is $\mathcal{E}(L)$ with $L = \int dZ/Z$ (@prop:girs-exponential-form).
- Girsanov's theorem: under $\mathbb{Q} = \mathcal{E}(L)_T \cdot \mathbb{P}$ each continuous local martingale $M$ becomes $M - \langle M, L \rangle^T$ plus a $\mathbb{Q}$-local martingale, with the same brackets (@thm:girs-girsanov). So $B - \int \theta \, ds$ is a $\mathbb{Q}$-Brownian motion (@cor:girs-brownian).
- Novikov's criterion: $\mathbb{E} \exp(\frac12 \langle L \rangle_T) < \infty$ makes $\mathcal{E}(L)^T$ a uniformly integrable martingale (@thm:girs-novikov). Without it the mean can fall: $1/\lvert B \rvert$ in $\mathbb{R}^3$ is a stochastic exponential with mean $0.6827$ at $t = 1$ (@ex:girs-strict).
- The Cameron-Martin theorem: for $h$ in the Cameron-Martin space $H$, the law of $B + h$ has the density $\exp(I_h - \frac12 \lVert h \rVert_H^2)$ with respect to Wiener measure (@thm:girs-cameron-martin). A change of measure to the Ornstein-Uhlenbeck process gives $\mathbb{E} \exp(-\frac12 \int_0^1 B_s^2 \, ds) = (\cosh 1)^{-1/2} = 0.8050$ (@prop:girs-quadratic-functional).
- For a bounded Borel drift, $dX = b(X) \, dt + dB$ has a weak solution, unique in law, whose law on $[0, n]$ has an explicit density with respect to Brownian motion (@thm:girs-weak-existence).
- With the drift $\mu$, the passage time of $a$ has the density $a (2 \pi t^3)^{-1/2} e^{-(a - \mu t)^2/(2t)}$, the inverse Gaussian law for $\mu > 0$ (@prop:girs-inverse-gaussian). For $\mu < 0$ the level is reached with probability $e^{-2 \lvert \mu \rvert a}$ (@prop:girs-negative-drift).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathbb{Q}$ | a second probability measure on the same space, often equivalent to $\mathbb{P}$ | @sec:girs-density |
| $Z_t$ | the density process $\mathbb{E}[d\mathbb{Q}/d\mathbb{P} \mid \mathcal{F}_t]$ | @sec:girs-density |
| $\theta$ | the drift that Girsanov's theorem removes | @sec:girs-girsanov |
| $H$ | the Cameron-Martin space of absolutely continuous $h$ with $h(0) = 0$ and $h'$ in $L^2[0, 1]$ | @sec:girs-cameron-martin |
| $\mathbb{W}_h$ | the law of $B + h$ on $C[0, 1]$ for a function $h$ of the Cameron-Martin space | @sec:girs-cameron-martin |
| $I_h$ | the Wiener integral $\int_0^1 h'(s) \, dB_s$ as a Borel function of the path | @sec:girs-cameron-martin |
