---
title: "Consequences and computations"
---

The case $p = 1$ of @thm:bdg-bdg is the most used one. It gives a test for a local martingale to be a true martingale that needs only the bracket, and less of it than $\mathbb{E} \langle M \rangle_\infty < \infty$.

::: corollary cor:bdg-martingale-criterion (A martingale test with the bracket)
Let $M$ be a continuous local martingale with $\mathbb{E} \lvert M_0 \rvert < \infty$ and $\mathbb{E} \langle M \rangle_\infty^{1/2} < \infty$. Then $\sup_t \lvert M_t \rvert$ is integrable, and $M$ is a uniformly integrable martingale. In particular $M_t \to M_\infty$ almost surely and in $L^1$, and $\mathbb{E} M_\infty = \mathbb{E} M_0$.
:::

::: proof
@thm:bdg-bdg with $p = 1$ and $\tau = \infty$, applied to $M - M_0$, gives $\mathbb{E} \sup_t \lvert M_t - M_0 \rvert \le C_1 \, \mathbb{E} \langle M \rangle_\infty^{1/2} < \infty$. So $\lvert M_t \rvert \le \lvert M_0 \rvert + \sup_s \lvert M_s - M_0 \rvert$ for all $t$, with an integrable right side. By @prop:qvs-supermartingale, $M$ is a martingale, and a family dominated by one integrable variable is uniformly integrable. The convergence follows from @prop:ctm-convergence.
:::

For a stochastic integral $M = \int H \, dB$ the condition reads $\mathbb{E} (\int_0^\infty H_s^2 \, ds)^{1/2} < \infty$ (@exr:bdg-integral-ui). The test also works in the other direction, to prove that a stopping time has a large mean.

::: example ex:bdg-hitting-sqrt (The hitting time of 1 has no square root moment)
Let $T = \inf\{t : B_t = 1\}$, which is finite almost surely (@prop:ctm-recurrence). The stopped process $B^T$ is a continuous martingale with $\langle B^T \rangle_\infty = T$, and $B^T_t \to B_T = 1$. If $\mathbb{E} T^{1/2}$ were finite, @cor:bdg-martingale-criterion would give $\mathbb{E} B_T = \mathbb{E} B_0 = 0$. So $\mathbb{E} T^{1/2} = \infty$, with no computation of the law of $T$.
:::

The rest of the section computes the two sides of @eq:bdg-bdg for $M = B$ and $\tau = 1$. Here $\langle B \rangle_1 = 1$, so the ratio of the two sides is the mean $\mathbb{E} (B^*_1)^p$ itself. The maximum of $B$, without the absolute value, comes from the reflection principle. By @cor:ctm-maximum, $\sup_{s \le 1} B_s$ has the law of $\lvert B_1 \rvert$, so
$$ \mathbb{E} \sup_{s \le 1} B_s = \mathbb{E} \lvert B_1 \rvert = \sqrt{2/\pi} = 0.7979 , \qquad \mathbb{E} \sup_{s \le 4} B_s = 2 \sqrt{2/\pi} = 1.5958 , $$ {#eq:bdg-sup-mean}
where the second mean follows from the first by scaling (@thm:brown-invariance).

The maximum of $\lvert B \rvert$ is harder, since $B$ may reach $1$ or $-1$ first. The exit time of $(-1, 1)$ solves the problem.

::: proposition prop:bdg-sup-abs (The mean maximum of |B|)
Let $\tau$ be the exit time of $(-1, 1)$ by $B$ from $0$. Then $B^*_1 = \sup_{s \le 1} \lvert B_s \rvert$ has the law of $\tau^{-1/2}$, $\mathbb{E} \, e^{-\lambda \tau} = 1/\cosh \sqrt{2 \lambda}$ for $\lambda \ge 0$, and for $p > 0$
$$ \mathbb{E} \, (B^*_1)^p = \frac{2^{1 - p/2}}{\Gamma(p/2)} \int_0^\infty \frac{u^{p-1}}{\cosh u} \, du . $$ {#eq:bdg-sup-moments}
In particular $\mathbb{E} \sup_{s \le 1} \lvert B_s \rvert = \sqrt{\pi/2} = 1.2533$.
:::

::: proof
For $x > 0$ let $\tau_x$ be the exit time of $(-x, x)$. By continuity, $B^*_1 \ge x$ exactly when $\tau_x \le 1$. By scaling (@thm:brown-invariance) $\tau_x$ has the law of $x^2 \tau$, so $\mathbb{P}(B^*_1 \ge x) = \mathbb{P}(x^2 \tau \le 1) = \mathbb{P}(\tau^{-1/2} \ge x)$. This is the first claim. The Laplace transform is @eq:ctm-exit-transform with $a = b = 1$.

For $q > 0$ and $x > 0$, the substitution $s x = r$ gives $x^{-q} = \frac{1}{\Gamma(q)} \int_0^\infty s^{q-1} e^{-s x} \, ds$. Take $x = \tau$ and $q = p/2$, and take the mean. Tonelli's theorem (@thm:fub-fubini) gives
$$ \mathbb{E} \, \tau^{-p/2} = \frac{1}{\Gamma(p/2)} \int_0^\infty s^{p/2 - 1} \, \mathbb{E} \, e^{-s \tau} \, ds = \frac{1}{\Gamma(p/2)} \int_0^\infty \frac{s^{p/2 - 1}}{\cosh \sqrt{2 s}} \, ds . $$
The substitution $s = u^2/2$, with $ds = u \, du$ and $s^{p/2 - 1} = 2^{1 - p/2} u^{p-2}$, gives @eq:bdg-sup-moments. For $p = 1$ the integral is $\int_0^\infty du/\cosh u = [2 \arctan e^u]_0^\infty = 2 (\frac{\pi}{2} - \frac{\pi}{4}) = \frac{\pi}{2}$, and $\Gamma(\frac12) = \sqrt{\pi}$, so the mean is $\frac{\sqrt 2}{\sqrt \pi} \cdot \frac{\pi}{2} = \sqrt{\pi/2}$.
:::

::: example ex:bdg-ratio (The two sides for Brownian motion)
For $M = B$ and $\tau = 1$ the right side $\mathbb{E} \langle B \rangle_1^{p/2}$ of @eq:bdg-bdg is $1$ for every $p$. For $p = 1$ the ratio $\mathbb{E} B^*_1 / \mathbb{E} \langle B \rangle_1^{1/2}$ is $1.2533$, so $C_1 \ge 1.2533$. For $p = 2$, @eq:bdg-sup-moments gives $\int_0^\infty u/\cosh u \, du = 2G$ with Catalan's constant $G = 0.9160$, so $\mathbb{E} (B^*_1)^2 = 1.8319$, between the bounds $1$ and $4$ of @eq:bdg-two. For $p = 4$ the mean is $5.9337$, against the constant $K_4^2 = 359.6$ of @eq:bdg-ito-bound. @fig:bdg-ratios shows the mean for $p \in (0, 4]$, with the mean $\mathbb{E} \lvert B_1 \rvert^p$, a lower bound since $B^*_1 \ge \lvert B_1 \rvert$.
:::

::: figure fig:bdg-ratios {fig=p6-bdg-ratios width=0.75}
The mean $\mathbb{E} (B^*_1)^p$ of @eq:bdg-sup-moments for $p \in (0, 4]$ (solid), the right side $\mathbb{E} \langle B \rangle_1^{p/2} = 1$ (horizontal line), the lower bound $\mathbb{E} \lvert B_1 \rvert^p$ (dashed), and sample means from $20000$ paths (dots).
:::

::: example ex:bdg-sup-values (The maxima by simulation)
Take $100000$ paths with $100$ steps, and on each step draw the maximum of the bridge between the two grid values by @alg:bdg-bridge, so that no part of the path between grid times is missed. The sample mean of $\sup_{s \le 1} B_s$ is $0.7967$ with the standard error $0.0019$, against $0.7979$. The mean of $\sup_{s \le 4} B_s$, from a second set of paths, is $1.6029$ with the standard error $0.0038$, against $1.5958$. For $\sup_{s \le 1} \lvert B_s \rvert$ the step takes the larger of the bridge maxima of $B$ and of $-B$, and the mean is $1.2535$ with the standard error $0.0016$, against $1.2533$. The two bridge maxima of a step are drawn independently. This ignores the joint law of the maximum and the minimum, but a step of length $0.01$ almost never moves far both up and down. All three are within $2$ standard errors. The maximum over only the grid points is too small; @exr:bdg-grid-bias measures this bias.
:::

::: algorithm alg:bdg-bridge (The maximum of a bridge)
By @ex:ctm-bridge, shifted by $x$ with $y - x$ for its end point, a path from $x$ to $y$ in the time $h$ has a maximum $m \ge a$ with the probability $e^{-2 (a - x)(a - y)/h}$ for $a \ge \max(x, y)$. Setting this equal to a uniform $U$ and solving the quadratic equation for $a$ gives a draw of $m$. The function `BridgeMax` does this.

```go file=examples/P6/maxima/maxima.go region=bridge
d := y - x
return (x + y + math.Sqrt(d*d-2*h*math.Log(s.Uniform()))) / 2
```
:::

The exit time itself can be simulated too, with the same bridge step at both ends of the interval.

::: example ex:bdg-exit-time (The exit time by simulation)
Take $20000$ paths with the step $h = 10^{-4}$, stopped at the first step where they leave $(-1, 1)$, or where the bridge between two grid values crosses $1$ or $-1$. The mean exit time is $0.9950$ with the standard error $0.0058$, and $\mathbb{E} \tau = 1$ by @ex:qvs-exit-h2. The sample means of $e^{-\lambda \tau}$ for $\lambda = 0.5$, $1$, $2$ and $4$ are $0.6496$, $0.4609$, $0.2672$ and $0.1184$, against $1/\cosh \sqrt{2 \lambda} = 0.6481$, $0.4591$, $0.2658$ and $0.1178$ (@fig:bdg-exit-laplace). The mean of $\tau^{-1/2}$ is $1.2567$ with the standard error $0.0036$, a second estimate of $\sqrt{\pi/2}$ by @prop:bdg-sup-abs. The expansion $1/\cosh \sqrt{2\lambda} = 1 - \lambda + \frac56 \lambda^2 + O(\lambda^3)$ gives $\mathbb{E} \tau = 1$ and $\mathbb{E} \tau^2 = \frac53$.
:::

::: figure fig:bdg-exit-laplace {fig=p6-bdg-exit-laplace width=0.75}
The Laplace transform $1/\cosh \sqrt{2 \lambda}$ of the exit time of $(-1, 1)$ for $\lambda \in [0, 6]$ (solid), and the sample means of $e^{-\lambda \tau}$ over $4000$ simulated exit times (dots).
:::

::: check chk:bdg-consequences
1. Is $M_t = \int_0^t e^{-s} \, dB_s$ a uniformly integrable martingale on $[0, \infty)$?
2. What is $\mathbb{E} \sup_{s \le 9} \lvert B_s \rvert$?
:::
