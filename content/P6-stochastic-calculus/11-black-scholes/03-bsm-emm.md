---
title: "The martingale measure"
---

Under $\mathbb{P}$ the discounted stock satisfies $d\widetilde S_t = \sigma \widetilde S_t (dB_t + \theta \, dt)$ with $\theta = (\mu - r)/\sigma$. The number $\theta$ is the market price of risk: the extra return $\mu - r$ of the stock over the bond per unit of volatility. If $\theta \ne 0$ then $\widetilde S$ is not a martingale under $\mathbb{P}$. Girsanov's theorem removes the drift $\theta$ by a change of measure.

::: proposition prop:bsm-emm (The martingale measure)
Let $L = -\theta B^T$, with the stochastic exponential $\mathcal{E}(L)$ of @thm:itof-exponential, and let $\mathbb{Q}$ be the probability on $\mathcal{F}_\infty$ with
$$ \frac{d\mathbb{Q}}{d\mathbb{P}} = \mathcal{E}(L)_T = \exp\Big( -\theta B_T - \frac{\theta^2 T}{2} \Big) . $$ {#eq:bsm-density}

1. $\mathbb{Q} \sim \mathbb{P}$ on $\mathcal{F}_\infty$, the process $W_t = B_t + \theta (t \wedge T)$ is an $(\mathcal{F}_t)$ Brownian motion under $\mathbb{Q}$, and for $t \le T$
$$ \widetilde S_t = s_0 \exp\Big( \sigma W_t - \frac{\sigma^2 t}{2} \Big) , \qquad S_t = s_0 \exp\Big( \big( r - \tfrac12 \sigma^2 \big) t + \sigma W_t \Big) . $$ {#eq:bsm-stock-q}
So $\widetilde S$ is a $\mathbb{Q}$-martingale on $[0, T]$.
2. Let $\xi$ be progressive with $\int_0^T \xi_t^2 S_t^2 \, dt < \infty$ almost surely, and $G_t = \int_0^{t \wedge T} \xi_u \, d\widetilde S_u$ as in @eq:bsm-gains. Then $G$ is a continuous $\mathbb{Q}$-local martingale, and it is the integral $\int_0^t \mathbf{1}_{[0, T]}(u) \, \xi_u \sigma \widetilde S_u \, dW_u$ computed under $\mathbb{Q}$.
:::

::: proof
1. By @prop:itof-exp-bm, $\mathbb{E} \, \mathcal{E}(L)_T = \mathbb{E} \, \mathcal{E}(-\theta B)_T = 1$. Part 1 of @thm:girs-girsanov gives $\mathbb{Q} \sim \mathbb{P}$ on $\mathcal{F}_\infty$, and @cor:girs-brownian with the constant integrand $-\theta$ shows that $W_t = B_t - \int_0^{t \wedge T} (-\theta) \, ds$ is an $(\mathcal{F}_t)$ Brownian motion under $\mathbb{Q}$. For $t \le T$, $\sigma B_t + (\mu - r) t = \sigma (B_t + \theta t) = \sigma W_t$, and @eq:bsm-stock gives @eq:bsm-stock-q. By @prop:itof-exp-bm for the $\mathbb{Q}$-Brownian motion $W$, $\widetilde S_t = s_0 \, \mathcal{E}(\sigma W)_t$ is a $\mathbb{Q}$-martingale on $[0, T]$.

2. Let $\eta_u = \mathbf{1}_{[0, T]}(u) \, \xi_u \sigma \widetilde S_u$, and $M = \int \eta \, dB$, a continuous $\mathbb{P}$-local martingale. By @prop:itoi-stopping, $\langle M, L \rangle_t = -\theta \int_0^t \eta_u \, du$ and $\langle B, L \rangle_t = -\theta (t \wedge T)$. Since $\theta \sigma = \mu - r$, part 2 of @thm:girs-girsanov says that
$$ M - \langle M, L \rangle^T = \int_0^{\cdot} \eta_u \, dB_u + \int_0^{\cdot} \mathbf{1}_{[0, T]}(u) \, \xi_u (\mu - r) \widetilde S_u \, du = G $$
is a continuous $\mathbb{Q}$-local martingale. In the same way $W = B - \langle B, L \rangle^T$. Part 3 of @thm:girs-girsanov computes the brackets under $\mathbb{Q}$ from those under $\mathbb{P}$:
$$ \langle G \rangle^{\mathbb{Q}}_t = \langle M \rangle_t = \int_0^t \eta_u^2 \, du , \qquad \langle G, W \rangle^{\mathbb{Q}}_t = \langle M, B \rangle_t = \int_0^t \eta_u \, du . $$
Now let $I = \int \eta \, dW$ under $\mathbb{Q}$. It exists since $\int_0^t \eta_u^2 \, du < \infty$ almost surely under $\mathbb{P}$, hence under $\mathbb{Q}$. By @prop:itoi-stopping under $\mathbb{Q}$, $\langle I \rangle^{\mathbb{Q}} = \int \eta^2 \, du$ and $\langle G, I \rangle^{\mathbb{Q}} = \int \eta \, d\langle G, W \rangle^{\mathbb{Q}} = \int \eta^2 \, du$. So
$$ \langle G - I \rangle^{\mathbb{Q}} = \langle G \rangle^{\mathbb{Q}} - 2 \langle G, I \rangle^{\mathbb{Q}} + \langle I \rangle^{\mathbb{Q}} = 0 , $$
and @cor:qvs-bracket-zero under $\mathbb{Q}$ gives $G - I = G_0 - I_0 = 0$.
:::

Part 4 of @thm:girs-girsanov would give part 2 at once for a continuous $\xi$. A hedge built from Itô's representation theorem need not be continuous, which is why part 2 uses the brackets.

::: definition def:bsm-equivalent-martingale-measure (Equivalent martingale measure)
A probability $\mathbb{Q}'$ on $\mathcal{F}_T$ is an equivalent martingale measure if $\mathbb{Q}' \sim \mathbb{P}$ on $\mathcal{F}_T$ and $(\widetilde S_t)_{t \le T}$ is a $\mathbb{Q}'$-martingale.
:::

Such a $\mathbb{Q}'$ is an **equivalent martingale measure**, or a risk-neutral measure. By @thm:radn-radon-nikodym it has a density $d\mathbb{Q}'/d\mathbb{P}$ on $\mathcal{F}_T$, which is positive almost surely. By @prop:bsm-emm the measure $\mathbb{Q}$ of @eq:bsm-density, restricted to $\mathcal{F}_T$, is one. Section 11.4 proves that it is the only one.

::: example ex:bsm-mean-q (The stock under the two measures)
With $s_0 = 100$, $\mu = 0.1$, $r = 0.05$ and $\sigma = 0.2$, $\theta = 0.25$. Under $\mathbb{P}$, $\log S_1$ is normal with the mean $\log 100 + 0.08$ and the variance $0.04$, and $\mathbb{E} S_1 = 100 e^{0.1} = 110.52$. Under $\mathbb{Q}$, by @eq:bsm-stock-q, $\log S_1$ is normal with the mean $\log 100 + 0.03$ and the same variance, and $\mathbb{E}_{\mathbb{Q}} S_1 = 100 e^{0.05} = 105.13$. The two laws differ by a shift of $\log S_1$ by $\mu - r = 0.05$. Under $\mathbb{Q}$ the stock earns on average what the bond earns, so that $\mathbb{E}_{\mathbb{Q}} \widetilde S_1 = 100$. @fig:bsm-paths and @fig:bsm-densities show both laws.
:::

::: figure fig:bsm-paths {fig=p6-bsm-paths width=0.95}
(a) Twenty paths of the stock under $\mathbb{P}$ on $[0, 1]$ from $100$, with $\mu = 0.1$ and $\sigma = 0.2$, and the mean $100 e^{0.1 t}$ (dashed). (b) The paths under $\mathbb{Q}$ made from the same normal increments, with the rate $r = 0.05$ in place of $\mu$, and the mean $100 e^{0.05 t}$ (dashed). Each path of (b) lies below the matching path of (a), by the factor $e^{-0.05 t}$.
:::

::: figure fig:bsm-densities {fig=p6-bsm-densities width=0.95}
The densities of $S_1$ under $\mathbb{P}$ (solid) and under $\mathbb{Q}$ (dashed), on the prices from $50$ to $200$, with the means $110.52$ and $105.13$ marked by vertical lines. The density under $\mathbb{Q}$ is the density under $\mathbb{P}$ compressed toward $0$ by the factor $e^{-0.05}$, so it lies to the left and its peak is a little higher.
:::

::: theorem thm:bsm-no-arbitrage (No arbitrage)
The market has no arbitrage opportunity.
:::

::: proof
Let $(\xi, \psi)$ be admissible with $V_0 = 0$ and $V_T \ge 0$, and let $V_t \ge -c$ with $c \ge 0$. By @prop:bsm-discounted, $\widetilde V_t = G_t$ for $t \le T$, with $G$ as in @prop:bsm-emm. Extend $\widetilde V$ past $T$ by $\widetilde V_t = G_t = G_T$. By part 2 of @prop:bsm-emm, $\widetilde V$ is a continuous $\mathbb{Q}$-local martingale, and $\widetilde V_t \ge -c \max(1, e^{-rT})$ for all $t$. By part 2 of @prop:qvs-supermartingale it is a $\mathbb{Q}$-supermartingale, so $\mathbb{E}_{\mathbb{Q}} \widetilde V_T \le \widetilde V_0 = 0$. But $\widetilde V_T = e^{-rT} V_T \ge 0$. So $\widetilde V_T = 0$ almost surely under $\mathbb{Q}$, hence under $\mathbb{P}$, and $\mathbb{P}(V_T > 0) = 0$.
:::

The proof used only that $\mathbb{Q}$ is an equivalent measure under which discounted gains are local martingales. This is the easy half of a general principle: a market with an equivalent martingale measure has no arbitrage. The converse needs more care, and Section 11.7 states it.

::: check chk:bsm-emm
1. Show that $\mathbb{E}_{\mathbb{Q}} S_t = s_0 e^{rt}$ for $t \le T$, and compute $\mathbb{E} S_t$ under $\mathbb{P}$.
2. In the proof of @thm:bsm-no-arbitrage, where is the lower bound $V_t \ge -c$ used?
:::
