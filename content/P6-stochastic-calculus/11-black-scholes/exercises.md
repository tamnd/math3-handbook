---
title: Exercises
---

::: exercise exr:bsm-parity-check {level=1}
With $x = K = 100$, $\tau = 1$, $r = 0.05$ and $\sigma = 0.2$, compute the put price from @eq:bsm-put with $\Phi(0.35) = 0.636831$ and $\Phi(0.15) = 0.559618$, and check that $C - P = 100 - 100 e^{-0.05} = 4.8771$.
:::

::: exercise exr:bsm-zero-rate {level=1}
Let $r = 0$ and $x = K$. Show that $C = x (2 \Phi(\frac12 \sigma \sqrt \tau) - 1)$, and that $C \le x \sigma \sqrt{\tau} / \sqrt{2 \pi}$. Compute both sides for $x = 100$, $\sigma = 0.2$ and $\tau = 1$.
:::

::: exercise exr:bsm-digital {level=1}
Show that the price $e^{-r \tau} \Phi(d_2)$ of the digital call $\mathbf{1}\{S_T > K\}$ equals $-\partial_K C$, where $C$ is the call price @eq:bsm-formula as a function of $K$. Compute it for the numbers of Section 11.1.
:::

::: exercise exr:bsm-binomial {level=1}
In the tree of @ex:bsm-binomial, price the put with the strike $100$ by the state prices and by a replicating portfolio, and check the parity $C - P = S_0 - K$ for the rate $0$.
:::

::: exercise exr:bsm-hedged-portfolio {level=2}
Let $v \in C^{1,2}([0, T) \times (0, \infty))$ and $X_t = v(t, S_t)$. Show with Itô's formula that $dX_t - \partial_x v(t, S_t) \, dS_t = (\partial_t v + \frac12 \sigma^2 S_t^2 \, \partial_{xx} v)(t, S_t) \, dt$. Suppose that this equals $r (X_t - \partial_x v(t, S_t) S_t) \, dt$ for all $t < T$, the gain of the bond on the money $X - \partial_x v \, S$. Show that $v$ solves @eq:bsm-pde at every point $(t, x)$, and explain where the assumption that $S_t$ has a positive density on $(0, \infty)$ enters.
:::

::: exercise exr:bsm-heat {level=2}
Let $v(t, x) = e^{-r \tau} w(\tau, \log x)$ with $\tau = T - t$. Show that $v$ solves @eq:bsm-pde if and only if $\partial_\tau w = \frac12 \sigma^2 \partial_{yy} w + (r - \frac12 \sigma^2) \partial_y w$. Then put $w(\tau, y) = u(\tau, y + (r - \frac12 \sigma^2) \tau)$ and show that $\partial_\tau u = \frac12 \sigma^2 \partial_{zz} u$, the heat equation.
:::

::: exercise exr:bsm-put-greeks {level=2}
Use @prop:bsm-parity to find the delta, gamma, vega and theta of the put, and compute them for the numbers of Section 11.1. Which of them are the same as for the call?
:::

::: exercise exr:bsm-forward {level=2}
A forward contract with the price $F$ pays $S_T - F$ at $T$. Show with @cor:bsm-price that it costs $0$ now exactly when $F = s_0 e^{rT}$, which is $105.13$ for the numbers of Section 11.1. Show that $(s_0 - K e^{-rT})^+ < C < s_0$ for the call, and give a strategy that is an arbitrage if a call is sold at a price $p \ge s_0$. Here the market has the stock, the bond and the call, a third asset that is traded at the time $0$ only, and @def:bsm-arbitrage extends to this market.
:::

::: exercise exr:bsm-two-stocks {level=2}
Two stocks follow $dS^i = \mu_i S^i \, dt + \sigma_i S^i \, dB$ with the same Brownian motion $B$, for $i = 1, 2$, with $\sigma_i > 0$ and the market prices of risk $\theta_i = (\mu_i - r)/\sigma_i$. Suppose $\theta_1 > \theta_2$. Hold $1/(\sigma_1 S^1_t)$ shares of the first stock and $-1/(\sigma_2 S^2_t)$ of the second, with the rest in the bond and $V_0 = 0$. Show that the discounted value is $(\theta_1 - \theta_2) \int_0^t e^{-ru} \, du$, so that this is an arbitrage. Use the proof of @prop:bsm-discounted with two stocks.
:::

::: exercise exr:bsm-vega-limits {level=2}
Show that the put has the same vega as the call. Conclude that the put price is strictly increasing in $\sigma$, from $(K e^{-r \tau} - x)^+$ as $\sigma \to 0$ to $K e^{-r \tau}$ as $\sigma \to \infty$.
:::

::: exercise exr:bsm-implied-put {level=2}
Let $p$ be a put price with $(K e^{-r \tau} - x)^+ < p < K e^{-r \tau}$. Show that exactly one $\sigma$ gives this price, and that it is the implied volatility of the call price $p + x - K e^{-r \tau}$. Find the implied volatility of the put price $5.5735$ of Section 11.5.
:::

::: exercise exr:bsm-log-law {level=2}
Show that $\log S_T$ is normal with the mean $\log s_0 + (\mu - \frac12 \sigma^2) T$ under $\mathbb{P}$ and $\log s_0 + (r - \frac12 \sigma^2) T$ under $\mathbb{Q}$, with the variance $\sigma^2 T$ in both cases. Compute $\mathbb{P}(S_1 > 100)$ and $\mathbb{Q}(S_1 > 100)$ for $s_0 = 100$, $\mu = 0.1$, $r = 0.05$ and $\sigma = 0.2$.
:::

::: exercise exr:bsm-wrong-vol-gain {level=3}
A trader sells a call at the price $C^s$ computed with a volatility $s > \sigma$, while the stock has the volatility $\sigma$. (a) She hedges with the replicating strategy of @thm:bsm-pde for $\sigma$, started from $C^\sigma$, and puts $C^s - C^\sigma$ in the bond. Show that her profit at $T$ is $e^{rT}(C^s - C^\sigma) > 0$ almost surely. (b) She hedges as in @prop:bsm-wrong-volatility with $s$. Show that her profit is $\ge 0$ almost surely and that its discounted mean under $\mathbb{Q}$ is $C^s - C^\sigma$.
:::

::: exercise exr:bsm-incomplete {level=3}
Let $(B^1, B^2)$ be a Brownian motion in $\mathbb{R}^2$ with its usual filtration, and let the stock follow $dS = \mu S \, dt + \sigma S \, dB^1$. For each $\lambda \in \mathbb{R}$, let $\mathbb{Q}_\lambda$ have the density $\mathcal{E}(-\theta B^1 - \lambda B^2)_T$. Show that each $\mathbb{Q}_\lambda$ is an equivalent martingale measure. Show that $e^{-rT} \mathbb{E}_{\mathbb{Q}_\lambda} \mathbf{1}\{B^2_T > 0\} = e^{-rT} \Phi(-\lambda \sqrt T)$, and conclude that no self-financing strategy with a bounded value has the final value $\mathbf{1}\{B^2_T > 0\}$.
:::

::: exercise exr:bsm-bachelier {level=3}
In Bachelier's model with the rate $0$, $S_t = S_0 + a W_t$ with a constant $a > 0$ and a Brownian motion $W$ under $\mathbb{Q}$. Show that the call costs $\mathbb{E}_{\mathbb{Q}} (S_T - K)^+ = (S_0 - K) \Phi(b) + a \sqrt T \, \varphi(b)$ with $b = (S_0 - K)/(a \sqrt T)$, and that this is $a \sqrt T / \sqrt{2 \pi}$ at $K = S_0$. With $S_0 = 100$, $a = 20$ and $T = 1$, compare with @exr:bsm-zero-rate, and compute $\mathbb{Q}(S_1 < 0)$.
:::

::: exercise exr:bsm-american-call {level=4}
Let $r \ge 0$. An American call pays $(S_\varrho - K)^+$ at a stopping time $\varrho \le T$ that its holder chooses. Show that $\mathbb{E}_{\mathbb{Q}} e^{-r \varrho} (S_\varrho - K)^+ \le C$ for every such $\varrho$, where $C$ is the price of the European call. So it is never better to exercise early. Use @thm:ctm-optional-stopping for $\widetilde S$ and $e^{-r \varrho} K \ge e^{-rT} K$. Chapter 10 treats American options in general.
:::

::: exercise exr:bsm-compute {level=2 compute=true}
Estimate the call price of Section 11.1 from $10000$ draws of $S_1$ under $\mathbb{Q}$, first plainly and then with the control variate $e^{-rT} S_T - s_0$, whose mean is $0$. Report both estimates with their standard errors and the ratio of the variances. Then compute the standard deviation of the hedging error for $n = 12$, $52$ and $252$ dates, and check that it is close to a constant times $n^{-1/2}$.
:::

::: exercise exr:bsm-lean {level=2 lean=true}
Prove in Lean with Mathlib that $\max(s - k, 0) - \max(k - s, 0) = s - k$ for all real $s$ and $k$, the parity of the payoffs. Split into the cases $k \le s$ and $s \le k$ with `le_total`.
:::

## Talk about it

- The price of the call does not depend on $\mu$. Two traders who disagree about the mean return of the stock still agree on the price. What must they agree on, and why?
- The hedge of @thm:bsm-pde is rebalanced at every instant. The table of Section 11.6 shows the cost of rebalancing at $n$ dates only. What does a fee per trade add, and how should $n$ be chosen then?
- The market of Section 11.4 is complete because it has one stock for one Brownian motion. Which features of real markets break this, and what replaces the single price?
- Project: change `HedgePath` of `examples/P6/blackscholes` so that it hedges with the volatility $0.25$ while the stock has the volatility $0.2$. Check that the profit is positive on most paths, up to the error of rebalancing at $n$ dates. Then run it with `mu` equal to the rate, so that the paths follow $\mathbb{Q}$, and compare the mean profit over $10000$ paths with $e^{rT}(C^{0.25} - C^{0.2})$, as in @exr:bsm-wrong-vol-gain.
