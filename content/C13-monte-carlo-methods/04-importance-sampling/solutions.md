---
title: Solutions
---

## Check yourself

::: answer chk:imps-opening

1. The relative variance of one term is $5.6773$, so the relative standard error is $\sqrt{5.6773/n}$. It equals $0.01$ for $n = 56\,773$.
2. $w(x) > 1$ when $-5x + 12.5 > 0$, that is $x < 2.5$. Such points lie below 5, so the indicator is 0 and they add nothing.
3. Under $\mathcal{N}(10, 1)$ most draws land near 10, where the weight $e^{-10x + 50}$ is tiny. Most of $p$ comes from points a little above 5, which this proposal rarely visits, and there the weight is near $w(5) = 1$, far above $p$. By @exr:imps-shift-variance the relative variance is $e^{100}\bar{\Phi}(15)/p^2 - 1 = 1.2 \cdot 10^6$, against $5.68$ for the shift 5.
:::

::: answer chk:imps-estimator

1. $q > 0$ on $(0, 1]$, so @prop:imps-unbiased applies to every $f \in L^1(\pi)$. For $f = 1$, $\mathbb{E}_q w^2 = \int_0^1 (2x)^{-2} \, 2x \, dx = \int_0^1 \frac{dx}{2x} = \infty$, so $\sigma_q^2 = \infty$.
2. $q^*(x) = \lvert x \rvert \varphi(x)/\mathbb{E}\lvert Z \rvert$. Since $f$ changes sign, the variance is $\pi(\lvert f \rvert)^2 - \pi(f)^2 = (\mathbb{E} \lvert Z \rvert)^2 = 0.6366$, not 0.
3. Every draw of the exponential proposal lands in $(5, \infty)$, where the integrand lives, and its shape follows the tail $\varphi$ closely. The normal proposal puts half its draws below 5, where they add 0.
:::

::: answer chk:imps-self-normalized

1. For $f = c_0$, $\tilde{\theta}_n = c_0 \sum_i w_u(X_i)/\sum_i w_u(X_i) = c_0 = \pi(f)$.
2. Then $w = 1$, $c = 1$, and $\tau^2 = \mathbb{E}_\pi (f - \theta)^2 = \operatorname{Var}_\pi f$, the variance of crude Monte Carlo.
3. $w_u(t)^2 (1 + t^2) = 1/(1 + t^2) \le 1$, so $\mathbb{E}_q[w_u^2(1 + f^2)] \le 1$, and $w = w_u/c$.
:::

::: answer chk:imps-sample-size

1. $L = \lvert a \rvert^2/2 = 5$, so about $e^5 = 148$ samples are needed.
2. By the inequality of Cauchy and Schwarz, $\mathbb{E}\lvert Y \rvert \le (\mathbb{E} Y^2)^{1/2}$ for $Y = I_n(h) - \pi(h)$, and $\mathbb{E} Y = 0$, so $\mathbb{E} Y^2$ is the variance.
3. By Jensen's inequality for the convex function $-\log$, $-L = \mathbb{E} \log(1/w(Y)) \le \log \mathbb{E}[1/w(Y)] = \log \int_{\{\pi > 0\}} q \, d\lambda \le 0$. Equality in Jensen's inequality needs $1/w(Y)$ to be constant almost surely, and the constant is 1, so $\pi = q$ almost everywhere.
:::

::: answer chk:imps-ess

1. $16/4 = 4$, and $9/9 = 1$.
2. A few weights carry almost all of the sum, so the run is worth about 12 independent draws from $\pi$. The proposal fits $\pi$ badly, or its tails are too light.
3. The limit $1.5 \cdot 10^{-43}$ is reached only when the draws fill the left mode, which needs of the order of $e^{50}$ draws. In every run that we can afford, the ratio is near 1.
:::

::: answer chk:imps-tilting

1. No. $\mathbb{E} R_n^2 = p_n$, so the ratio is $\log p_n/(2 \log p_n) = \frac{1}{2}$.
2. $\Lambda(\theta) = \theta^2/2$ and $\Lambda'(\lambda) = \lambda = a$. The tilted law is $\mathcal{N}(a, 1)$, a shift.
3. $4.5930 \cdot 10^{34}/1.7923 \cdot 10^{9} = 2.56 \cdot 10^{25}$, and $e^{300 I(0.8)} = e^{57.82} = 1.28 \cdot 10^{25}$. The factor 2 that remains is $\sqrt{400/100}$, from the polynomial factor in $p_n$.
:::

::: answer chk:imps-siegmund

1. $\frac{1}{3}e^{\gamma} + \frac{2}{3}e^{-\gamma} = 1$ gives $e^{\gamma} = 2$, so $\gamma = \log 2$. The walk passes $u$ only by the step to $u + 1$, so $S_\tau = u + 1$, and $R = 2^{-(u + 1)}$ is constant. So $\psi(u) = 2^{-(u + 1)}$, and the estimator has the variance 0.
2. Under the tilted law $\tau < \infty$ almost surely, so the loop ends. Under the original law the walk never passes $u$ with the probability $1 - \psi(u) > 0$, so a crude run must be cut.
3. $e^{2\gamma b} - 1$ is about $2\gamma b$, so the variance is small: the overshoot is at most $b$, and $R$ is nearly constant.
:::

::: answer chk:imps-mixtures

1. Drawing from $q_a$ needs draws from $\pi$, and the weight $\pi/q_a$ needs the normalized $\pi$. With $\pi = \pi_u/c$ and $c$ unknown, $q_a$ cannot be evaluated.
2. Suppose that at each point where $f\pi \ne 0$ some $q_l$ is positive. At such a point $\sum_j \beta_j = \sum_j n_j q_j/\sum_l n_l q_l = 1$. Where $q_j = 0$, $\beta_j = 0$; where all $q_l = 0$, set every $\beta_j = 0$.
3. The conditions force $\beta_1 = 1$ wherever $f\pi \ne 0$, so the estimator is the plain $\hat{\theta}_n$ of @def:imps-estimator. The extra term is $1/n - 1/n = 0$, so the theorem says nothing new.
:::

## Exercises

::: solution exr:imps-shift-variance
$w(x) = \varphi(x)/\varphi(x - \mu) = e^{(-x^2 + (x - \mu)^2)/2} = e^{-\mu x + \mu^2/2}$. Then

$$ \mathbb{E}_q[w^2 \mathbf{1}\{X > a\}] = \int_a^\infty w \varphi \, dx = e^{\mu^2/2} \int_a^\infty \varphi(x) e^{-\mu x} \, dx = e^{\mu^2} \int_a^\infty \varphi(x + \mu) \, dx = e^{\mu^2} \bar{\Phi}(a + \mu) , $$

since $\varphi(x) e^{-\mu x} = \varphi(x + \mu) e^{\mu^2/2}$. For $a = \mu = 5$ this is $e^{25}\bar{\Phi}(10) = 5.486667 \cdot 10^{-13}$, and $5.486667 \cdot 10^{-13}/p^2 - 1 = 5.6773$ with $p = 2.86651572 \cdot 10^{-7}$.
:::

::: solution exr:imps-optimal-indicator
$q^* = \lvert f \rvert \pi/\pi(\lvert f \rvert) = \mathbf{1}_A \pi/\pi(A)$, the density of $\pi$ given $A$. On $A$ the weight is $\pi/q^* = \pi(A)$, so every term $w f$ equals $\pi(A)$, and the estimate is exact. But the weight needs $\pi(A)$, the number we want, and a sampler of $\pi$ given $A$ is in general as hard to build as the answer.
:::

::: solution exr:imps-normal-weights
$q(x) = \varphi(x/s)/s$, so $w(x) = s e^{-x^2(1 - 1/s^2)/2}$. Then $\mathbb{E}_q w^2 = \int w \varphi \, dx = \frac{s}{\sqrt{2\pi}} \int e^{-x^2 (2 - 1/s^2)/2} \, dx$. This is finite exactly when $2 - 1/s^2 > 0$, that is $2s^2 > 1$, and then it equals $s/\sqrt{2 - 1/s^2} = s^2/\sqrt{2s^2 - 1}$. For $s^2 = 2$ it is $2/\sqrt{3} = 1.154701$. For $f = x^2$, $\mathbb{E}_q (wf)^2 = \int w x^4 \varphi \, dx$, with the integrand proportional to $x^4 e^{-x^2(2 - 1/s^2)/2}$. When $2s^2 \le 1$ the exponent is $\ge 0$, and the integral is $\infty$.
:::

::: solution exr:imps-ess-values
$(1 + 2 + 3 + 4)^2/(1 + 4 + 9 + 16) = 100/30 = 10/3$. With $n - 1$ ones and one $M$, $\mathrm{ESS} = (n - 1 + M)^2/(n - 1 + M^2)$. For $n = M = 100$ this is $199^2/10\,099 = 3.92$: one large weight makes 100 draws worth about 4.
:::

::: solution exr:imps-best-shift
Let $g(\mu) = \mu^2 + \log \bar{\Phi}(a + \mu)$ and $h = \varphi/\bar{\Phi}$. Then $g'(\mu) = 2\mu - h(a + \mu)$, since $\bar{\Phi}' = -\varphi$. As $\mu \to \pm\infty$, $e^{g(\mu)} \to \infty$, so a minimizer exists, and there $g' = 0$, which is the equation. At $\mu = a$, $g'(a) = 2a - h(2a) < 0$ by $h(x) > x$. At $\mu = a + 1/(2a)$, with $x = 2a + 1/(2a) > 2a$,

$$ h(x) < x + \frac{1}{x} < 2a + \frac{1}{2a} + \frac{1}{2a} = 2\mu , $$

so $g'(\mu) > 0$. By continuity $g'$ has a root in $(a, a + 1/(2a))$. For $a = 5$ this is $(5, 5.1)$, which contains $5.097184$.
:::

::: solution exr:imps-bias-two
$\pi \propto w_u q$, so $\pi(0) = \frac{1}{3}$, $\pi(1) = \frac{2}{3}$ and $\theta = \frac{2}{3}$. With two draws, $\tilde{\theta}_2$ is 0 on $(0, 0)$, 1 on $(1, 1)$, and $2/3$ on $(0, 1)$ and $(1, 0)$. So $\mathbb{E}\tilde{\theta}_2 = \frac{1}{4} \cdot 0 + \frac{1}{4} \cdot 1 + \frac{1}{2} \cdot \frac{2}{3} = \frac{7}{12}$, and the bias is $-\frac{1}{12}$.
:::

::: solution exr:imps-entropy-exponential
$w(x) = e^{-x}/(\kappa e^{-\kappa x}) = e^{(\kappa - 1)x}/\kappa$. Then $L = \mathbb{E}_\pi \log w = (\kappa - 1)\mathbb{E}_\pi X - \log \kappa = \kappa - 1 - \log \kappa$. Also $\mathbb{E}_q w^2 = \int_0^\infty w \, e^{-x} \, dx = \frac{1}{\kappa} \int_0^\infty e^{(\kappa - 2)x} \, dx = \frac{1}{\kappa(2 - \kappa)}$ for $\kappa < 2$. For $\kappa = 0.5$: $e^L = 1.2131$ and $\mathbb{E}_q w^2 = 1.3333$. For $\kappa = 1.9$: $e^L = 1.2945$ and $\mathbb{E}_q w^2 = 5.2632$. For $\kappa \ge 2$ the variance is infinite while $L$ stays finite. Then @prop:imps-unbiased gives no rate, but @thm:imps-chatterjee-diaconis still applies.
:::

::: solution exr:imps-chi-gauss
$w(x) = \varphi_d(x)/\varphi_d(x - \mu) = e^{-\mu \cdot x + \lvert \mu \rvert^2/2}$. Then $\mathbb{E}_q w^2 = \mathbb{E}_\pi w = e^{\lvert \mu \rvert^2/2} \mathbb{E} e^{-\mu \cdot Z} = e^{\lvert \mu \rvert^2}$, so $\chi^2 = e^{\lvert \mu \rvert^2} - 1$. And $L = \mathbb{E}_\pi \log w = \lvert \mu \rvert^2/2$, since $\mathbb{E}_\pi(\mu \cdot X) = 0$. For $d = 1$, $\mu = 1.5$ the limit is $e^{-2.25} = 0.105399$.
:::

::: solution exr:imps-shift-efficiency
By @exr:imps-shift-variance, $\mathbb{E}_q R^2 = e^{c^2 a^2} \bar{\Phi}((1 + c)a)$. So

$$ \log \mathbb{E}_q R^2 = c^2 a^2 - \frac{(1 + c)^2 a^2}{2} + O(\log a) = -a^2 \Big( 1 - \frac{(c - 1)^2}{2} \Big) + O(\log a) , $$

and $2 \log p_a = -a^2 + O(\log a)$. The ratio tends to $1 - (c - 1)^2/2$, which is 1 only for $c = 1$.
:::

::: solution exr:imps-crude-growth
$\frac{1}{n}\log(1 - p_n) \to 0$, and $-\frac{1}{n} \log p_n \to I(a)$ by part 2 of @thm:ldev-cramer, as in the proof of @thm:imps-log-efficiency. So $\frac{1}{n} \log((1 - p_n)/p_n) \to I(a) > 0$, and the relative variance grows exponentially. Since $\mathbb{E} R_n^2 = p_n$, the ratio of @def:imps-logarithmic-efficiency is $\frac{1}{2}$, so it is not logarithmically efficient.
:::

::: solution exr:imps-cramer-root
$\mathbb{E} e^{\gamma X} = e^{-\gamma m + \gamma^2 s^2/2} = 1$ gives $\gamma = 2m/s^2$. The tilted density is $e^{\gamma x}$ times the density of $\mathcal{N}(-m, s^2)$, which is the density of $\mathcal{N}(-m + \gamma s^2, s^2) = \mathcal{N}(m, s^2)$. The bound $X \le b$ fails. For part 1 of @thm:imps-siegmund, @sec:imps-siegmund uses it only to make $\Lambda$ finite on $[0, \infty)$, and for the normal law $\Lambda$ is finite on $\mathbb{R}$. So the estimator is still unbiased, and $\tilde{\mathbb{E}} R^2 \le e^{-2\gamma u}$ still holds, but the lower bound of part 2 and the bound of part 3 need a bound on the overshoot.
:::

::: solution exr:imps-joint-limit
By the central limit theorem in $\mathbb{R}^2$, the pair tends in law to a normal vector with the covariance matrix of $(A_1, B_1)$. Quadrature gives $\operatorname{Var} A_1 = 5.212831 \cdot 10^{-2}$, $\operatorname{Var} B_1 = 1.422341 \cdot 10^{-2}$ and $\operatorname{Cov}(A_1, B_1) = -2.623748 \cdot 10^{-2}$, with the correlation $-0.9636$. The program, with $4000$ runs of $n = 1000$ and the seed $(2026, 12)$, found $5.254008 \cdot 10^{-2}$, $1.450829 \cdot 10^{-2}$, $-2.660225 \cdot 10^{-2}$ and $-0.9635$. The proof writes $\tilde{\theta}_n - \theta = \bar{A}_n/(\bar{B}_n + c)$, where $\bar{B}_n + c \to c$ almost surely. Slutsky's lemma then needs only the limit of $\sqrt{n}\bar{A}_n$; the fluctuation of $\bar{B}_n$ is of order $n^{-1/2}$ and is multiplied by $\bar{A}_n$, which is of the same order.
:::

::: solution exr:imps-lundberg
$\mathbb{E}[M_{n+1} \mid X_1, \ldots, X_n] = M_n \mathbb{E} e^{\gamma X} = M_n$, and $M_n$ is integrable, so $M_n$ is a martingale. The time $\tau \wedge n$ is a stopping time with $0 \le \tau \wedge n \le n$, so part 1 of @thm:mart-optional-stopping gives $\mathbb{E} M_{\tau \wedge n} = M_0 = 1$. On $\{\tau \le n\}$, $M_{\tau \wedge n} = e^{\gamma S_\tau} > e^{\gamma u}$, and $M_{\tau \wedge n} > 0$ elsewhere. So $1 \ge e^{\gamma u} \mathbb{P}(\tau \le n)$. Let $n \to \infty$: $\psi(u) = \mathbb{P}(\tau < \infty) \le e^{-\gamma u}$.
:::

::: solution exr:imps-two-sided
$p_n = 2\bar{\Phi}(a\sqrt{n})$, so $\frac{1}{n} \log p_n \to -a^2/2$. Under $\mathbb{P}_\theta$ the weight is $W = e^{-\theta S_n + n\theta^2/2}$, and $\mathbb{E}_\theta R_n^2 = \mathbb{E}[W \mathbf{1}_A]$. Let $\theta \ge 0$. On $\{S_n \le -na\}$, $W \ge e^{n(\theta a + \theta^2/2)}$, so

$$ \frac{1}{n} \log \mathbb{E}_\theta R_n^2 \ge \theta a + \frac{\theta^2}{2} + \frac{1}{n} \log \bar{\Phi}(a\sqrt{n}) \to \theta a + \frac{\theta^2}{2} - \frac{a^2}{2} \ge -\frac{a^2}{2} . $$

For $\theta < 0$ use $\{S_n \ge na\}$ in the same way. So no single tilt reaches $-a^2$. The mixture has the density $D = \frac{1}{2}(e^{aS_n} + e^{-aS_n}) e^{-na^2/2} \ge \frac{1}{2} e^{a\lvert S_n \rvert - na^2/2}$ with respect to $\mathbb{P}$, and $D > 0$. So $\mathbb{P}(A) = \mathbb{E}_D[\mathbf{1}_A/D]$, and on $A$ the weight is $1/D \le 2e^{-na^2/2}$. Then $p_n^2 \le \mathbb{E}_D R_n^2 = \mathbb{E}[\mathbf{1}_A/D] \le 2e^{-na^2/2} p_n$, and both bounds give the rate $-a^2$.
:::

::: solution exr:imps-cd-sharp
Here $w(y) = \varphi(y - a)/\varphi(y) = e^{ay - a^2/2}$, and $Y = a + Z$, so $\log w(Y) = L + aZ$ with $a = \sqrt{2L}$. For the first claim, $t = \log n - L \ge \varepsilon L$, and part 1 with $f = 1$ gives

$$ \mathbb{E} \lvert I_n(1) - 1 \rvert \le e^{-\varepsilon L/4} + 2\sqrt{\mathbb{P}(Z > \varepsilon L/(2a))} = e^{-\varepsilon a^2/8} + 2\sqrt{\mathbb{P}(Z > \varepsilon a/4)} \to 0 . $$

For the second, $s = L - \log n \ge \varepsilon L$, and part 2 with $\delta = \frac{1}{2}$ gives $\mathbb{P}(I_n(1) \ge \frac{1}{2}) \le e^{-\varepsilon L/2} + 2\mathbb{P}(Z \le -\varepsilon a/4) \to 0$. Both bounds decrease in $t$ and in $s$, so the inequalities $t \ge \varepsilon L$ and $s \ge \varepsilon L$ suffice. The point is that $\log w(Y)$ has the standard deviation $\sqrt{2L}$, which is small next to $L$.
:::

::: solution exr:imps-lean-change
The library lemma states the equation with the sides in the other order, so the proof is one line:

```lean
open MeasureTheory in
example {α : Type*} [MeasurableSpace α] (μ ν : Measure α) [IsProbabilityMeasure μ]
    [IsProbabilityMeasure ν] (h : μ ≪ ν) (f : α → ℝ) :
    ∫ x, f x ∂μ = ∫ x, (μ.rnDeriv ν x).toReal * f x ∂ν :=
  (integral_toReal_rnDeriv_mul h).symm
```

The lemma needs `HaveLebesgueDecomposition μ ν` and `SigmaFinite μ`. Both follow from the instances for probability measures.
:::
