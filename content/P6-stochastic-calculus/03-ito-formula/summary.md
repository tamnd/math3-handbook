---
title: Summary
---

- The chain rule fails along a Brownian path: for $f \in C^2$, $f(B_t) = f(B_0) + \int_0^t f'(B_s) \, dB_s + \frac12 \int_0^t f''(B_s) \, ds$, because the squared increments add up to the elapsed time (@eq:itof-one, @ex:itof-exp).
- The Itô product rule: $X_t Y_t = X_0 Y_0 + \int_0^t X \, dY + \int_0^t Y \, dX + \langle X, Y \rangle_t$ for continuous semimartingales (@thm:itof-product).
- Itô's formula: for continuous semimartingales $X = (X^1, \dots, X^d)$ with values in an open set $U$ and $f \in C^2(U)$, $f(X_t) = f(X_0) + \sum_i \int_0^t \partial_i f(X) \, dX^i + \frac12 \sum_{i, j} \int_0^t \partial_{ij} f(X) \, d\langle X^i, X^j \rangle$ (@thm:itof-ito). The proof takes polynomials by the product rule, then approximates $f$ with its derivatives by polynomials (@lem:itof-approx). For Brownian motion in $\mathbb{R}^d$ the table is $dB^i \, dB^j = \delta_{ij} \, dt$ (@eq:itof-brownian).
- For $f \in C^{1,2}$ the formula gains the term $\int_0^t \partial_t f(s, X_s) \, ds$ (@cor:itof-time). The process $f(t, B_t)$ is a continuous local martingale if and only if $\partial_t f + \frac12 \Delta f = 0$ (@prop:itof-heat), and $h(B)$ is one for harmonic $h$ (@prop:itof-harmonic). The space-time polynomials $B_t$, $B_t^2 - t$, $B_t^3 - 3t B_t$ and $B_t^4 - 6t B_t^2 + 3t^2$ are martingales (@ex:itof-space-time).
- The stochastic exponential $\mathcal{E}(X) = \exp(X - X_0 - \frac12 \langle X \rangle)$ is the one solution of $Z = 1 + \int Z \, dX$. For a continuous local martingale it is a positive local martingale and a supermartingale, and a martingale exactly when its mean stays $1$ (@thm:itof-exponential). $\mathcal{E}(\theta B)$ is a martingale (@prop:itof-exp-bm), although its median at $t = 4$ is $e^{-2} = 0.1353$ for $\theta = 1$.
- Points are polar for Brownian motion in $\mathbb{R}^d$, $d \ge 2$, and the annulus formula gives the exit sphere (@prop:itof-polar); from distance $1$ in $\mathbb{R}^3$ the sphere of radius $1/2$ comes before the sphere of radius $4$ with probability $3/7 = 0.4286$ (@ex:itof-annulus).
- The Bessel process $R = \lvert B \rvert$ solves $dR = dW + \frac{d - 1}{2R} \, dt$, and the squared Bessel process $Z = R^2$ solves $dZ = 2 \sqrt Z \, dW + d \, dt$ (@def:itof-bessel). The inverse distance $1/\lvert B \rvert$ in $\mathbb{R}^3$ is a strict local martingale (@prop:itof-inverse-strict).
- Means follow from Itô's formula by a recursion in time: $\mathbb{E} B_t^{2k} = (2k - 1)!! \, t^k$, so $\mathbb{E} B_t^4 = 3t^2$ and $\mathbb{E} B_t^6 = 15 t^3$, $\mathbb{E} e^{\theta B_t} = e^{\theta^2 t/2}$, and $\mathbb{E} (\int_0^1 B \, dB)^2 = 1/2$ (@prop:itof-moments, @eq:itof-moment-recursion). With $200000$ draws, $\mathbb{E} e^{B_1} = 1.6487$ is estimated as $1.6456$ (@ex:itof-sample-moments).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $C^{1,2}$ | the functions $f(t, x)$ with one continuous derivative in $t$ and two in $x$ | @sec:itof-time |
| $\mathcal{E}(X)$ | the stochastic exponential $\exp(X - X_0 - \frac12 \langle X \rangle)$ of a continuous semimartingale $X$ | @sec:itof-exponential |
| $R_t$ | the Bessel process $\lvert B_t \rvert$ of a Brownian motion $B$ in $\mathbb{R}^d$ | @sec:itof-bessel |
