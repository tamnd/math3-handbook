---
title: Exercises
---

::: exercise exr:itoi-parts {level=1}
Show that $\int_0^t s \, dB_s = t B_t - \int_0^t B_s \, ds$. Use left sums for the integral and the identity $t_{k+1} B(t_{k+1}) - t_k B(t_k) = t_k \Delta_k + B(t_{k+1})(t_{k+1} - t_k)$.
:::

::: exercise exr:itoi-mean-square {level=1}
Show that $\mathbb{E} (\int_0^1 B_s \, dB_s)^2 = 1/2$ in two ways: with the isometry, and with @eq:itoi-bdb and the moments of $B_1$.
:::

::: exercise exr:itoi-elementary-martingale {level=1}
Let $a < b$ and let $\xi$ be $\mathcal{F}_a$-measurable with $\mathbb{E} \xi^2 < \infty$. Show that $Y_t = \xi (B_{t \wedge b} - B_{t \wedge a})$ is a martingale with $\mathbb{E} Y_t^2 = \mathbb{E} \xi^2 \, (t \wedge b - t \wedge a)$, although $\xi$ need not be bounded.
:::

::: exercise exr:itoi-stopped-indicator {level=1}
Let $\tau$ be a stopping time with $\tau \le T$ for a constant $T$. Show that $\int_0^T \mathbf{1}_{[0, \tau]}(s) \, dB_s = B_\tau$, and deduce $\mathbb{E} B_\tau = 0$ and $\mathbb{E} B_\tau^2 = \mathbb{E} \tau$.
:::

::: exercise exr:itoi-uniqueness {level=2}
1. Show that $H \cdot M$ is also the only $X \in \mathbb{H}^2$ that satisfies @eq:itoi-riesz, so that this identity alone determines the integral.
2. Show that it is enough to ask @eq:itoi-characterization for all $N$ in a dense subset of $\mathbb{H}^2$.
:::

::: exercise exr:itoi-associativity {level=2}
Prove @eq:itoi-associativity: for $M \in \mathbb{H}^2$, $H \in L^2(M)$ and progressive $K$ with $KH \in L^2(M)$, show that $K \cdot (H \cdot M) = (KH) \cdot M$.
:::

::: exercise exr:itoi-cube {level=2}
Show with left sums that $\int_0^t B_s^2 \, dB_s \ne B_t^3/3$, and find the difference. Use $b^3 - a^3 = 3a^2(b - a) + 3a(b - a)^2 + (b - a)^3$.
:::

::: exercise exr:itoi-exp-variance {level=2}
Find the law of $\int_0^1 e^s \, dB_s$, and give its variance to four places.
:::

::: exercise exr:itoi-sign {level=2}
Show that $\mathbb{E} (\int_0^t \operatorname{sgn}(B_s) \, dB_s)^2 = t$. Why is $\operatorname{sgn}(B)$ in $L^2(B^t)$, although it is not continuous?
:::

::: exercise exr:itoi-strat-bb {level=2}
Derive $\int_0^t B_s \circ dB_s = B_t^2/2$ from @def:itoi-stratonovich and @eq:itoi-bdb, and compute $\int_0^t B_s^2 \circ dB_s$ with @exr:itoi-cube.
:::

::: exercise exr:itoi-ou-covariance {level=2}
Derive @eq:itoi-ou-covariance from @eq:itoi-wiener-covariance. Then show that $\operatorname{Cov}(X_s, X_t) \to e^{-|t - s|}/2$ as $s, t \to \infty$ with $t - s$ fixed.
:::

::: exercise exr:itoi-stopping-elementary {level=2}
Prove $(H \cdot M)^\tau = H \cdot M^\tau$ for an elementary $H$ directly from @eq:itoi-elementary-integral.
:::

::: exercise exr:itoi-dyadic-as {level=3}
Let $L_n$ be the left sum of $\int_0^1 B \, dB$ over the dyadic partition with $2^n$ intervals. Show that $L_n \to (B_1^2 - 1)/2$ almost surely, with Chebyshev's inequality and the Borel-Cantelli lemma.
:::

::: exercise exr:itoi-lambda-point {level=3}
Let $0 \le \lambda \le 1$, and let $S_n = \sum_k B(t_k + \lambda (t_{k+1} - t_k)) \Delta_k$. Show that $S_n \to (B_t^2 - t)/2 + \lambda t$ in $L^2$ as the mesh tends to $0$.
:::

::: exercise exr:itoi-random-interval {level=3}
Let $\sigma \le \tau \le T$ be stopping times, with a constant $T$. Show that $\int_0^T \mathbf{1}_{(\sigma, \tau]}(s) \, dB_s = B_\tau - B_\sigma$, and that $\mathbb{E}(B_\tau - B_\sigma)^2 = \mathbb{E}(\tau - \sigma)$.
:::

::: exercise exr:itoi-finite-variation-needed {level=4}
Let $g$ be a continuous function on $[0, 1]$, and let $\pi_n$ be the dyadic partitions $t_k = k 2^{-n}$. Suppose that $T_n f = \sum_k f(t_k)(g(t_{k+1}) - g(t_k))$ converges for every continuous $f$. Show that $g$ has finite variation. So the Stieltjes approach cannot integrate all continuous $f$ against a Brownian path.
:::

::: exercise exr:itoi-three-sums-mc {level=2 compute=true}
Sample $1000$ paths on $[0, 1]$, and compute the three sums of Section 2.1 for $n = 10$, $100$ and $1000$. Give the means and standard deviations of $L_n$, $M_n$ and $R_n$, and compare with the exact values $\operatorname{Var} L_n = (n - 1)/(2n)$, $\operatorname{Var} M_n = (2n + 1)/(4n)$ and $\operatorname{Var} R_n = (n + 3)/(2n)$ on $[0, 1]$.
:::

::: exercise exr:itoi-discrete-ito {level=2 lean=true}
For a sequence $B_0, B_1, \dots$ of reals, prove in Lean with Mathlib the discrete Itô formula
$$ \sum_{k < n} B_k (B_{k+1} - B_k) = \frac{B_n^2 - B_0^2}{2} - \sum_{k < n} \frac{(B_{k+1} - B_k)^2}{2} . $$
:::

## Talk about it

- In finance, a stake must be chosen before the price moves. Which of the three sums of Section 2.1 models a trading gain, and why?
- A physicist models a noisy circuit with smooth noise and then lets the noise become white. Which integral should the limit equation use, by @thm:itoi-wong-zakai?
- Project: with the exact sampler of `examples/P6/itointegral`, estimate $\mathbb{E} \int_0^1 X_s^2 \, ds$ for the Ornstein-Uhlenbeck process from $1$, and compare with the integral of the mean and variance of @ex:itoi-ou.
