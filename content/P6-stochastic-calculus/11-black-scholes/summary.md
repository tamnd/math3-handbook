---
title: Summary
---

- A call with the strike $100$ and one year to run, on a stock at $100$ with the rate $0.05$ and the volatility $0.2$, costs $10.4506$, whatever the mean return of the stock (@ex:bsm-opening-price). The discounted mean of the payoff under $\mathbb{P}$ with $\mu = 0.1$ would give $13.950$.
- A strategy $(\xi, \psi)$ is self-financing when its value changes only by the gains of the stock and the bond (@def:bsm-self-financing), and then its discounted value is $V_0 + \int \xi \, d\widetilde S$ (@prop:bsm-discounted). An arbitrage is an admissible strategy from $0$ that ends $\ge 0$ and positive with positive probability (@def:bsm-arbitrage).
- With $\theta = (\mu - r)/\sigma$, the measure $\mathbb{Q} = \mathcal{E}(-\theta B)_T \cdot \mathbb{P}$ makes the discounted stock a martingale (@prop:bsm-emm), and so the market has no arbitrage (@thm:bsm-no-arbitrage). Under $\mathbb{Q}$ the mean of $S_1$ is $105.13$ (@ex:bsm-mean-q).
- Every claim in $L^2(\mathbb{Q})$ is the final value of a self-financing strategy (@thm:bsm-complete), its price is $e^{-rT} \mathbb{E}_{\mathbb{Q}} H$ (@cor:bsm-price), and $\mathbb{Q}$ is the only equivalent martingale measure (@prop:bsm-unique-emm).
- The price $v(t, x)$ of $h(S_T)$ solves the Black-Scholes equation, and the hedge holds $\partial_x v$ shares (@thm:bsm-pde). For the call this gives the formula $x \Phi(d_1) - K e^{-r \tau} \Phi(d_2)$ (@thm:bsm-formula), and the put costs $5.5735$ by the parity (@prop:bsm-parity).
- The Greeks of the call are $\Delta = \Phi(d_1) = 0.6368$, $\Gamma = 0.01876$, $\nu = 37.524$ and $\Theta = -6.414$ (@prop:bsm-greeks). A hedge with the wrong volatility $s$ ends with the error $\frac12 \int_0^T e^{r(T - t)} \Gamma^s_t S_t^2 (s^2 - \sigma^2) \, dt$ (@prop:bsm-wrong-volatility), and in the program a hedge at $n$ dates has an error of the size $n^{-1/2}$ (@ex:bsm-hedge-path).
- The call price is strictly increasing in $\sigma$ from $(x - K e^{-r \tau})^+$ to $x$, so each price between has one implied volatility (@prop:bsm-implied-unique). A local volatility fits a skew of implied volatilities (@ex:bsm-cev), and Dupire's formula recovers it from call prices.
- In a market with one period, no arbitrage holds if and only if there are positive state prices (@prop:bsm-state-prices). A stock from $100$ to $120$ or $90$ gives the state prices $1/3$ and $2/3$ and the call price $6.6667$ (@ex:bsm-binomial).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $S_t$ | the price of a stock at the time $t$, as $S_t$ | @sec:bsm-market |
| $\mu$ | the rate of return of the stock | @sec:bsm-market |
| $r$ | the interest rate | @sec:bsm-market |
| $\sigma$ | a stopping time in Chapters 1 to 4 and 7 to 9, the diffusion coefficient in Chapters 5, 6 and 12, and the volatility in Chapters 10 and 11 | @sec:bsm-market |
| $\theta$ | the market price of risk $(\mu - r)/\sigma$ | @sec:bsm-emm |
| $V_t$ | the value of a self-financing portfolio at the time $t$, as $V_t$ | @sec:bsm-market |
| $\mathbb{Q}$ | a second probability measure on the same space, often equivalent to $\mathbb{P}$ | @sec:bsm-emm |
| $\Delta$ | the delta of an option, the derivative of its price in the price of the stock | @sec:bsm-greeks |
| $\Gamma$ | the gamma of an option, the second derivative of its price in the price of the stock | @sec:bsm-greeks |
| $\nu$ | the vega of an option, the derivative of its price in the volatility | @sec:bsm-greeks |
| $\Theta$ | the theta of an option, the derivative of its price in the time | @sec:bsm-greeks |
| $\Phi$ | the standard normal distribution function | @sec:bsm-opening |
| $\varphi$ | the standard normal density; in Section 10.8 a test function | @sec:bsm-pde |
