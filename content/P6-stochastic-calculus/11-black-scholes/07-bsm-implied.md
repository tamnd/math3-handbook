---
title: "Implied volatility"
---

The formula @eq:bsm-formula has one input that the market does not show: the volatility $\sigma$. The rate, the stock price, the strike and the maturity are known. So traders turn the formula around and quote a call by the volatility that gives its price.

::: proposition prop:bsm-implied-unique (The implied volatility exists and is unique)
Fix $x > 0$, $K > 0$, $\tau > 0$ and $r$, and let $c(\sigma)$ be the call price @eq:bsm-formula as a function of $\sigma > 0$. Then $c$ is continuous and strictly increasing, $c(\sigma) \to (x - K e^{-r \tau})^+$ as $\sigma \to 0$, and $c(\sigma) \to x$ as $\sigma \to \infty$. So for each price $p$ with $(x - K e^{-r \tau})^+ < p < x$ there is exactly one $\sigma > 0$ with $c(\sigma) = p$.
:::

::: proof
By @prop:bsm-greeks, $c'(\sigma) = \nu = x \varphi(d_1) \sqrt \tau > 0$, so $c$ is continuous and strictly increasing. Write $a = \log(x/K) + r \tau$, so that $d_{1,2} = a/(\sigma \sqrt \tau) \pm \frac12 \sigma \sqrt \tau$.

As $\sigma \to \infty$, $d_1 \to \infty$ and $d_2 \to -\infty$, so $c \to x \cdot 1 - K e^{-r \tau} \cdot 0 = x$. As $\sigma \to 0$ there are three cases.

1. If $a > 0$, then $d_1, d_2 \to \infty$ and $c \to x - K e^{-r \tau}$, which is positive since $a > 0$ means $x > K e^{-r \tau}$.
2. If $a < 0$, then $d_1, d_2 \to -\infty$ and $c \to 0$, and here $x - K e^{-r \tau} < 0$.
3. If $a = 0$, then $d_1, d_2 \to 0$ and $c \to \frac12 (x - K e^{-r \tau}) = 0$.

In each case the limit is $(x - K e^{-r \tau})^+$. The intermediate value theorem gives a solution of $c(\sigma) = p$, and strict monotonicity makes it unique.
:::

::: definition def:bsm-implied-volatility (Implied volatility)
For a call with the price $p$ in the range of @prop:bsm-implied-unique, the $\sigma$ with $c(\sigma) = p$ is its implied volatility.
:::

This $\sigma$ is the **implied volatility** of the price. The range is not a restriction in practice: a call price outside it would give an arbitrage, since the call is worth less than the stock and more than the forward $x - K e^{-r \tau}$ (@exr:bsm-forward).

::: algorithm alg:bsm-implied (Implied volatility)
The function `ImpliedVol` of `examples/P6/blackscholes` first doubles an upper bound `hi` until the price lies in $[c(\mathtt{lo}), c(\mathtt{hi})]$. Then it takes Newton steps $\sigma - (c(\sigma) - p)/\nu$ and keeps the bracket; a step that leaves the bracket is replaced by its midpoint.

```go file=examples/P6/blackscholes/blackscholes.go region=implied
for i := 0; i < 100 && hi-lo > 1e-15; i++ {
    c := Call(s, k, t, r, sigma)
    if c > price {
        hi = sigma
    } else {
        lo = sigma
    }
    _, _, vega, _ := Greeks(s, k, t, r, sigma)
    next := sigma - (c-price)/vega
    if !(next > lo && next < hi) {
        next = 0.5 * (lo + hi)
    }
    if math.Abs(next-sigma) < 1e-14 {
        return next
    }
    sigma = next
}
```
:::

For the price $10.4506$ of Section 11.1 it returns $0.2$. If the market followed @eq:bsm-stock, all calls on the stock would have the same implied volatility. Real markets show a curve in the strike, the smile or skew, and the curve changes with the maturity. A model that fits all calls at once lets the volatility depend on the time and the price.

::: definition def:bsm-local-volatility (Local volatility)
Let $\sigma(t, x) > 0$ be a function such that the equation
$$ dS_t = r S_t \, dt + \sigma(t, S_t) S_t \, dW_t , \qquad S_0 = s_0 , $$ {#eq:bsm-local-volatility}
with a Brownian motion $W$ under $\mathbb{Q}$ has a solution that is unique in law. Then $\sigma(t, x)$ is a **local volatility**, and the price of a call is $C(T, K) = e^{-rT} \, \mathbb{E}_{\mathbb{Q}} (S_T - K)^+$.
:::

Dupire found that the call prices for all strikes and maturities give the function back. Assume that the law of $S_T$ has a density for each $T > 0$ and that $C$ is in $C^{1,2}$ in $(T, K)$ on $(0, \infty)^2$. This holds, for example, when $\sigma$ is bounded and bounded away from $0$ and $(t, y) \mapsto \sigma(t, e^y)$ is smooth with bounded derivatives. Then the prices satisfy the forward equation
$$ \partial_T C = \frac12 \sigma(T, K)^2 K^2 \, \partial_{KK} C - r K \, \partial_K C , \qquad C(0, K) = (s_0 - K)^+ , $$ {#eq:bsm-dupire}
in the variables $T$ and $K$, and so
$$ \sigma(T, K)^2 = \frac{2 \big( \partial_T C + r K \, \partial_K C \big)}{K^2 \, \partial_{KK} C} $$
wherever $\partial_{KK} C > 0$ [@dupire1994]. We state this and do not prove it.

::: example ex:bsm-cev (A skew from a local volatility)
Take $\sigma(x) = 0.2 \sqrt{100/x}$, so that $\sigma(x) x = 2 \sqrt x$ and $\sigma(100) = 0.2$, with $s_0 = 100$, $r = 0.05$ and $T = 1$. The equation $dS = r S \, dt + 2 \sqrt{\lvert S \rvert} \, dW$ has a unique strong solution, by the theorem of Yamada and Watanabe and its consequences [@karatzasshreve1991, Chapter 5]. We use the model only for numbers; the program stops a path that reaches $0$. The program solves @eq:bsm-dupire on the strikes from $0$ to $300$ with $600$ cells and $10000$ explicit time steps, and computes the implied volatility of each price.

| strike $K$ | $C(1, K)$ | implied volatility | $\sigma(K)$ |
|---|---|---|---|
| $60$ | $42.9632$ | $0.2266$ | $0.2582$ |
| $80$ | $24.7523$ | $0.2114$ | $0.2236$ |
| $100$ | $10.4534$ | $0.2001$ | $0.2000$ |
| $120$ | $2.9481$ | $0.1911$ | $0.1826$ |
| $140$ | $0.5412$ | $0.1838$ | $0.1690$ |

This $\sigma$ is not bounded near $0$, and a path can reach $0$, so the conditions above fail near $0$. The table uses @eq:bsm-dupire only at strikes away from $0$, and the following check is our evidence for its numbers. An Euler scheme for the stock with $20000$ paths and $200$ steps (seed $1106$) gives $10.4277$ with the standard error $0.0979$ at $K = 100$, in agreement with the table. The implied volatility falls with the strike, as $\sigma$ does, but more slowly: at $K$ it is close to the local volatility at $(100 + K)/2$, halfway between the start and the strike (@fig:bsm-skew).
:::

::: figure fig:bsm-skew {fig=p6-bsm-skew width=0.8}
The implied volatility of the call prices of the local volatility model $\sigma(x) = 0.2 \sqrt{100/x}$ against the strike from $60$ to $150$ (solid, with dots at the computed strikes), and the local volatility $\sigma(K)$ itself (dashed). Both fall from left to right and cross $0.2$ at $100$; the dashed curve is steeper.
:::

The market of @eq:bsm-stock has one stock and one Brownian motion. For general price processes, @thm:bsm-no-arbitrage has a converse of Delbaen and Schachermayer. Let the discounted prices be locally bounded semimartingales. Then an equivalent measure under which they are local martingales exists if and only if there is no free lunch with vanishing risk [@delbaenschachermayer1994]. This condition says that there is no sequence of admissible strategies with the following properties. The negative parts of their final gains tend to $0$ uniformly, and the gains converge almost surely to a limit that is $\ge 0$ and positive with positive probability. We state it and do not prove it.

Gatheral, Jaisson and Rosenbaum found in market data that the logarithm of the realized volatility behaves like a fractional Brownian motion with a Hurst index near $0.1$, far rougher than a diffusion [@gatheraljaissonrosenbaum2018]. Such models of rough volatility belong to the planned volume C35 Model Uncertainty and Rough Volatility.

::: check chk:bsm-implied
1. A call with $x = K = 100$, $\tau = 1$ and $r = 0.05$ is quoted at $p = 4$. Why does it have no implied volatility?
2. The call of Section 11.1 is quoted at $10.5506$, which is $0.1$ above its price for $\sigma = 0.2$. Use the vega $37.524$ to estimate its implied volatility by one Newton step.
:::
