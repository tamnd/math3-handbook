---
title: Summary
---

- A strong solution of $dX = b(t, X) \, dt + \sigma(t, X) \, dB$ uses the given space and Brownian motion; pathwise uniqueness says that two with the same $B$ and start agree (@def:ssde-sde, @def:ssde-strong-solution, @def:ssde-pathwise-uniqueness).
- Geometric Brownian motion with $\mu = 0.05$, $\sigma = 0.2$ and $S_0 = 100$ has the mean $105.13$ and the median $103.05$ at $t = 1$ (@ex:ssde-stock, @prop:ssde-gbm).
- For Lipschitz coefficients with linear growth, Picard's iteration gives one strong solution from each $\xi \in L^2$, and it depends continuously on $\xi$ (@lem:ssde-gronwall, @thm:ssde-existence, @prop:ssde-dependence).
- The bounds $\mathbb{E} \lvert X^x_t - X^y_s \rvert^p \le C_R (\lvert x - y \rvert^p + \lvert t - s \rvert^{p/2})$ give a flow continuous in $(t, x)$ (@prop:ssde-moments, @thm:ssde-flow).
- The solution is a strong Markov process with the Feller semigroup $P_s f(x) = \mathbb{E} f(X^x_s)$ (@thm:ssde-markov, @prop:ssde-feller).
- Linear equations are solved by variation of constants. The Ornstein-Uhlenbeck process settles into $N(0, \sigma^2/(2\theta))$, and $dX = -X/(1 - t) \, dt + dB$ gives the Brownian bridge (@eq:ssde-linear-solution, @prop:ssde-ou, @ex:ssde-ou-variance, @prop:ssde-bridge).
- Locally Lipschitz coefficients give a solution up to an explosion time, and $\mathcal{L} V \le c V$ rules explosion out (@prop:ssde-local, @ex:ssde-blowup, @thm:ssde-khasminskii).
- In dimension one the noise $\sqrt{\lvert x \rvert}$ keeps pathwise uniqueness, and the equation of Cox, Ingersoll and Ross stays away from $0$ when $2\kappa\theta \ge \sigma^2$ (@thm:ssde-yamada, @ex:ssde-cir).
- The scheme of Euler and Maruyama has the strong order $\frac12$ and the scheme of Milstein the order $1$; at $h = 2^{-10}$ their errors for geometric Brownian motion are $0.0954$ and $0.00113$ (@thm:ssde-euler, @ex:ssde-em-gbm).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $b(t, x)$ | the drift of a stochastic differential equation, written $b(x)$ when it does not depend on $t$ | @sec:ssde-definitions |
| $\sigma(t, x)$ | the diffusion coefficient of a stochastic differential equation, written $\sigma(x)$ when it does not depend on $t$ | @sec:ssde-definitions |
| $X^x_t$ | the solution at the time $t$ from the start $x$, continuous in $(t, x)$ | @sec:ssde-flows |
| $P_s f$ | the function $x \mapsto \mathbb{E} f(X^x_s)$ of the semigroup of the solution | @sec:ssde-markov |
| $\zeta$ | the explosion time | @sec:ssde-explosion |
| $\mathcal{L}$ | the generator of a diffusion, $\frac12 \sum a_{ij} \partial_i \partial_j + \sum b_i \partial_i$ with $a = \sigma \sigma^{\mathsf T}$ | @sec:ssde-explosion |
| $V(x)$ | a Lyapunov function in the test of Khasminskii for explosion | @sec:ssde-explosion |
| $X^h_t$ | the scheme of Euler and Maruyama with the step $h$ | @sec:ssde-euler |
