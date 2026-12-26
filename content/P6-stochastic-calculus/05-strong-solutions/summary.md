---
title: Summary
---

- A stochastic differential equation $dX = b(t, X) \, dt + \sigma(t, X) \, dB$ asks for a process with $X_t = \xi + \int_0^t b \, ds + \int_0^t \sigma \, dB$ (@def:ssde-sde). A strong solution lives on the given space with the given Brownian motion, and pathwise uniqueness says that two solutions with the same $B$ and $\xi$ are indistinguishable (@def:ssde-strong-solution, @def:ssde-pathwise-uniqueness).
- Geometric Brownian motion $S_t = S_0 \exp((\mu - \frac12 \sigma^2) t + \sigma B_t)$ solves $dS = \mu S \, dt + \sigma S \, dB$. For $\mu = 0.05$, $\sigma = 0.2$ and $S_0 = 100$, the mean of $S_1$ is $105.13$ and the median $103.05$ (@ex:ssde-stock, @prop:ssde-gbm).
- For coefficients that are Lipschitz in $x$ and grow at most linearly, Picard's iteration with Doob's inequality and Grönwall's lemma gives one strong solution from each $\xi \in L^2$, with $\mathbb{E} \sup_{t \le T} \lvert X_t \rvert^2 < \infty$ (@lem:ssde-gronwall, @thm:ssde-existence). Solutions from two starts stay close in $L^2$ (@prop:ssde-dependence).
- By the inequalities of Burkholder, Davis and Gundy, $\mathbb{E} \lvert X^x_t - X^y_s \rvert^p \le C_R (\lvert x - y \rvert^p + \lvert t - s \rvert^{p/2})$, and the theorem of Kolmogorov and Chentsov gives a version of $(t, x) \mapsto X^x_t$ that is continuous in both (@prop:ssde-moments, @thm:ssde-flow).
- For coefficients that do not depend on $t$, the solution is a Markov process, also at stopping times, with the semigroup $P_s f(x) = \mathbb{E} f(X^x_s)$, which maps bounded continuous functions to bounded continuous functions (@thm:ssde-markov, @prop:ssde-feller).
- Linear equations are solved by variation of constants (@eq:ssde-linear-solution). The Ornstein-Uhlenbeck process $dX = -\theta X \, dt + \sigma \, dB$ settles into $N(0, \sigma^2/(2\theta))$, with the variance $0.4323$ at $t = 1$ for $\theta = \sigma = 1$ (@prop:ssde-ou, @ex:ssde-ou-variance). The equation $dX = -X/(1 - t) \, dt + dB$ gives the Brownian bridge (@prop:ssde-bridge).
- Locally Lipschitz coefficients give one solution up to an explosion time (@prop:ssde-local); $x' = x^2$ from $1$ explodes at $t = 1$ (@ex:ssde-blowup). A function $V \ge 0$ with $V \to \infty$ and $\mathcal{L} V \le c V$ rules explosion out (@thm:ssde-khasminskii).
- In dimension one a diffusion coefficient with the modulus $h$, $\int_0 h^{-2} = \infty$, such as $\sqrt{\lvert x \rvert}$, still gives pathwise uniqueness, while the drift $\sqrt{\lvert x \rvert}$ does not (@thm:ssde-yamada). The equation of Cox, Ingersoll and Ross stays away from $0$ when $2\kappa\theta \ge \sigma^2$ (@ex:ssde-cir).
- The scheme of Euler and Maruyama has the strong order $\frac12$: $\mathbb{E} \sup_{t \le T} \lvert X_t - X^h_t \rvert^2 \le C h$ (@def:ssde-euler-maruyama, @thm:ssde-euler). The scheme of Milstein has the order $1$. For geometric Brownian motion the errors fall by $\sqrt 2$ and by $2$ with each halving of $h$, and at $h = 2^{-10}$ they are $0.0954$ and $0.00113$ (@ex:ssde-em-gbm).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $b(t, x)$ | the drift of a stochastic differential equation, as $b(x)$ or $b(t, x)$ | @sec:ssde-definitions |
| $\sigma(t, x)$ | the diffusion coefficient of a stochastic differential equation, as $\sigma(x)$ or $\sigma(t, x)$ | @sec:ssde-definitions |
| $X^x_t$ | the solution at the time $t$ from the start $x$, continuous in $(t, x)$ | @sec:ssde-flows |
| $P_s f$ | the function $x \mapsto \mathbb{E} f(X^x_s)$ of the semigroup of the solution | @sec:ssde-markov |
| $\zeta$ | the explosion time | @sec:ssde-explosion |
| $\mathcal{L}$ | the generator of a diffusion, $\frac12 \sum a_{ij} \partial_i \partial_j + \sum b_i \partial_i$ with $a = \sigma \sigma^{\mathsf T}$ | @sec:ssde-explosion |
| $V(x)$ | a Lyapunov function in the test of Khasminskii for explosion, as $V(x)$ | @sec:ssde-explosion |
| $X^h_t$ | the scheme of Euler and Maruyama with the step $h$ | @sec:ssde-euler |
