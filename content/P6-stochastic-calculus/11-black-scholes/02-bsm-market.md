---
title: "The market"
---

Let $(\Omega, \mathcal{F}, \mathbb{P})$ be a complete probability space with a Brownian motion $B$ from $0$, let $\mathcal{N}$ be the family of its null sets, and let $(\mathcal{F}_t)$ be the Brownian filtration of $B$ (@def:mrep-brownian-filtration). We take $\mathcal{F} = \mathcal{F}_\infty$. This changes nothing: the space $(\Omega, \mathcal{F}_\infty, \mathbb{P})$ is complete with the same null sets, since $\mathcal{N} \subseteq \mathcal{F}_0$. By @thm:mrep-ito every set of $\mathcal{F}_0$ has probability $0$ or $1$, so every $\mathcal{F}_0$-measurable variable is constant almost surely.

The market has two assets. The bond is worth $e^{rt}$ at the time $t$, for a constant rate $r \in \mathbb{R}$. The stock is worth
$$ S_t = s_0 \exp\Big( \big( \mu - \tfrac12 \sigma^2 \big) t + \sigma B_t \Big) , $$ {#eq:bsm-stock}
with constants $s_0 > 0$, $\mu \in \mathbb{R}$ and $\sigma > 0$. By @prop:ssde-gbm this is the solution of $dS_t = \mu S_t \, dt + \sigma S_t \, dB_t$. Its discounted price is $\widetilde S_t = e^{-rt} S_t$.

An investor holds $\xi_t$ shares of the stock and $\psi_t$ units of the bond at the time $t$. Short positions are allowed, so $\xi_t$ and $\psi_t$ can be negative. For a progressive $\xi$ with $\int_0^T \xi_t^2 S_t^2 \, dt < \infty$ almost surely, we put
$$ \int_0^t \xi_u \, dS_u = \int_0^t \xi_u \sigma S_u \, dB_u + \int_0^t \xi_u \mu S_u \, du , \qquad \int_0^t \xi_u \, d\widetilde S_u = \int_0^t \xi_u \sigma \widetilde S_u \, dB_u + \int_0^t \xi_u (\mu - r) \widetilde S_u \, du $$ {#eq:bsm-gains}
for $t \le T$. The stochastic integrals exist by @eq:itoi-local-condition, since $\widetilde S_u \le S_u \max(1, e^{-rT})$, and the integrals in $du$ exist since $\int_0^T \lvert \xi_u \rvert S_u \, du \le (T \int_0^T \xi_u^2 S_u^2 \, du)^{1/2}$ by the inequality of Cauchy and Schwarz. For a locally bounded $\xi$ these are the integrals of @def:itoi-semimartingale-integral against $S$ and $\widetilde S$, by @eq:itoi-associativity and stopping, because $S = s_0 + \int \sigma S \, dB + \int \mu S \, du$ and, by the product rule, $\widetilde S = s_0 + \int \sigma \widetilde S \, dB + \int (\mu - r) \widetilde S \, du$.

::: definition def:bsm-self-financing (Self-financing strategy)
A strategy on $[0, T]$ is a pair $(\xi, \psi)$ of progressive processes with $\int_0^T \xi_t^2 S_t^2 \, dt < \infty$ and $\int_0^T \lvert \psi_t \rvert \, dt < \infty$ almost surely. Its value is $V_t = \xi_t S_t + \psi_t e^{rt}$. The strategy is self-financing if, almost surely, for all $t \le T$,
$$ V_t = V_0 + \int_0^t \xi_u \, dS_u + \int_0^t \psi_u r e^{ru} \, du . $$ {#eq:bsm-self-financing}
:::

Such a pair is a **self-financing strategy**. The change of its value comes only from the changes of the prices of the assets held, so no money is put in or taken out after the time $0$. The value $V_0 = \xi_0 s_0 + \psi_0$ is $\mathcal{F}_0$-measurable, so it is a constant, the cost of the strategy. By @eq:bsm-self-financing the value is continuous.

::: proposition prop:bsm-discounted (The discounted value)
Let $(\xi, \psi)$ be a strategy with the value $V$. Then $(\xi, \psi)$ is self-financing if and only if, almost surely, for all $t \le T$,
$$ \widetilde V_t := e^{-rt} V_t = V_0 + \int_0^t \xi_u \, d\widetilde S_u . $$ {#eq:bsm-discounted}
:::

::: proof
Let $X_t = V_0 + \int_0^t \xi_u \, dS_u + \int_0^t \psi_u r e^{ru} \, du$, the right side of @eq:bsm-self-financing. It is a continuous semimartingale with the local martingale part $\int \xi \sigma S \, dB$. The product rule (@thm:itof-product) for $e^{-rt}$, which has finite variation, and $X$ gives
$$ e^{-rt} X_t = V_0 + \int_0^t e^{-ru} \, dX_u - \int_0^t r e^{-ru} X_u \, du , $$
and $\int e^{-ru} \, dX_u$ has the martingale part $\int e^{-ru} \xi_u \sigma S_u \, dB_u = \int \xi_u \sigma \widetilde S_u \, dB_u$, by @eq:itoi-associativity and stopping. Collect the terms in $du$ and use $\xi_u S_u + \psi_u e^{ru} = V_u$:
$$ e^{-ru} \big( \xi_u \mu S_u + \psi_u r e^{ru} \big) - r e^{-ru} X_u = \xi_u (\mu - r) \widetilde S_u + r e^{-ru} (V_u - X_u) . $$
So, with $D_t = e^{-rt}(X_t - V_t)$,
$$ e^{-rt} X_t = V_0 + \int_0^t \xi_u \, d\widetilde S_u - r \int_0^t D_u \, du . $$ {#eq:bsm-discounted-proof}
If the strategy is self-financing, then $X = V$, so $D = 0$, and @eq:bsm-discounted-proof is @eq:bsm-discounted. Conversely, let @eq:bsm-discounted hold. Subtract it from @eq:bsm-discounted-proof: $D_t = -r \int_0^t D_u \, du$ for all $t \le T$, almost surely. On such a path $D$ is continuous, and $\frac{d}{dt}\big( e^{rt} \int_0^t D_u \, du \big) = e^{rt}(D_t + r \int_0^t D_u \, du) = 0$, so $\int_0^t D_u \, du = 0$ and $D_t = 0$ for all $t$. Thus $X = V$, which is @eq:bsm-self-financing.
:::

A strategy can lose without limit before it wins. In a fair game, a player who doubles the stake after each loss gains $1$ with probability $1$, but needs unbounded credit for it. In continuous time a strategy can try the same, and borrow more and more while the stock falls. To exclude such strategies, we bound the value from below.

::: definition def:bsm-arbitrage (Arbitrage opportunity)
A self-financing strategy is admissible if there is a constant $c \ge 0$ with $V_t \ge -c$ for all $t \le T$, almost surely. An arbitrage is an admissible strategy with
$$ V_0 = 0 , \qquad V_T \ge 0 \ \text{almost surely} , \qquad \mathbb{P}(V_T > 0) > 0 . $$
:::

Such a strategy is an **arbitrage opportunity**: it costs nothing, it cannot lose, and it can gain. A market in which prices are set by traders should have none, because every trader would use it and the prices would move.

::: example ex:bsm-borrow (Borrowing to buy the stock)
Take $\xi_t = 1$ and $\psi_t = -s_0$: buy one share with borrowed money. The value is $V_t = S_t - s_0 e^{rt}$, so $V_0 = 0$, and the strategy is self-financing because $dV_t = dS_t - s_0 r e^{rt} \, dt$, which is @eq:bsm-self-financing. It is admissible, since $V_t \ge -s_0 e^{rt} \ge -s_0 \max(1, e^{rT})$. But it is not an arbitrage: $V_T < 0$ when $S_T < s_0 e^{rT}$, which has positive probability since $\log S_T$ is normal.
:::

::: definition def:bsm-european-option (European option)
Let $h \colon (0, \infty) \to \mathbb{R}$ be Borel. The claim with the payoff $h$ pays $h(S_T)$ at the time $T$. The call with the strike $K > 0$ has $h(x) = (x - K)^+$, and the put has $h(x) = (K - x)^+$.
:::

Such a claim is a **European option**. It can be exercised only at $T$, and its payoff depends only on $S_T$. An American option can be exercised at any time before $T$; Chapter 10 treats problems of this kind, and @exr:bsm-american-call treats the American call.

::: check chk:bsm-market
1. Show that a strategy with constant $\xi$ and $\psi$ is self-financing.
2. A strategy holds one share on $[0, 1/2)$ and nothing on $[1/2, 1]$, with $\psi = 0$ and $T = 1$. Show that it is not self-financing.
:::
