---
title: "The Black-Scholes model"
---

A stock costs $100$ today, and a bank pays interest at the rate $0.05$. A call option gives the right to buy the stock for $100$ in one year. If the stock moves like geometric Brownian motion with the volatility $0.2$, the fair price of the call is $10.4506$. This price is the same for every mean rate of return of the stock (@fig:bsm-call). This chapter proves this and finds the price of every claim of this kind.

::: figure fig:bsm-call {fig=p6-bsm-call width=0.95}
The price of the call with the strike $100$ against the stock price $S$ from $60$ to $140$, for the times to maturity $1$ (top curve), $0.5$ and $0.1$, with the payoff $(S - 100)^+$ (dashed). The rate is $0.05$ and the volatility $0.2$. At $S = 100$ the three prices are $10.4506$, $6.8887$ and $2.7737$, and as the time to maturity falls the curves come down to the payoff.
:::

The method is to copy the claim with a portfolio of stock and bond. Section 11.2 sets up the market and the strategies that need no money after the start. Section 11.3 uses Girsanov's theorem to find a measure $\mathbb{Q}$ under which the discounted stock is a martingale, and proves with it that the market has no arbitrage. Section 11.4 uses Itô's representation theorem under $\mathbb{Q}$ to copy every square integrable claim, so that its price is its discounted mean under $\mathbb{Q}$. Section 11.5 turns this mean into a partial differential equation and, for the call, into the formula of Black and Scholes. Section 11.6 computes the sensitivities of the price and the error of a hedge, and Section 11.7 inverts the formula for the volatility. Section 11.8 reads the absence of arbitrage in a market with one period as a duality of linear programming.

## Goals

After this chapter you can:

- set up a market with a bond and a stock, and test a strategy for the self-financing condition;
- construct the martingale measure with Girsanov's theorem, and prove that the market has no arbitrage;
- replicate a claim with Itô's representation theorem, and prove that the martingale measure is unique;
- derive the equation and the formula of Black and Scholes, and compute prices, the put-call parity and the Greeks;
- compute the gain of a hedge with a wrong volatility, and simulate the error of a hedge in discrete time;
- compute an implied volatility, and explain a skew with a local volatility.

## Prerequisites

From Chapter 1: local martingales bounded below and dominated local martingales (@prop:qvs-supermartingale), local martingales of finite variation (@thm:qvs-fv-constant) and brackets that vanish (@cor:qvs-bracket-zero). From Chapter 2: the local integral (@eq:itoi-local-condition), the integral against a semimartingale (@def:itoi-semimartingale-integral) and their rules (@prop:itoi-stopping, @eq:itoi-associativity). From Chapter 3: the product rule (@thm:itof-product), Itô's formula with time (@cor:itof-time) and the stochastic exponential (@thm:itof-exponential, @prop:itof-exp-bm). From Chapter 5: geometric Brownian motion (@prop:ssde-gbm). From Chapter 7: densities on a filtration (@def:girs-density-process, @prop:girs-bayes, @prop:girs-exponential-form) and Girsanov's theorem (@thm:girs-girsanov, @cor:girs-brownian). From Chapter 8: the Brownian filtration (@def:mrep-brownian-filtration) and the representation theorems (@thm:mrep-ito, @thm:mrep-martingale). From N6: monotone and dominated convergence (@thm:mct-monotone, @thm:mct-dominated), differentiation under the integral (@thm:mct-parameter-derivative) and the Radon-Nikodym theorem (@thm:radn-radon-nikodym). From P3: conditional expectation (@thm:cexp-properties, @prop:cexp-convergence). From P4: the usual conditions and càdlàg versions (@def:ctm-usual-conditions, @thm:ctm-cadlag), Doob's inequality (@eq:ctm-doob-lp) and optional stopping (@thm:ctm-optional-stopping).

Time runs over $[0, T]$ with $T \in (0, \infty)$ fixed. The letters $r$, $\mu$ and $\sigma > 0$ are the interest rate, the rate of return and the volatility, and $\theta = (\mu - r)/\sigma$. The strategy is $(\xi, \psi)$: $\xi_t$ shares of stock and $\psi_t$ units of the bond. A tilde marks a discounted price, $\widetilde S_t = e^{-rt} S_t$. As in P3, $\Phi$ is the standard normal distribution function and $\varphi$ its density. We write $x^+ = \max(x, 0)$.
