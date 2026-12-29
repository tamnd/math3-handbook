---
title: "Stochastic control and the Hamilton-Jacobi-Bellman equation"
---

A controller steers a diffusion. At each time she picks a control $u$ from what she has seen, the state moves by $dX = b(X, u) \, dt + \sigma(X, u) \, dB$, and she pays a running cost and a final cost. The least mean cost from the time $t$ and the state $x$ is the value function $v(t, x)$. This chapter finds $v$ and the best control from one partial differential equation, the equation of Hamilton, Jacobi and Bellman. @fig:hjb-fraction shows the first example: an investor who keeps the fraction $0.75$ of her wealth in a stock does better than with any other fixed fraction, at every horizon.

::: figure fig:hjb-fraction {fig=p6-hjb-fraction width=0.75}
The expected utility $\mathbb{E}[-1/X_T]$ of an investor who keeps a fixed fraction $\pi$ of her wealth in the stock, from $X_0 = 1$, with $r = 0.02$, $\mu = 0.08$, $\sigma = 0.2$, for $T = 1$ (solid), $T = 5$ (dashed) and $T = 10$ (dotted). All three curves have their maximum at $\pi = 0.75$ (the vertical line).
:::

The dynamic programming principle (Section 10.3) gives the equation when $v$ is smooth. The verification theorem (Section 10.4) goes the other way: a smooth solution is the value. Sections 10.5 to 10.7 solve three problems exactly: the linear quadratic regulator, the portfolio of Merton and the perpetual American put. When $v$ has a corner, it solves the equation in the viscosity sense of Section 10.8.

## Goals

After this chapter you can:

- set up a control problem for a diffusion and its value function;
- state the dynamic programming principle and derive the equation of Hamilton, Jacobi and Bellman from it;
- prove the verification theorem, and use it to solve a control problem;
- solve the linear quadratic regulator by a Riccati equation;
- find the optimal portfolio of Merton for power utility;
- solve the perpetual American put by smooth fit;
- check whether a function with corners is a viscosity solution.

## Prerequisites

From Chapter 2: the Itô integral and its rules (@thm:itoi-integral, @cor:itoi-isometry, @prop:itoi-stopping, @thm:itoi-dominated). From Chapter 3: Itô's formula with its forms for time and products and the stochastic exponential (@thm:itof-ito, @cor:itof-time, @thm:itof-product, @thm:itof-exponential). From Chapter 5: strong solutions and geometric Brownian motion (@thm:ssde-existence, @prop:ssde-moments, @prop:ssde-gbm). From P4 and N6: stopping times, Doob's inequality and the convergence theorems (@def:ctm-stopping-time, @eq:ctm-doob-lp, @thm:mct-monotone, @thm:mct-dominated).

The filtration $(\mathcal{F}_t)$ satisfies the usual conditions (@def:ctm-usual-conditions), and $B$ is an $(\mathcal{F}_t)$ Brownian motion in $\mathbb{R}^m$. The horizon $T > 0$ is fixed. For a matrix $s$, $\lvert s \rvert = (\sum_{i, j} s_{ij}^2)^{1/2}$, and $s^{\top}$ is its transpose. In this chapter $v$ is a value function and $\pi$ is a fraction of wealth. A problem of maximization is the problem of minimization for the negative costs, so each result below also holds with $\sup$ in place of $\inf$ and the inequalities reversed.
