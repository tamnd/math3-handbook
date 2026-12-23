---
title: Optional stopping
---

In discrete time a martingale stopped at two bounded stopping times is still a martingale (@thm:mart-optional-stopping). The approximation of @lem:ctm-dyadic carries this over.

::: theorem thm:ctm-optional-stopping (Optional stopping) {lean="none: the proof needs the limit of the dyadic stopping times and uniform integrability, a long argument that is not in Lean yet"}
Let $M$ be a martingale, let all its paths be right-continuous, and let $\sigma \le \tau \le N$ be stopping times for $(\mathcal{F}_{t+})$ with a constant $N$. Then $M_\sigma$ and $M_\tau$ are integrable, and $\mathbb{E}[M_\tau \mid \mathcal{F}_{\sigma+}] = M_\sigma$ almost surely. If $\sigma$ is a stopping time for $(\mathcal{F}_t)$, then also $\mathbb{E}[M_\tau \mid \mathcal{F}_\sigma] = M_\sigma$ almost surely.
:::

::: proof
Let $N$ be an integer, and take $\sigma_n \le \tau_n \le N + 1$ from @lem:ctm-dyadic. They are stopping times of the discrete martingale $(M_{k 2^{-n}})_{k \ge 0}$ up to $N + 1$. By @thm:mart-optional-stopping, almost surely
$$ \mathbb{E}[M_{\tau_n} \mid \mathcal{F}_{\sigma_n}] = M_{\sigma_n} , \qquad M_{\tau_n} = \mathbb{E}[M_{N+1} \mid \mathcal{F}_{\tau_n}] , \qquad M_{\sigma_n} = \mathbb{E}[M_{N+1} \mid \mathcal{F}_{\sigma_n}] . $$ {#eq:ctm-dyadic-stopping}
So $(M_{\tau_n})$ and $(M_{\sigma_n})$ are uniformly integrable by @prop:mconv-cexp-ui. They converge to $M_\tau$ and $M_\sigma$ by right-continuity, and hence also in $L^1$ by @thm:mct-vitali. Let $A \in \mathcal{F}_{\sigma+}$. Then $A \in \mathcal{F}_{\sigma_n}$ for all $n$, so $\mathbb{E}[M_{\tau_n} ; A] = \mathbb{E}[M_{\sigma_n} ; A]$, and in the limit $\mathbb{E}[M_\tau ; A] = \mathbb{E}[M_\sigma ; A]$. Since $M_\sigma$ is $\mathcal{F}_{\sigma+}$-measurable, this is the first claim. In the second case $M_\sigma$ is $\mathcal{F}_\sigma$-measurable and $\mathcal{F}_\sigma \subseteq \mathcal{F}_{\sigma+}$, so the tower rule gives the claim.
:::

The bound $N$ cannot go. For $\tau = \inf\{t : B_t = 1\}$ we have $B_\tau = 1$, but $\mathbb{E}[B_0] = 0$. The next corollary is the form that we use most.

::: corollary cor:ctm-unbounded (A stopping time without a bound) {lean="none: the proof rests on optional stopping in continuous time, which is not in Lean yet"}
Let $M$ be a martingale, let all its paths be right-continuous, and let $\tau$ be a stopping time for $(\mathcal{F}_{t+})$. Then $\mathbb{E}[M_{\tau \wedge t}] = \mathbb{E}[M_0]$ for all $t \ge 0$. If $\tau < \infty$ almost surely and the family $(M_{\tau \wedge t})_{t \ge 0}$ is uniformly integrable, for example bounded, then $\mathbb{E}[M_\tau] = \mathbb{E}[M_0]$.
:::

::: proof
Use the theorem for $0 \le \tau \wedge t \le t$. As $t \to \infty$, almost surely $M_{\tau \wedge t} \to M_\tau$, since the two are equal for $t \ge \tau$. By @thm:mct-vitali the means converge.
:::

## Exit with a drift

For $\mu = 0$ the martingale $B_t$ gives the exit probability, and $B_t^2 - t$ gives the mean time (@prop:brown-exit). With a drift the exponential martingale takes the first task, and $B_t$ the second.

::: proposition prop:ctm-wald (Exit of Brownian motion with drift) {lean="none: the proof rests on optional stopping in continuous time, which is not in Lean yet"}
Let $a, b > 0$ and $\mu \ne 0$, and let $X$ and $\tau$ be as in @eq:ctm-opening. Then $\mathbb{E}[\tau] < \infty$, and
$$ \mathbb{P}(X_\tau = a) = \frac{e^{2 \mu b} - 1}{e^{2 \mu b} - e^{-2 \mu a}} , \qquad \mathbb{E}[\tau] = \frac{(a + b) \, \mathbb{P}(X_\tau = a) - b}{\mu} . $$ {#eq:ctm-drift-exit}
For $\mu \to 0$ the two values tend to $\frac{b}{a+b}$ and $ab$.
:::

::: proof
*The mean is finite.* If $\tau > n$, then $\lvert X_k - X_{k-1} \rvert < a + b$ for $k = 1, \ldots, n$. These increments are independent with the law $N(\mu, 1)$. So $\mathbb{P}(\tau > n) \le (1 - p)^n$ with a number $p > 0$, and $\mathbb{E}[\tau] \le \sum_{n \ge 0} \mathbb{P}(\tau > n) \le \frac1p$.

*The probability.* The process $M_t = e^{-2 \mu X_t} = e^{-2 \mu B_t - 2 \mu^2 t}$ is the exponential martingale with $\theta = -2\mu$. For $t \le \tau$ we have $-b \le X_t \le a$, so $M_{\tau \wedge t}$ is bounded. By @cor:ctm-unbounded, $\mathbb{E}[M_\tau] = 1$. Since $X_\tau \in \{-b, a\}$, the number $q = \mathbb{P}(X_\tau = a)$ solves
$$ q \, e^{-2 \mu a} + (1 - q) \, e^{2 \mu b} = 1 . $$

*The mean.* From $\mathbb{E}[B_{\tau \wedge t}] = 0$ we get $\mathbb{E}[X_{\tau \wedge t}] = \mu \, \mathbb{E}[\tau \wedge t]$. For $t \to \infty$ the left side tends to $\mathbb{E}[X_\tau] = qa - (1 - q) b$ by bounded convergence, and the right side to $\mu \, \mathbb{E}[\tau]$ by monotone convergence.

*Small drift.* The expansion $e^x = 1 + x + \frac{x^2}{2} + O(x^3)$ gives $q = \frac{b}{a+b} \big(1 + \mu a + O(\mu^2)\big)$, so $(a + b) q - b = \mu a b + O(\mu^2)$.
:::

The first formula is the guess @eq:ctm-walk-guess, multiplied above and below by $e^{2 \mu b}$.

::: example ex:ctm-firm (The answer for the firm)
For $\mu = -\frac12$, $a = 1$ and $b = 2$ we get $q = \frac{1 - e^{-2}}{e - e^{-2}} = 0.3348$ and $\mathbb{E}[\tau] = 2(2 - 3q) = 1.9914$. The mean time is almost the same as without the losses, where it is $ab = 2$ (@fig:ctm-optional). The firm moves faster to its lower end, and this end is farther away.

For $\mu < 0$ let $b \to \infty$. The events "$a$ is reached before $-b$" increase to "$a$ is reached at some time". So
$$ \mathbb{P}\Big(\sup_{t \ge 0} (B_t + \mu t) \ge a\Big) = e^{-2 \lvert \mu \rvert a} , \qquad \mu < 0 , $$ {#eq:ctm-sup-drift}
and the supremum has the exponential law with the rate $2 \lvert \mu \rvert$. For the firm this is $e^{-1} = 0.368$ at $a = 1$. For $\mu > 0$ each level $a > 0$ is reached almost surely.
:::

::: figure fig:ctm-optional {fig=p4-ctm-optional width=1.0 panels=2}
Exit from $(-2, 1)$ as a function of the drift $\mu$. The curves are the formulas of @prop:ctm-wald, and each full dot comes from $4000$ simulated exits with the bridge step of @alg:ctm-exit, mesh $\frac{1}{50}$ and numpy seed $12$. (a) The probability of the exit at $1$. The open point is the value of the formula for the firm. (b) The mean exit time. It is largest at $\mu \approx -0.23$, a drift away from the near end $1$.
:::

The whole law of the exit time can be found in the same way. A function with the same value at both ends turns the unknown place of the exit into a constant.

::: example ex:ctm-exit-transform (The law of the exit time)
Let $\mu = 0$, $\lambda > 0$, $\theta = \sqrt{2 \lambda}$ and $c = \frac{b - a}{2}$. The process
$$ Y_t = e^{-\lambda t} \cosh\big(\theta (B_t + c)\big) = \tfrac12 e^{\theta c} e^{\theta B_t - \theta^2 t/2} + \tfrac12 e^{-\theta c} e^{-\theta B_t - \theta^2 t/2} $$
is a martingale, and it is bounded up to the exit time $\tau$ from $(-b, a)$. At $B_\tau = a$ and at $B_\tau = -b$ we have $\lvert B_\tau + c \rvert = \frac{a+b}{2}$. So @cor:ctm-unbounded gives $\cosh(\theta c) = \mathbb{E}[e^{-\lambda \tau}] \cosh \frac{\theta (a+b)}{2}$, that is
$$ \mathbb{E}[e^{-\lambda \tau}] = \frac{\cosh\big(\frac{a - b}{2} \sqrt{2 \lambda}\big)}{\cosh\big(\frac{a + b}{2} \sqrt{2 \lambda}\big)} . $$ {#eq:ctm-exit-transform}
For small $\lambda$ the right side is $1 - \lambda \big(\frac{(a+b)^2}{4} - \frac{(a-b)^2}{4}\big) + O(\lambda^2) = 1 - \lambda ab + O(\lambda^2)$, which gives the mean $ab$ again.
:::

::: check chk:ctm-optional
1. For $\mu = 0$, why does the proof of the probability in @prop:ctm-wald give nothing?
2. Let $\tau = \inf\{t : B_t = 1\}$. Is $(B_{\tau \wedge t})_{t \ge 0}$ uniformly integrable?
3. Find $\mathbb{P}(X_\tau = a)$ for $a = b$ in the form $\frac{1}{1 + e^{-2 \mu a}}$.
:::
