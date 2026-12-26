---
title: "Linear equations"
---

An equation is linear if $b$ and $\sigma$ are affine in $x$. In dimension one, with constants $\alpha$, $\beta$, $\gamma$ and $\delta$, it reads
$$ dX_t = (\alpha X_t + \beta) \, dt + (\gamma X_t + \delta) \, dB_t . $$ {#eq:ssde-linear}
Its coefficients satisfy @eq:ssde-lipschitz, so @thm:ssde-existence gives one solution from each $\xi \in L^2$. It can be written down, by the method of variation of constants. The homogeneous equation $dU = U (\alpha \, dt + \gamma \, dB)$ with $U_0 = 1$ is solved by the stochastic exponential of $\alpha t + \gamma B_t$ (@thm:itof-exponential):
$$ U_t = \exp \Big( \big( \alpha - \tfrac12 \gamma^2 \big) t + \gamma B_t \Big) . $$
For $\delta = 0$, put $X = U V$ with $V_t = \xi + \beta \int_0^t U_s^{-1} \, ds$. The process $V$ has finite variation, so $\langle U, V \rangle = 0$, and the product rule (@thm:itof-product) gives $dX = V \, dU + U \, dV = X (\alpha \, dt + \gamma \, dB) + \beta \, dt$. So for $\delta = 0$ the solution of @eq:ssde-linear is
$$ X_t = U_t \Big( \xi + \beta \int_0^t U_s^{-1} \, ds \Big) . $$ {#eq:ssde-linear-solution}
A noise term $\delta \ne 0$ adds a stochastic integral to $V$ and a correction from the bracket (@exr:ssde-linear-noise). Three cases have names.

::: proposition prop:ssde-gbm (Geometric Brownian motion)
Let $\mu, \sigma \in \mathbb{R}$ and let $S_0 > 0$ be $\mathcal{F}_0$-measurable and in $L^2$. The solution of @eq:ssde-gbm-equation is @eq:ssde-gbm-solution. Given $S_0 = s$, $\log S_t$ is Gaussian with mean $\log s + (\mu - \frac12 \sigma^2) t$ and variance $\sigma^2 t$, and
$$ \mathbb{E} [S_t \mid S_0 = s] = s e^{\mu t} , \qquad \operatorname{Var} [S_t \mid S_0 = s] = s^2 e^{2 \mu t} \big( e^{\sigma^2 t} - 1 \big) . $$
If $\mu < \frac12 \sigma^2$, then $S_t \to 0$ almost surely, and if $\mu > \frac12 \sigma^2$, then $S_t \to \infty$ almost surely.
:::

::: proof
This is @eq:ssde-linear-solution with $\alpha = \mu$, $\gamma = \sigma$ and $\beta = \delta = 0$, and the solution is unique by @thm:ssde-existence. The law of $\log S_t$ is read off from @eq:ssde-gbm-solution, since $B$ is independent of $\mathcal{F}_0$. For a Gaussian $Z$ with mean $m$ and variance $v$, $\mathbb{E} e^{Z} = e^{m + v/2}$ and $\mathbb{E} e^{2Z} = e^{2m + 2v}$, which gives the mean and the variance. Finally $B_t / t \to 0$ almost surely by the law of large numbers for Brownian motion, so $\log S_t = t (\mu - \frac12 \sigma^2 + o(1))$.
:::

The solution of @eq:ssde-gbm-equation is called **geometric Brownian motion**. For $0 < \mu < \frac12 \sigma^2$ its mean tends to $\infty$ while almost every path tends to $0$: the mean is carried by rarer and rarer large paths. Section 5.9 uses the explicit solution to measure the error of numerical schemes.

::: proposition prop:ssde-ou (The Ornstein-Uhlenbeck process)
Let $\theta > 0$ and $\sigma > 0$, and let $\xi \in L^2$ be $\mathcal{F}_0$-measurable. The solution of $dX_t = -\theta X_t \, dt + \sigma \, dB_t$ from $\xi$ is
$$ X_t = e^{-\theta t} \xi + \sigma \int_0^t e^{-\theta (t - s)} \, dB_s . $$ {#eq:ssde-ou}
From $\xi = x$ the law of $X_t$ is Gaussian with the mean $e^{-\theta t} x$ and the variance $\sigma^2 (1 - e^{-2 \theta t}) / (2\theta)$, and it tends to $N(0, \sigma^2/(2\theta))$ as $t \to \infty$. If $\xi$ has the law $N(0, \sigma^2/(2\theta))$ and is independent of $B$, then $X$ is the stationary process of @def:gpr-ou with $\lambda = \theta$ and the variance $\sigma^2/(2\theta)$.
:::

::: proof
By the product rule, $d(e^{\theta t} X_t) = e^{\theta t} (dX_t + \theta X_t \, dt) = \sigma e^{\theta t} \, dB_t$, which gives @eq:ssde-ou, and the solution is unique by @thm:ssde-existence. The integral is a Wiener integral, Gaussian with mean $0$ and variance $\sigma^2 \int_0^t e^{-2\theta(t - s)} \, ds = \sigma^2 (1 - e^{-2 \theta t})/(2\theta)$ by @prop:itoi-wiener-gaussian. For the stationary start, $X$ is Gaussian as a sum of independent Gaussian processes, and for $s \le t$ @eq:itoi-wiener-covariance gives
$$ \operatorname{Cov}(X_s, X_t) = e^{-\theta(s + t)} \frac{\sigma^2}{2\theta} + \sigma^2 e^{-\theta(s + t)} \int_0^s e^{2\theta r} \, dr = \frac{\sigma^2}{2\theta} e^{-\theta (t - s)} . $$
For $\theta = \sigma = 1$ this is @ex:itoi-ou.
:::

::: example ex:ssde-ou-variance (The stationary variance)
For $\theta = \sigma = 1$ the variance from a fixed start is $(1 - e^{-2t})/2$, which is $0.4323$ at $t = 1$ and $0.49999999$ at $t = 10$, so the law forgets the start within a few units of time (@fig:ssde-ou). Since @eq:ssde-ou gives the exact transition $X_{t + h} = e^{-\theta h} X_t + \sigma \sqrt{(1 - e^{-2\theta h})/(2\theta)} \, Z$ with an independent standard normal $Z$, the sampler `OUExact` of `examples/P6/sde` needs no small step. With the step $h = 0.5$ and $20000$ paths from $x = 2$, the sample at $t = 10$ has the mean $-0.0098$ and the variance $0.4986$, against the exact $0.00009$ and $0.5$. From $x = 0$ at $t = 1$ the sample variance is $0.4292$.
:::

::: figure fig:ssde-ou {fig=p6-ssde-ou width=0.95}
The Ornstein-Uhlenbeck process with $\theta = \sigma = 1$. (a) Ten paths from $2$ on $[0, 6]$ (thin), the mean $2 e^{-t}$ (solid), and the mean plus and minus two standard deviations $\sqrt{(1 - e^{-2t})/2}$ (dashed). (b) A histogram of $X_6$ over $20000$ paths and the density of $N(0, \frac12)$.
:::

::: proposition prop:ssde-bridge (The bridge as a solution)
On $[0, 1)$ the equation $dX_t = -X_t/(1 - t) \, dt + dB_t$ from $0$ has one solution,
$$ X_t = (1 - t) \int_0^t \frac{dB_s}{1 - s} . $$ {#eq:ssde-bridge}
Almost surely $X_t \to 0$ as $t \to 1$, and $X$ with $X_1 = 0$ is a Brownian bridge (@def:gpr-bridge).
:::

::: proof
The drift is Lipschitz in $x$ with the constant $1/(1 - T)$ on $[0, T]$ for $T < 1$, so @thm:ssde-existence, applied to the drift $-x/(1 - \min(t, T))$, gives one solution on $[0, T]$ for each $T < 1$. Let $M_t = \int_0^t dB_s/(1 - s)$. By the product rule, $d((1 - t) M_t) = -M_t \, dt + dB_t = -X_t/(1 - t) \, dt + dB_t$, so @eq:ssde-bridge is the solution. @ex:itoi-bridge shows that $X$ is a centered Gaussian process with the covariance $\min(s, t) - st$ on $[0, 1)$.

For the limit, let $I_n = [1 - 2^{-n}, 1 - 2^{-n - 1}]$ and $t_n = 1 - 2^{-n - 1}$. On $I_n$, $\lvert X_t \rvert \le 2^{-n} \sup_{t \le t_n} \lvert M_t \rvert$, and $\mathbb{E} M_{t_n}^2 = \int_0^{t_n} (1 - s)^{-2} \, ds \le 2^{n + 1}$. Doob's inequality (@prop:ctm-doob (1) for the submartingale $M^2$) gives, for $\varepsilon > 0$,
$$ \mathbb{P} \Big( \sup_{t \in I_n} \lvert X_t \rvert \ge \varepsilon \Big) \le \mathbb{P} \Big( \sup_{t \le t_n} M_t^2 \ge \varepsilon^2 4^n \Big) \le \frac{2^{n + 1}}{\varepsilon^2 4^n} = \frac{2^{1 - n}}{\varepsilon^2} . $$
The sum over $n$ is finite, so by the lemma of Borel and Cantelli $\sup_{I_n} \lvert X \rvert < \varepsilon$ for all large $n$, almost surely. Taking $\varepsilon = 1/k$ for all $k$ gives $X_t \to 0$. With $X_1 = 0$ the paths are continuous on $[0, 1]$, and the covariance $\min(s, t) - st$ holds on all of $[0, 1]$, since both sides are $0$ for $t = 1$. These are the defining properties of the Brownian bridge.
:::

The drift $-X_t/(1 - t)$ pulls the path to $0$ harder and harder as $t \to 1$, and the pull wins against the noise just at the time $1$ (@fig:ssde-bridge). The bridge of P4 is $B_t - t B_1$, which looks at the end value $B_1$. The solution of the equation uses only the noise up to the time $t$.

::: figure fig:ssde-bridge {fig=p6-ssde-bridge width=0.95}
Eight solutions of $dX = -X/(1 - t) \, dt + dB$ from $0$ on $[0, 1]$ (thin), and the curves $\pm 2 \sqrt{t (1 - t)}$ of two standard deviations (dashed). Every path returns to $0$ at $t = 1$.
:::

::: check chk:ssde-linear
1. Solve $dX = X \, dt + dB$ from $0$, and find the variance of $X_t$.
2. Why does @thm:ssde-existence give the bridge on $[0, T]$ for each $T < 1$, but not on $[0, 1]$?
:::
