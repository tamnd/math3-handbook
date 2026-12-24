---
title: Summary
---

- On a Brownian path the sums with the left end, the midpoint and the right end tend to three different limits, $(B_t^2 - t)/2$, $B_t^2/2$ and $(B_t^2 + t)/2$, because the path has quadratic variation $t$ (@eq:itoi-three-limits, @ex:itoi-three-sums). The left end gives a martingale.
- An elementary process is a step process with bounded $\mathcal{F}_{t_k}$-measurable heights, and its integral is a finite sum (@def:itoi-elementary). For $M \in \mathbb{H}^2$, $\langle H \cdot M \rangle = \int H^2 \, d\langle M \rangle$ and $\mathbb{E} (H \cdot M)_\infty^2 = \mathbb{E} \int H^2 \, d\langle M \rangle$ (@prop:itoi-elementary-isometry).
- Elementary processes are dense in $L^2(M)$ (@lem:itoi-dense). For $H \in L^2(M)$ there is exactly one $H \cdot M \in \mathbb{H}^2$ with the start $0$ and $\langle H \cdot M, N \rangle = \int H \, d\langle M, N \rangle$ for all $N \in \mathbb{H}^2$, by the Riesz-Fréchet theorem (@thm:itoi-integral). The Itô isometry makes $H \mapsto H \cdot M$ an isometry from $L^2(M)$ into $\mathbb{H}^2$ (@cor:itoi-isometry).
- The integral is linear, $K \cdot (H \cdot M) = (KH) \cdot M$, $\langle H \cdot M, K \cdot N \rangle = \int HK \, d\langle M, N \rangle$, and $(H \cdot M)^\tau = H \cdot M^\tau = (H \mathbf{1}_{[0, \tau]}) \cdot M$ (@prop:itoi-stopping, @eq:itoi-associativity).
- Localization extends the integral to locally bounded progressive $H$ and continuous semimartingales $X = X_0 + M + A$, as $H \cdot M + H \cdot A$ (@def:itoi-semimartingale-integral). Dominated convergence holds in probability, uniformly on compact intervals (@thm:itoi-dominated), and left sums of a continuous adapted integrand converge to the integral (@prop:itoi-riemann). So $\int_0^t B \, dB = (B_t^2 - t)/2$, and the mean square error of the left sums is $t^2/(2n)$ (@eq:itoi-bdb, @ex:itoi-bdb).
- For every continuous semimartingale $X$, $X_t^2 = X_0^2 + 2 \int_0^t X_s \, dX_s + \langle X \rangle_t$; for $X = B$ this is $\int_0^t B \, dB = (B_t^2 - t)/2$ (@eq:itoi-square, @eq:itoi-bdb).
- For a deterministic $f \in L^2([0, \infty))$ the Wiener integral $\int f \, dB$ is normal with mean $0$ and variance $\int f^2$ (@prop:itoi-wiener-gaussian). An orthonormal basis gives a series for $B$; the Haar basis gives Lévy's polygons (@eq:itoi-haar-series).
- The Ornstein-Uhlenbeck process $e^{-t} x + \int_0^t e^{-(t - s)} \, dB_s$ is Gaussian with mean $e^{-t} x$ and covariance $e^{-|t - s|}(1 - e^{-2 \min(s, t)})/2$. From $x = 1$ at $t = 1$ the mean is $0.3679$ and the variance is $0.4323$ (@ex:itoi-ou).
- The Stratonovich integral is $\int X \circ dY = \int X \, dY + \frac12 \langle X, Y \rangle$, the limit of the sums with the mean of the two end values (@def:itoi-stratonovich, @prop:itoi-stratonovich-sums). It gives $\int_0^t B \circ dB = B_t^2/2$ (@eq:itoi-stratonovich-bb).
- The Wong-Zakai theorem: equations driven by the polygons of $B$ converge to the equation with the Stratonovich integral (@thm:itoi-wong-zakai).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $(H \cdot X)_t$ | the Itô integral of $H$ against $X$ from $0$ to $t$, also written $\int_0^t H_s \, dX_s$ | @sec:itoi-l2 |
| $L^2(M)$ | the progressive processes $H$ with $\mathbb{E} \int_0^\infty H_s^2 \, d\langle M \rangle_s < \infty$ | @sec:itoi-l2 |
| $X \circ dY$ | the Stratonovich differential of $X$ against $Y$, as in $\int_0^t X_s \circ dY_s$ | @sec:itoi-stratonovich |
