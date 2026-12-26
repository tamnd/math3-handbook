---
title: "Equations and solutions"
---

The data of an equation are two coefficients: a drift, which moves the state, and a diffusion matrix, which turns the $m$ components of the noise into motion in $\mathbb{R}^d$.

::: definition def:ssde-sde (Stochastic differential equation)
Let $b : [0, \infty) \times \mathbb{R}^d \to \mathbb{R}^d$ and $\sigma : [0, \infty) \times \mathbb{R}^d \to \mathbb{R}^{d \times m}$ be Borel functions. The **stochastic differential equation** with the drift $b$ and the diffusion coefficient $\sigma$ is
$$ dX_t = b(t, X_t) \, dt + \sigma(t, X_t) \, dB_t . $$ {#eq:ssde-sde}
In components it reads $dX^i_t = b_i(t, X_t) \, dt + \sum_{j = 1}^m \sigma_{ij}(t, X_t) \, dB^j_t$ for $i = 1, \dots, d$.
:::

The equation is a short form of an integral equation, and a solution must make both integrals meaningful.

::: definition def:ssde-strong-solution (Strong solution)
Let $\xi$ be an $\mathcal{F}_0$-measurable random vector in $\mathbb{R}^d$. A **strong solution** of @eq:ssde-sde from $\xi$ is a continuous adapted process $X$ in $\mathbb{R}^d$ with $X_0 = \xi$ such that, almost surely, $\int_0^t \big( \lvert b(s, X_s) \rvert + \lvert \sigma(s, X_s) \rvert^2 \big) \, ds < \infty$ for all $t$, and
$$ X_t = \xi + \int_0^t b(s, X_s) \, ds + \int_0^t \sigma(s, X_s) \, dB_s \quad \text{for all } t \ge 0 . $$ {#eq:ssde-integral}
:::

The process $s \mapsto \sigma_{ij}(s, X_s)$ is progressive, as a Borel function of the continuous adapted pair $(s, X_s)$, and the finiteness of $\int_0^t \sigma_{ij}(s, X_s)^2 \, ds$ is @eq:itoi-local-condition for $M = B^j$. So the stochastic integral in @eq:ssde-integral has the components $\sum_j \int_0^t \sigma_{ij}(s, X_s) \, dB^j_s$, continuous local martingales, and $X$ is a continuous semimartingale.

The word strong refers to the data fixed in advance: the space, the filtration, the Brownian motion $B$ and the start $\xi$. Many books ask in addition that $X$ be adapted to the completed filtration of $\xi$ and $B$; the solutions of Section 5.3 have this property. Chapter 6 makes the space and the Brownian motion part of the solution, which gives weak solutions. The equation $dX_t = \operatorname{sgn}(X_t) \, dB_t$ has weak solutions and no strong one.

::: definition def:ssde-pathwise-uniqueness (Pathwise uniqueness)
The equation @eq:ssde-sde has **pathwise uniqueness** if any two strong solutions $X$ and $X'$ on the same space, with the same Brownian motion and the same start, are indistinguishable: $\mathbb{P}(X_t = X'_t \text{ for all } t) = 1$.
:::

::: example ex:ssde-constant (Constant and additive coefficients)
If $b$ and $\sigma$ are constant, @eq:ssde-integral reads $X_t = \xi + b t + \sigma B_t$, a Brownian motion with drift and the covariance matrix $\sigma \sigma^{\mathsf T}$, and the one solution. If only $\sigma$ is constant and $b(t, x) = b(x)$ is Lipschitz, then $Y = X - \sigma B$ solves the ordinary equation $Y_t = \xi + \int_0^t b(Y_s + \sigma B_s) \, ds$, and Picard's theorem for ordinary equations gives one solution path by path. The rest of the chapter handles noise that depends on the state.
:::

::: check chk:ssde-definitions
1. Which equation of the form @eq:ssde-sde, with $d = m = 1$, does $X_t = e^{B_t}$ solve?
2. Two strong solutions $X$ and $X'$ satisfy $\mathbb{P}(X_t = X'_t) = 1$ for each $t$. Why does $\mathbb{P}(X_t = X'_t \text{ for all } t) = 1$ follow?
:::
