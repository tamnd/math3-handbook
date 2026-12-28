---
title: Solutions
---

## Check yourself

::: answer chk:bsm-opening
1. $d_1 = (\log 1.1 + 0.05 + 0.02)/0.2 = (0.09531 + 0.07)/0.2 = 0.8266$ and $d_2 = d_1 - 0.2 = 0.6266$.
2. As $T \to 0$, $d_1$ and $d_2$ tend to $+\infty$ if $S_0 > K$ and to $-\infty$ if $S_0 < K$. So the price tends to $S_0 - K$ in the first case and to $0$ in the second, that is, to the payoff $(S_0 - K)^+$.
:::

::: answer chk:bsm-market
1. With constant $\xi$ and $\psi$, $V_t = \xi S_t + \psi e^{rt}$, and $\int_0^t \xi \, dS = \xi (S_t - S_0)$ and $\int_0^t \psi r e^{ru} \, du = \psi (e^{rt} - 1)$. So @eq:bsm-self-financing holds.
2. For $t \ge 1/2$ the right side of @eq:bsm-self-financing is $S_0 + (S_{1/2} - S_0) = S_{1/2}$, while $V_t = 0$. The share was dropped and its value $S_{1/2} > 0$ vanished, so the strategy is not self-financing.
:::

::: answer chk:bsm-emm
1. Under $\mathbb{Q}$, $e^{-rt} S_t$ is a martingale from $s_0$, so $\mathbb{E}_{\mathbb{Q}} S_t = s_0 e^{rt}$. Under $\mathbb{P}$, $S_t = s_0 e^{\mu t} \mathcal{E}(\sigma B)_t$ and $\mathcal{E}(\sigma B)$ is a martingale (@prop:itof-exp-bm), so $\mathbb{E} S_t = s_0 e^{\mu t}$.
2. The discounted value is a $\mathbb{Q}$-local martingale. It is bounded below by $-c \max(1, e^{-rT})$, and only for this reason is it a $\mathbb{Q}$-supermartingale (@prop:qvs-supermartingale), so that $\mathbb{E}_{\mathbb{Q}} \widetilde V_T \le V_0 = 0$.
:::

::: answer chk:bsm-completeness
1. $M_t = \mathbb{E}_{\mathbb{Q}}[e^{-rT} S_T \mid \mathcal{F}_t] = \widetilde S_t = s_0 + \int_0^t \sigma \widetilde S \, dW$, so $K = \sigma \widetilde S$, $\xi = 1$ and $\psi = M - \xi \widetilde S = 0$: hold one share. The price is $s_0$.
2. The discounted value of a self-financing strategy is $V_0 + \int \xi \, d\widetilde S$, an integral against $W$, and $M$ is a martingale under $\mathbb{Q}$, not under $\mathbb{P}$. The representation must write $M$ as an integral against $W$, and $W$ is a Brownian motion under $\mathbb{Q}$ only.
:::

::: answer chk:bsm-pde
1. For $v = x$: $\partial_t v = 0$, $\partial_{xx} v = 0$ and $r x \cdot 1 - r x = 0$; it prices $h(S_T) = S_T$. For $v = e^{-r(T - t)}$: $\partial_t v = r v$ and the other derivatives are $0$, so $r v - r v = 0$; it prices the claim $1$, a bond that pays $1$ at $T$.
2. As $x \to 0$, $d_1$ and $d_2$ tend to $-\infty$, so $\Phi(-d_2) \to 1$, while $0 \le x \Phi(-d_1) \le x \to 0$. So $P \to K e^{-r \tau}$.
:::

::: answer chk:bsm-greeks
1. By @eq:bsm-greeks, $\sigma \tau x^2 \Gamma = \sigma \tau x^2 \varphi(d_1)/(x \sigma \sqrt \tau) = x \varphi(d_1) \sqrt \tau = \nu$. With the numbers, $0.2 \cdot 1 \cdot 10^4 \cdot 0.01876 = 37.52$.
2. For $s = \sigma$ the right side is $0$, so $V_T = h(S_T)$: the hedge with the true volatility replicates the claim, as in @thm:bsm-pde.
:::

::: answer chk:bsm-implied
1. The price must exceed $x - K e^{-r \tau} = 100 - 95.123 = 4.877$, and $4$ does not. Buy the call at $4$, sell one share and lend $96$. At $T$ this has the value $(S_T - 100)^+ - S_T + 96 e^{0.05} \ge -100 + 100.92 = 0.92 > 0$ on every path.
2. One Newton step from $0.2$ gives $0.2 + 0.1/37.524 = 0.20266$. The exact implied volatility is $0.20266$ to five decimals, since the price is nearly linear in $\sigma$ near $0.2$.
:::

## Exercises

::: solution exr:bsm-parity-check
$P = 95.1229 \cdot (1 - 0.559618) - 100 \cdot (1 - 0.636831) = 41.8904 - 36.3169 = 5.5735$. Then $C - P = 10.4506 - 5.5735 = 4.8771$, and $100 - 100 e^{-0.05} = 100 - 95.1229 = 4.8771$.
:::

::: solution exr:bsm-zero-rate
With $r = 0$ and $x = K$, $d_1 = u$ and $d_2 = -u$ for $u = \frac12 \sigma \sqrt \tau$, so $C = x(\Phi(u) - \Phi(-u)) = x (2 \Phi(u) - 1)$. Since $2 \Phi(u) - 1 = 2 \int_0^u \varphi \le 2 u \varphi(0) = u \sqrt{2/\pi}$, $C \le x \sigma \sqrt \tau / \sqrt{2 \pi}$. For the numbers, $u = 0.1$, $C = 100 (2 \cdot 0.539828 - 1) = 7.9656$, and the bound is $20/\sqrt{2 \pi} = 7.9788$.
:::

::: solution exr:bsm-digital
Both $d_1$ and $d_2$ have the derivative $-1/(K \sigma \sqrt \tau)$ in $K$. So
$$ \partial_K C = x \varphi(d_1) \, \partial_K d_1 - e^{-r \tau} \Phi(d_2) - K e^{-r \tau} \varphi(d_2) \, \partial_K d_2 = -e^{-r \tau} \Phi(d_2) , $$
by $x \varphi(d_1) = K e^{-r \tau} \varphi(d_2)$ from the proof of @prop:bsm-greeks. The digital call costs $e^{-r \tau} \mathbb{Q}(S_T > K) = e^{-r \tau} \Phi(d_2)$ by @cor:bsm-price, since $S_T > K$ exactly when $Z > -d_2$. For the numbers this is $0.95123 \cdot 0.55962 = 0.5323$.
:::

::: solution exr:bsm-binomial
The put pays $0$ or $10$, so its price is $\frac23 \cdot 10 = 20/3 = 6.6667$. A portfolio with $120 \xi + b = 0$ and $90 \xi + b = 10$ has $\xi = -1/3$ and $b = 40$, and costs $-100/3 + 40 = 20/3$. Then $C - P = 0 = S_0 - K$.
:::

::: solution exr:bsm-hedged-portfolio
Itô's formula (@cor:itof-time) with $d\langle S \rangle = \sigma^2 S^2 \, dt$ gives $dX = \partial_t v \, dt + \partial_x v \, dS + \frac12 \sigma^2 S^2 \partial_{xx} v \, dt$, which is the first claim. The assumption says that $\int_0^t f(u, S_u) \, du = 0$ for all $t < T$, almost surely, with the continuous function $f = \partial_t v + \frac12 \sigma^2 x^2 \partial_{xx} v + r x \partial_x v - r v$. So $f(t, S_t) = 0$ for all $t < T$, almost surely. If $f(t, x_0) \neq 0$ for some $t > 0$ and $x_0 > 0$, then $f(t, \cdot) \neq 0$ on an interval around $x_0$, and $S_t$ lies in it with positive probability, since $S_t$ has a positive density on $(0, \infty)$. This is where the density enters. So $f = 0$ for $0 < t < T$, and at $t = 0$ by continuity.
:::

::: solution exr:bsm-heat
With $y = \log x$: $\partial_t v = e^{-r \tau}(r w - \partial_\tau w)$, $\partial_x v = e^{-r \tau} \partial_y w / x$ and $\partial_{xx} v = e^{-r \tau} (\partial_{yy} w - \partial_y w)/x^2$. Put these in @eq:bsm-pde and divide by $e^{-r \tau}$: $r w - \partial_\tau w + \frac12 \sigma^2 (\partial_{yy} w - \partial_y w) + r \partial_y w - r w = 0$, which is the equation for $w$. With $b = r - \frac12 \sigma^2$ and $w(\tau, y) = u(\tau, y + b \tau)$, $\partial_\tau w = \partial_\tau u + b \partial_z u$, $\partial_y w = \partial_z u$ and $\partial_{yy} w = \partial_{zz} u$, so the terms with $b$ cancel and $\partial_\tau u = \frac12 \sigma^2 \partial_{zz} u$.
:::

::: solution exr:bsm-put-greeks
By @eq:bsm-put, $P = C - x + K e^{-r \tau}$. So $\Delta_P = \Phi(d_1) - 1 = -\Phi(-d_1)$, $\Gamma_P = \Gamma$, $\nu_P = \nu$, and $\Theta_P = \Theta + r K e^{-r \tau} = -x \varphi(d_1) \sigma/(2 \sqrt \tau) + r K e^{-r \tau} \Phi(-d_2)$. For the numbers, $\Delta_P = -0.3632$, $\Gamma_P = 0.01876$, $\nu_P = 37.524$ and $\Theta_P = -6.4140 + 4.7561 = -1.658$. The gamma and the vega are the same as for the call.
:::

::: solution exr:bsm-forward
The claim $S_T - F$ is bounded below by $-F$ and is in $L^2(\mathbb{Q})$, so by @cor:bsm-price it costs $e^{-rT} \mathbb{E}_{\mathbb{Q}}(S_T - F) = s_0 - F e^{-rT}$, which is $0$ exactly for $F = s_0 e^{rT} = 100 e^{0.05} = 105.13$. For the call, $(S_T - K)^+ \ge S_T - K$ and $(S_T - K)^+ \ge 0$, with strict inequality on the events $\{S_T < K\}$ and $\{S_T > K\}$ respectively, which both have positive probability under $\mathbb{Q}$. Take the means: $C > s_0 - K e^{-rT}$ and $C > 0$. Also $(S_T - K)^+ < S_T$, so $C < s_0$. If a call sells at $p \ge s_0$, sell it at the time $0$, buy one share and put $p - s_0$ in the bond, and keep the three positions until $T$. This static strategy in the market of the stock, the bond and the call costs $0$. At $T$ it is worth $S_T - (S_T - K)^+ + (p - s_0) e^{rT} \ge \min(S_T, K) > 0$. Before $T$ the short call has the value $-v(t, S_t) > -S_t$, by the bound $C < s_0$ for the time to maturity $T - t$, so the value of the strategy is positive and the strategy is admissible. So it is an arbitrage.
:::

::: solution exr:bsm-two-stocks
By the product rule, $d\widetilde S^i = \widetilde S^i ((\mu_i - r) \, dt + \sigma_i \, dB)$. With $\xi^1 = 1/(\sigma_1 S^1)$ and $\xi^2 = -1/(\sigma_2 S^2)$,
$$ \xi^1 \, d\widetilde S^1 + \xi^2 \, d\widetilde S^2 = e^{-rt} (\theta_1 \, dt + dB_t) - e^{-rt} (\theta_2 \, dt + dB_t) = e^{-rt} (\theta_1 - \theta_2) \, dt . $$
The proof of @prop:bsm-discounted, with the sum of the two integrals in place of one, shows that the strategy with $\widetilde V_t = \int_0^t \xi^1 \, d\widetilde S^1 + \int_0^t \xi^2 \, d\widetilde S^2$ is self-financing. So $\widetilde V_t = (\theta_1 - \theta_2) \int_0^t e^{-ru} \, du \ge 0$. It is admissible, starts at $0$ and ends positive on every path: an arbitrage. No measure can make both discounted stocks martingales, since it would need $B + \theta_1 t$ and $B + \theta_2 t$ to be Brownian motions.
:::

::: solution exr:bsm-vega-limits
By the parity $P = C - x + K e^{-r \tau}$, $\partial_\sigma P = \partial_\sigma C = \nu > 0$. So $P$ is strictly increasing in $\sigma$. By @prop:bsm-implied-unique, as $\sigma \to 0$, $P \to (x - K e^{-r \tau})^+ - x + K e^{-r \tau} = (K e^{-r \tau} - x)^+$, and as $\sigma \to \infty$, $P \to x - x + K e^{-r \tau} = K e^{-r \tau}$.
:::

::: solution exr:bsm-implied-put
By @exr:bsm-vega-limits the put price is continuous and strictly increasing in $\sigma$ with the limits $(K e^{-r \tau} - x)^+$ and $K e^{-r \tau}$, so exactly one $\sigma$ gives $p$. By the parity, $P(\sigma) = p$ exactly when $C(\sigma) = p + x - K e^{-r \tau}$. For $p = 5.5735$ the call price is $5.5735 + 4.8771 = 10.4506$, with the implied volatility $0.2$.
:::

::: solution exr:bsm-log-law
By @eq:ssde-gbm-solution, $\log S_T = \log s_0 + (\mu - \frac12 \sigma^2) T + \sigma B_T$, normal under $\mathbb{P}$ with the stated mean and the variance $\sigma^2 T$. Under $\mathbb{Q}$, $B_T = W_T - \theta T$ with $W_T$ normal $N(0, T)$, and $\mu - \sigma \theta = r$. So $\mathbb{P}(S_1 > 100) = \mathbb{P}(0.08 + 0.2 Z > 0) = \Phi(0.4) = 0.6554$ and $\mathbb{Q}(S_1 > 100) = \Phi(0.15) = 0.5596$.
:::

::: solution exr:bsm-wrong-vol-gain
(a) By @thm:bsm-pde part 3 the replicating strategy from $C^\sigma$ ends at $(S_T - K)^+$. The amount $C^s - C^\sigma$ in the bond grows to $e^{rT}(C^s - C^\sigma)$, and the sum of two self-financing strategies is self-financing. After paying the call she keeps $e^{rT}(C^s - C^\sigma)$, which is positive since $C$ is strictly increasing in the volatility (@prop:bsm-implied-unique).

(b) By @eq:bsm-wrong-volatility the profit $V_T - (S_T - K)^+$ is the integral of $\frac12 e^{r(T - t)} \Gamma^s_t S_t^2 (s^2 - \sigma^2) \ge 0$. For its mean, $\widetilde V_T = C^s + \int_0^T \xi \, d\widetilde S = C^s + \int_0^T \xi \sigma \widetilde S \, dW$, with $0 \le \xi \le 1$, since the payoff of the call is increasing and Lipschitz with the constant $1$. Here $\mathbb{E}_{\mathbb{Q}} \int_0^T \widetilde S_t^2 \, dt < \infty$, so the integral has the mean $0$ under $\mathbb{Q}$, and $\mathbb{E}_{\mathbb{Q}} \widetilde V_T = C^s$. With $e^{-rT} \mathbb{E}_{\mathbb{Q}} (S_T - K)^+ = C^\sigma$ (@cor:bsm-price), the discounted mean profit is $C^s - C^\sigma$.
:::

::: solution exr:bsm-incomplete
Let $L = -\theta B^1 - \lambda B^2$. Then $\mathcal{E}(L)_t = \exp(L_t - \frac12 (\theta^2 + \lambda^2) t)$ is a martingale, as in @prop:itof-exp-bm, so $\mathbb{E} \, \mathcal{E}(L)_T = 1$. By @cor:girs-brownian, $W = (B^1 + \theta t, B^2 + \lambda t)$ on $[0, T]$ is a Brownian motion in $\mathbb{R}^2$ under $\mathbb{Q}_\lambda$. As in @prop:bsm-emm, $\widetilde S = s_0 \mathcal{E}(\sigma W^1)$ is a $\mathbb{Q}_\lambda$-martingale, and $\mathbb{Q}_\lambda \sim \mathbb{P}$ since the density is positive. Next, $B^2_T > 0$ exactly when $W^2_T > \lambda T$, which has the $\mathbb{Q}_\lambda$-probability $\mathbb{P}(Z > \lambda \sqrt T) = \Phi(-\lambda \sqrt T)$. Suppose a self-financing strategy with a bounded value ends at $\mathbf{1}\{B^2_T > 0\}$. Its discounted value $V_0 + \int \xi \, d\widetilde S$ is a bounded $\mathbb{Q}_\lambda$-local martingale, so a $\mathbb{Q}_\lambda$-martingale (@prop:qvs-supermartingale), and $V_0 = e^{-rT} \Phi(-\lambda \sqrt T)$ for every $\lambda$. These numbers differ for different $\lambda$, so there is no such strategy.
:::

::: solution exr:bsm-bachelier
For $c \in \mathbb{R}$ and $d > 0$, $\mathbb{E}(c + d Z)^+ = \int_{-c/d}^\infty (c + d z) \varphi(z) \, dz = c \Phi(c/d) + d \varphi(c/d)$, since $\int_a^\infty z \varphi(z) \, dz = \varphi(a)$. With $c = S_0 - K$ and $d = a \sqrt T$ this is the formula, and at $K = S_0$ it gives $a \sqrt T \varphi(0) = a \sqrt T/\sqrt{2 \pi}$. For the numbers this is $7.9788$, the bound of @exr:bsm-zero-rate, so at the money Bachelier's price is above the price $7.9656$ of the model with the volatility $0.2$. In Bachelier's model the stock can become negative: $\mathbb{Q}(S_1 < 0) = \Phi(-5) = 2.87 \cdot 10^{-7}$.
:::

::: solution exr:bsm-american-call
Since $r \ge 0$ and $\varrho \le T$, $e^{-r \varrho}(S_\varrho - K)^+ = (\widetilde S_\varrho - e^{-r \varrho} K)^+ \le (\widetilde S_\varrho - e^{-rT} K)^+$. The discounted stock is a continuous $\mathbb{Q}$-martingale (@prop:bsm-emm), so $\widetilde S_\varrho = \mathbb{E}_{\mathbb{Q}}[\widetilde S_T \mid \mathcal{F}_\varrho]$ by @thm:ctm-optional-stopping with the stopping times $\varrho \le T$. Let $c = e^{-rT} K$. Since $(y - c)^+ \ge y - c$ and $(y - c)^+ \ge 0$, monotonicity of the conditional mean (@thm:cexp-properties) gives $\mathbb{E}_{\mathbb{Q}}[(\widetilde S_T - c)^+ \mid \mathcal{F}_\varrho] \ge (\widetilde S_\varrho - c)^+$. Take the means: $\mathbb{E}_{\mathbb{Q}} e^{-r \varrho}(S_\varrho - K)^+ \le \mathbb{E}_{\mathbb{Q}} (\widetilde S_T - c)^+ = C$. The choice $\varrho = T$ attains the bound, so waiting until $T$ is optimal.
:::

::: solution exr:bsm-compute
The function `Simulate` of `examples/P6/blackscholes` with the seed $1101$ gives the plain estimate $10.5027$ with the standard error $0.1480$. The estimate with the control variate is $10.5642$ with the standard error $0.0567$, and the ratio of the variances is $6.82$. The plain estimate is $0.35$ standard errors above $10.4506$. The second is $2.0$ standard errors above it, a deviation that happens in about one run in twenty. The control removes the part of the payoff that moves with $S_T$, and the payoff of a call is close to linear in $S_T$ where it is not $0$. For the hedge, `HedgeErrors` gives the standard deviations $1.8652$, $0.9270$ and $0.4392$ for $n = 12$, $52$ and $252$, and the products with $\sqrt n$ are $6.461$, $6.685$ and $6.973$, close to a constant.
:::

::: solution exr:bsm-lean
In each case both maxima are known, and `ring` finishes.

```lean
import Mathlib

example (s k : ℝ) : max (s - k) 0 - max (k - s) 0 = s - k := by
  rcases le_total k s with h | h
  · rw [max_eq_left (sub_nonneg.mpr h), max_eq_right (sub_nonpos.mpr h)]
    ring
  · rw [max_eq_right (sub_nonpos.mpr h), max_eq_left (sub_nonneg.mpr h)]
    ring
```

The code was checked with Lean 4.36.0 and Mathlib.
:::
