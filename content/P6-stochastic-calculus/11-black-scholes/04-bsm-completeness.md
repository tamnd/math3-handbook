---
title: "Completeness"
---

A claim is an $\mathcal{F}_T$-measurable random variable $H$, paid at the time $T$. It can depend on the whole path of the stock, like $\max_{t \le T} S_t$. A self-financing strategy with $V_T = H$ almost surely replicates $H$.

::: definition def:bsm-complete-market (Complete market)
The market is complete if every claim $H$ with $\mathbb{E}_{\mathbb{Q}} H^2 < \infty$ is replicated by a self-financing strategy.
:::

A market with this property is a **complete market**. To prove that ours is one, we apply Itô's representation theorem under $\mathbb{Q}$ to the Brownian motion $W$ of @prop:bsm-emm. This needs $(\mathcal{F}_t)$ to be the Brownian filtration of $W$ on the space $(\Omega, \mathcal{F}_\infty, \mathbb{Q})$. It is. Since $\mathbb{Q} \sim \mathbb{P}$ on $\mathcal{F}_\infty$, the space $(\Omega, \mathcal{F}_\infty, \mathbb{Q})$ is complete and its null sets are the sets of $\mathcal{N}$. Since $\theta$ is a constant, $W_s = B_s + \theta (s \wedge T)$ and $B_s = W_s - \theta (s \wedge T)$, so $\sigma(W_s : s \le u) = \sigma(B_s : s \le u)$ for every $u$. So the two definitions of @def:mrep-brownian-filtration give the same $\mathcal{F}_t$. For a drift that depends on the path this argument fails, and the filtration of $W$ can be smaller.

::: theorem thm:bsm-complete (Every claim is replicated)
Let $H$ be a claim with $\mathbb{E}_{\mathbb{Q}} H^2 < \infty$. There is a self-financing strategy $(\xi, \psi)$ with $V_T = H$ almost surely and
$$ \widetilde V_t = \mathbb{E}_{\mathbb{Q}}\big[ e^{-rT} H \bigm| \mathcal{F}_t \big] \qquad (t \le T) . $$ {#eq:bsm-replicate}
So the market is complete.
:::

::: proof
Let $M_t = \mathbb{E}_{\mathbb{Q}}[e^{-rT} H \mid \mathcal{F}_t]$ for $t \ge 0$. It is a $\mathbb{Q}$-martingale by the tower rule (@thm:cexp-properties), and by @thm:ctm-cadlag we take a càdlàg version. By @thm:mrep-martingale under $\mathbb{Q}$, for the Brownian motion $W$ and its Brownian filtration, $M_0$ is a constant, $M$ is continuous, and there is a progressive $K$ with $\int_0^T K_t^2 \, dt < \infty$ and
$$ M_t = M_0 + \int_0^t K_u \, dW_u \qquad (t \ge 0) . $$
Put, for $t \le T$,
$$ \xi_t = \frac{K_t}{\sigma \widetilde S_t} , \qquad \psi_t = M_t - \xi_t \widetilde S_t . $$
Both are progressive, as $\widetilde S$ is continuous and positive. They form a strategy: $\int_0^T \xi_t^2 S_t^2 \, dt = \sigma^{-2} \int_0^T e^{2rt} K_t^2 \, dt < \infty$, and $\int_0^T \lvert \psi_t \rvert \, dt \le T \max_{t \le T} \lvert M_t \rvert + \sigma^{-1} \int_0^T \lvert K_t \rvert \, dt < \infty$, since $M$ is continuous and $\int_0^T \lvert K_t \rvert \, dt \le (T \int_0^T K_t^2 \, dt)^{1/2}$. The value is $V_t = \xi_t S_t + \psi_t e^{rt} = e^{rt}(\xi_t \widetilde S_t + \psi_t) = e^{rt} M_t$, so $\widetilde V = M$ on $[0, T]$. By part 2 of @prop:bsm-emm,
$$ \int_0^t \xi_u \, d\widetilde S_u = \int_0^t \xi_u \sigma \widetilde S_u \, dW_u = \int_0^t K_u \, dW_u = M_t - M_0 \qquad (t \le T) , $$
almost surely under $\mathbb{Q}$, hence under $\mathbb{P}$. So $\widetilde V_t = V_0 + \int_0^t \xi \, d\widetilde S$, and the strategy is self-financing by @prop:bsm-discounted. Finally $e^{-rT} H$ is $\mathcal{F}_T$-measurable, so $M_T = e^{-rT} H$ and $V_T = H$.
:::

::: corollary cor:bsm-price (The price of a claim)
Let $H$ be a claim with $\mathbb{E}_{\mathbb{Q}} H^2 < \infty$ and $H \ge -c$ for a constant $c \ge 0$.

1. The strategy of @thm:bsm-complete is admissible, and its value is $V_t = e^{-r(T - t)} \, \mathbb{E}_{\mathbb{Q}}[H \mid \mathcal{F}_t]$.
2. Every admissible strategy with $V'_T \ge H$ almost surely has $V'_0 \ge e^{-rT} \, \mathbb{E}_{\mathbb{Q}} H$.
:::

::: proof
1. The value formula is @eq:bsm-replicate. Since $H \ge -c$, $V_t \ge -c e^{-r(T - t)} \ge -c \max(1, e^{-rT})$.

2. As in the proof of @thm:bsm-no-arbitrage, $\widetilde V'$ is a continuous $\mathbb{Q}$-local martingale bounded below, hence a $\mathbb{Q}$-supermartingale, and $V'_0 = \widetilde V'_0 \ge \mathbb{E}_{\mathbb{Q}} \widetilde V'_T \ge e^{-rT} \, \mathbb{E}_{\mathbb{Q}} H$.
:::

So $V_0 = e^{-rT} \, \mathbb{E}_{\mathbb{Q}} H$ is the least cost of an admissible strategy that covers $H$, and the replicating strategy attains it. This is the price of $H$. If a seller gets $p > V_0$ for the claim, she runs the replicating strategy with $V_0$ and puts $p - V_0$ in the bond. At $T$ she pays $H$ and keeps $(p - V_0) e^{rT} > 0$, without risk. If $H$ is also bounded above, then $-H$ satisfies the same conditions, and a buyer who pays $p < V_0$ gains in the same way. The price does not depend on $\mu$, because $\mathbb{Q}$ does not: by @eq:bsm-stock-q the law of $S$ under $\mathbb{Q}$ involves only $s_0$, $r$ and $\sigma$.

::: proposition prop:bsm-unique-emm (The martingale measure is unique)
Every equivalent martingale measure $\mathbb{Q}'$ is equal to $\mathbb{Q}$ on $\mathcal{F}_T$.
:::

::: proof
Let $Z'$ be the density process of $\mathbb{Q}'$ on $[0, T]$ (@def:girs-density-process), with $Z'_T = d\mathbb{Q}'/d\mathbb{P}$, and put $Z'_t = Z'_T$ for $t > T$. It is a $\mathbb{P}$-martingale with càdlàg paths, so by @thm:mrep-martingale it is continuous, with $Z'_0 = \mathbb{E} Z'_T = 1$. By @prop:girs-exponential-form, $Z' > 0$ on $[0, T]$ and $Z' = \mathcal{E}(L')$ with $L' = \int (Z')^{-1} \, dZ'$. By @thm:mrep-martingale again, $Z' = 1 + \int H' \, dB$ for a progressive $H'$, so $L' = \int \lambda \, dB$ with $\lambda = H'/Z'$, by @eq:itoi-associativity and stopping, and $dZ' = Z' \lambda \, dB$.

Since $\widetilde S$ is a $\mathbb{Q}'$-martingale on $[0, T]$, the product $\widetilde S Z'$ is a $\mathbb{P}$-martingale on $[0, T]$, by the criterion after @prop:girs-bayes. The product rule (@thm:itof-product) with $d\widetilde S = \sigma \widetilde S \, dB + (\mu - r) \widetilde S \, dt$ and $d\langle \widetilde S, Z' \rangle = \sigma \widetilde S Z' \lambda \, dt$ gives
$$ \widetilde S_t Z'_t = s_0 + \int_0^t \big( \widetilde S_u Z'_u \lambda_u + Z'_u \sigma \widetilde S_u \big) dB_u + \int_0^t Z'_u \widetilde S_u (\mu - r + \sigma \lambda_u) \, du . $$
The last integral is the difference of two continuous $\mathbb{P}$-local martingales on $[0, T]$, and it has finite variation. By @thm:qvs-fv-constant it is $0$ for all $t \le T$. So almost surely $Z'_u \widetilde S_u (\mu - r + \sigma \lambda_u) = 0$ for almost every $u \le T$, and since $Z' \widetilde S > 0$, $\lambda_u = -\theta$ for almost every $u \le T$. Then $\langle L' - (-\theta B) \rangle_T = \int_0^T (\lambda_u + \theta)^2 \, du = 0$, and by @cor:qvs-bracket-zero $L'_t = -\theta B_t$ for $t \le T$. So $Z'_T = \mathcal{E}(-\theta B)_T = d\mathbb{Q}/d\mathbb{P}$, and $\mathbb{Q}' = \mathbb{Q}$ on $\mathcal{F}_T$.
:::

The two halves of this section fit together. The market is complete because there is one source of noise, $B$, and one risky asset to hedge it; the martingale measure is unique for the same reason. With two independent Brownian motions and one stock, the market is not complete and there are infinitely many martingale measures (@exr:bsm-incomplete).

::: check chk:bsm-completeness
1. Find the replicating strategy and the price of the claim $H = S_T$.
2. Why does the proof of @thm:bsm-complete need @thm:mrep-martingale under $\mathbb{Q}$ and not under $\mathbb{P}$?
:::
