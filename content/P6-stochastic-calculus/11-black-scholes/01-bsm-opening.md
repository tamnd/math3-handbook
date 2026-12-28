---
title: "The price of a call"
---

Let the price of a stock follow $dS_t = \mu S_t \, dt + \sigma S_t \, dB_t$ with $S_0 = 100$, and let a bond grow like $e^{rt}$. A European call with the strike $K = 100$ and the maturity $T = 1$ pays $(S_1 - 100)^+$ at the time $1$. Take $r = 0.05$ and $\sigma = 0.2$. What is a fair price for the call today?

A first guess is the mean payoff, discounted with the bond. By @prop:ssde-gbm, $\log S_1$ is normal with the mean $\log 100 + \mu - \sigma^2/2$ and the variance $\sigma^2$, so the mean of $(S_1 - 100)^+$ is a Gaussian integral. For $\mu = 0.1$ the guess $e^{-r} \, \mathbb{E} (S_1 - 100)^+$ is $13.950$. It grows with $\mu$, as it must: a stock that rises faster pays more on average.

The answer of this chapter is different. The price is
$$ C = S_0 \Phi(d_1) - K e^{-rT} \Phi(d_2) , \qquad d_1 = \frac{\log(S_0/K) + (r + \sigma^2/2) T}{\sigma \sqrt T} , \quad d_2 = d_1 - \sigma \sqrt T , $$ {#eq:bsm-opening}
which is the formula of Black and Scholes (@thm:bsm-formula). Here $d_1 = 0.35$, $d_2 = 0.15$ and $C = 10.4506$, for every value of $\mu$.

::: example ex:bsm-opening-price (The price of the call)
With $S_0 = K = 100$, $T = 1$, $r = 0.05$ and $\sigma = 0.2$, $\log(S_0/K) = 0$ and $d_1 = (0.05 + 0.02)/0.2 = 0.35$, so $d_2 = 0.15$. With $\Phi(0.35) = 0.63683$, $\Phi(0.15) = 0.55962$ and $e^{-0.05} = 0.95123$,
$$ C = 100 \cdot 0.63683 - 100 \cdot 0.95123 \cdot 0.55962 = 10.4506 . $$
The mean of the payoff under the real law, discounted, is $13.950$ for $\mu = 0.1$. The price $10.4506$ is the discounted mean under a law in which the stock grows at the rate $r$ in place of $\mu$.
:::

::: algorithm alg:bsm-call (The price of a call)
The function `Call` of `examples/P6/blackscholes` returns @eq:bsm-opening for the stock price `s`, the strike `k`, the time `t` to maturity, the rate `r` and the volatility `sigma`. `Phi` is computed from the complementary error function.

```go file=examples/P6/blackscholes/blackscholes.go region=call
d1, d2 := D(s, k, t, r, sigma)
return s*Phi(d1) - k*math.Exp(-r*t)*Phi(d2)
```
:::

Why can the mean return drop out? Here is the idea, which Sections 11.2 to 11.5 make exact. Suppose that the price of the call at the time $t$ is $v(t, S_t)$ for a smooth function $v$. Hold one call and sell $\Delta_t = \partial_x v(t, S_t)$ shares. Over a short time the change of this portfolio is
$$ dv - \Delta_t \, dS_t = \Big( \partial_t v + \frac12 \sigma^2 S_t^2 \, \partial_{xx} v \Big) dt + (\partial_x v - \Delta_t) \, dS_t , $$
by Itô's formula, and the last term is $0$. The portfolio has no risk over $dt$, so it must earn the rate $r$ of the bond. Otherwise one could borrow at $r$ and buy it, or sell it and lend at $r$, and gain without risk. The rate $\mu$ entered only through $dS_t$, and the hedge removed $dS_t$. So $v$ solves an equation in which $\mu$ does not appear (@exr:bsm-hedged-portfolio).

The argument above assumes that a price exists and is smooth. The chapter goes the other way. It builds a portfolio of stock and bond whose value at $T$ is the payoff, with no money added or taken out after the start. The cost of this portfolio is then the only price without arbitrage. The tool that builds it is Itô's representation theorem, and the measure that computes its cost comes from Girsanov's theorem.

::: check chk:bsm-opening
1. Compute $d_1$ and $d_2$ when $S_0 = 110$ and the other numbers are as in @ex:bsm-opening-price.
2. As $T \to 0$, what does the price @eq:bsm-opening tend to for $S_0 > K$, and for $S_0 < K$?
:::
