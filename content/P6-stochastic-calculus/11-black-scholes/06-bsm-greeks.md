---
title: "The Greeks"
---

A trader who has sold an option wants to know how its price moves when the stock, the time or the volatility moves. The derivatives of the price answer this, and each has a Greek letter.

::: definition def:bsm-greeks (Greeks)
Let $v(t, x)$ be the price of a claim at the time $t$ with $S_t = x$, computed with the volatility $\sigma$. Its delta, gamma, theta and vega are
$$ \Delta = \partial_x v , \qquad \Gamma = \partial_{xx} v , \qquad \Theta = \partial_t v , \qquad \nu = \partial_\sigma v . $$
:::

Together they are the **option Greeks**. By @thm:bsm-pde the delta is the number of shares in the replicating strategy, and @eq:bsm-pde reads $\Theta + \frac12 \sigma^2 x^2 \Gamma + r x \Delta - r v = 0$.

::: proposition prop:bsm-greeks (The Greeks of the call)
For the call of @thm:bsm-formula, with $\tau = T - t > 0$,
$$ \Delta = \Phi(d_1) , \quad \Gamma = \frac{\varphi(d_1)}{x \sigma \sqrt \tau} , \quad \nu = x \varphi(d_1) \sqrt \tau , \quad \Theta = -\frac{x \varphi(d_1) \sigma}{2 \sqrt \tau} - r K e^{-r \tau} \Phi(d_2) . $$ {#eq:bsm-greeks}
:::

::: proof
First, $x \varphi(d_1) = K e^{-r \tau} \varphi(d_2)$. Indeed, $d_1^2 - d_2^2 = (d_1 - d_2)(d_1 + d_2) = \sigma \sqrt \tau (2 d_1 - \sigma \sqrt \tau) = 2 \log(x/K) + 2 r \tau$, so $\varphi(d_2)/\varphi(d_1) = e^{(d_1^2 - d_2^2)/2} = x e^{r \tau}/K$.

Let $y$ be one of $x$, $\sigma$ and $t$. Differentiating @eq:bsm-formula gives
$$ \partial_y C = x \varphi(d_1) \, \partial_y d_1 - K e^{-r \tau} \varphi(d_2) \, \partial_y d_2 + R_y = x \varphi(d_1) \, \partial_y (d_1 - d_2) + R_y , $$
where $R_y$ collects the derivatives of the factors $x$ and $K e^{-r \tau}$: $R_x = \Phi(d_1)$, $R_\sigma = 0$ and $R_t = -r K e^{-r \tau} \Phi(d_2)$. Since $d_1 - d_2 = \sigma \sqrt{T - t}$, $\partial_x(d_1 - d_2) = 0$, $\partial_\sigma (d_1 - d_2) = \sqrt \tau$ and $\partial_t (d_1 - d_2) = -\sigma/(2 \sqrt \tau)$. This gives $\Delta$, $\nu$ and $\Theta$. Then $\Gamma = \partial_x \Phi(d_1) = \varphi(d_1) \partial_x d_1 = \varphi(d_1)/(x \sigma \sqrt \tau)$.
:::

::: example ex:bsm-greeks (The Greeks of the call of Section 11.1)
With $x = K = 100$, $\tau = 1$, $r = 0.05$ and $\sigma = 0.2$, $d_1 = 0.35$ and $\varphi(0.35) = 0.37524$. So $\Delta = \Phi(0.35) = 0.6368$, $\Gamma = 0.37524/20 = 0.01876$, $\nu = 37.524$ and $\Theta = -3.7524 - 0.05 \cdot 95.123 \cdot 0.55962 = -6.414$. The equation holds: $\Theta + \frac12 \cdot 0.04 \cdot 10^4 \cdot \Gamma + 0.05 \cdot 100 \cdot \Delta - 0.05 \cdot 10.4506 = 0$, up to the rounding. The trader who sold the call holds $0.6368$ shares. If the stock rises by $1$, the call gains about $0.64$. If the volatility rises from $0.20$ to $0.21$, it gains about $0.38$. One day of time costs it about $6.414/365 = 0.018$.
:::

@fig:bsm-greeks shows $\Delta$ and $\Gamma$. As the maturity comes near, the delta tends to the step $\mathbf{1}\{x > K\}$, and the gamma concentrates at the strike.

::: figure fig:bsm-greeks {fig=p6-bsm-greeks width=0.95}
(a) The delta $\Phi(d_1)$ of the call with the strike $100$ against the stock price from $60$ to $140$, for $T = 1$ (solid) and $T = 0.1$ (dashed), with $r = 0.05$ and $\sigma = 0.2$. Both rise from near $0$ to near $1$, and the curve for $T = 0.1$ is steeper. (b) The gamma for the same two maturities. Each has one peak: the peak for $T = 1$ is low and wide, at about $90$, and the peak for $T = 0.1$ is near the strike, about three times higher and much narrower.
:::

The hedge of @thm:bsm-pde needs the true volatility $\sigma$. A trader who does not know it uses another number $s > 0$: she sells the claim at the price $u(0, s_0)$ computed with $s$ and holds $\partial_x u(t, S_t)$ shares. The next result computes her gain or loss.

::: proposition prop:bsm-wrong-volatility (A hedge with the wrong volatility)
Let $h$ be convex on $(0, \infty)$ and Lipschitz with the constant $L$, for example a call or a put. Let $s > 0$, let $u$ be the function @eq:bsm-price-function with $s$ in place of $\sigma$, and let $\Gamma^s_t = \partial_{xx} u(t, S_t)$. The strategy with $V_0 = u(0, s_0)$, $\xi_t = \partial_x u(t, S_t)$ for $t < T$ and $\widetilde V_t = V_0 + \int_0^t \xi \, d\widetilde S$ is self-financing, and
$$ V_T - h(S_T) = \frac12 \int_0^T e^{r(T - t)} \, \Gamma^s_t \, S_t^2 \, (s^2 - \sigma^2) \, dt \qquad \text{almost surely} . $$ {#eq:bsm-wrong-volatility}
Here $\Gamma^s_t \ge 0$. So a hedge with a volatility above the true one gains, and one below it loses, unless $h$ is affine.
:::

::: proof
Let $Y$ be as in the proof of @thm:bsm-pde with $s$ in place of $\sigma$. Then $u(t, x) = e^{-r \tau} \, \mathbb{E} h(x e^Y)$, and $\lvert h(x e^Y) - h(x' e^Y) \rvert \le L \lvert x - x' \rvert e^Y$ with $\mathbb{E} e^Y = e^{r \tau}$, so $\lvert \partial_x u \rvert \le L$. Thus $\int_0^T \xi_t^2 S_t^2 \, dt \le L^2 T \max_{t \le T} S_t^2 < \infty$, and with $\psi_t = \widetilde V_t - \xi_t \widetilde S_t$, @prop:bsm-discounted shows that the strategy is self-financing. For each $y$, $x \mapsto h(x e^y)$ is convex, so the mean $u(t, \cdot)$ is convex and $\partial_{xx} u \ge 0$.

The function $u$ solves @eq:bsm-pde with $s$ in place of $\sigma$. Itô's formula (@cor:itof-time) under $\mathbb{P}$, with $d\langle S \rangle = \sigma^2 S^2 \, dt$, gives for $t < T$, as in the proof of @thm:bsm-pde,
$$ e^{-rt} u(t, S_t) = u(0, s_0) + \int_0^t \partial_x u \, d\widetilde S + \int_0^t e^{-rq} \Big( \partial_t u - r u + r S_q \partial_x u + \frac12 \sigma^2 S_q^2 \partial_{xx} u \Big) dq , $$
with $u$ and its derivatives at $(q, S_q)$. By the equation for $u$, the last integrand is $\frac12 e^{-rq} (\sigma^2 - s^2) S_q^2 \partial_{xx} u$. Subtract this from $\widetilde V_t$:
$$ \widetilde V_t - e^{-rt} u(t, S_t) = \frac12 \int_0^t e^{-rq} \, \Gamma^s_q \, S_q^2 \, (s^2 - \sigma^2) \, dq \qquad (t < T) . $$
Let $t \to T$. The left side tends to $\widetilde V_T - e^{-rT} h(S_T)$, by the continuity of $\widetilde V$ and part 1 of @thm:bsm-pde. The integrand on the right has the sign of $s^2 - \sigma^2$ for all $q$, so the integrals converge to the integral over $[0, T]$ by @thm:mct-monotone. Multiply by $e^{rT}$.
:::

The gain or the loss is largest where the gamma is large, that is, near the strike close to the maturity. A trader who sells options and hedges them with a volatility above the one that the stock shows makes a profit almost surely, at the cost of a higher price for the buyer (@exr:bsm-wrong-vol-gain). El Karoui, Jeanblanc-Picqué and Shreve study this formula and the robustness of the hedge for volatilities that are random [@elkarouijeanblancshreve1998].

A real hedge is rebalanced only at finitely many dates. At each date $t_i = iT/n$ it holds the delta $\partial_x v(t_i, S_{t_i})$ until the next date and keeps the rest of the value in the bond.

::: algorithm alg:bsm-hedge (A delta hedge in discrete time)
The function `HedgePath` of `examples/P6/blackscholes` follows one path of the stock under $\mathbb{P}$ with the mean return `mu`, from the value `value[0]`, the price of the call. Between two dates the stock moves by an exact step of @eq:bsm-stock.

```go file=examples/P6/blackscholes/blackscholes.go region=hedge
for i := 0; i < n; i++ {
    delta, _, _, _ := Greeks(stock[i], k, t-float64(i)*h, r, sigma)
    bond := value[i] - delta*stock[i]
    stock[i+1] = stock[i] * math.Exp((mu-sigma*sigma/2)*h+sigma*math.Sqrt(h)*src.Normal())
    value[i+1] = delta*stock[i+1] + bond*math.Exp(r*h)
    if i+1 < n {
        price[i+1] = Call(stock[i+1], k, t-float64(i+1)*h, r, sigma)
    } else {
        price[n] = math.Max(stock[n]-k, 0)
    }
}
```
:::

::: example ex:bsm-hedge-path (One hedged path)
With the seed $1105$, $\mu = 0.1$ and $252$ dates, the call of Section 11.1 is hedged along one path. The stock ends at $S_1 = 86.6511$, so the call pays $0$, and the portfolio ends at $V_1 = 0.3423$ (@fig:bsm-hedge). Over $10000$ paths, with the seeds $1102$, $1103$ and $1104$ for $12$, $52$ and $252$ dates, the error $V_T - (S_T - K)^+$ has the mean and the standard deviation below; the mean is $0$ within two standard errors.

| dates $n$ | mean (standard error) | standard deviation | standard deviation times $\sqrt n$ |
|---|---|---|---|
| $12$ | $-0.0032$ $(0.0187)$ | $1.8652$ | $6.461$ |
| $52$ | $-0.0111$ $(0.0093)$ | $0.9270$ | $6.685$ |
| $252$ | $0.0012$ $(0.0044)$ | $0.4392$ | $6.973$ |

The standard deviation falls like $n^{-1/2}$, so halving the error needs four times as many dates (@fig:bsm-hedging-error).
:::

::: figure fig:bsm-hedge {fig=p6-bsm-hedge width=0.95}
(a) One path of the stock under $\mathbb{P}$ on $[0, 1]$ with $252$ dates (seed $1105$), from $100$ to $86.6511$, and the strike $100$ (dashed). (b) The value $V_t$ of the delta hedge (solid) and the price $v(t, S_t)$ of the call (dashed) along the same path. The two curves are close all the time and end near $0$: $V_1 = 0.3423$ and the payoff is $0$.
:::

::: figure fig:bsm-hedging-error {fig=p6-bsm-hedging-error width=0.95}
Histograms of the hedging error $V_T - (S_T - K)^+$ over $10000$ paths for (a) $12$, (b) $52$ and (c) $252$ dates, with the same horizontal scale from $-6$ to $6$. Each histogram is centred near $0$, and the spread shrinks from the standard deviation $1.87$ to $0.93$ and $0.44$. The $59$ errors for $12$ dates and the $2$ errors for $52$ dates that are outside $[-6, 6]$ are not shown.
:::

::: check chk:bsm-greeks
1. Show that the gamma and the vega of a call satisfy $\nu = \sigma \tau x^2 \Gamma$, and check it with the numbers of @ex:bsm-greeks.
2. In @eq:bsm-wrong-volatility take $s = \sigma$. What does the formula say?
:::
