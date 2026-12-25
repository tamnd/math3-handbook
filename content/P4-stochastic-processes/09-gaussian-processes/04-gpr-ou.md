---
title: The Ornstein-Uhlenbeck process
---

A small particle in a fluid is hit by molecules from all sides. Its velocity is pulled back to $0$ by friction and pushed by the hits. A simple model has a constant mean $0$, a constant variance, and a covariance that decays exponentially.

::: definition def:gpr-ou (Ornstein-Uhlenbeck process)
Let $\sigma > 0$ and $\lambda > 0$, and let $T$ be $[0, \infty)$ or $\mathbb{R}$. An **Ornstein-Uhlenbeck process** with the variance $\sigma^2$ and the rate $\lambda$ is a centered Gaussian process $(X_t)_{t \in T}$ with
$$ \operatorname{Cov}(X_s, X_t) = \sigma^2 e^{-\lambda |s - t|} . $$ {#eq:gpr-ou}
:::

::: lean def:gpr-ou
:::

It is stationary by @prop:gpr-stationary. Many books also let the process start at a fixed point $x_0$, and then it is not stationary. In this section $\mathcal{F}_s = \sigma(X_u : u \in T, u \le s)$ is the past of $X$ at the time $s$. The process has the Markov property when for all $s < t$ in $T$ the conditional law of $X_t$ given $\mathcal{F}_s$ is the one given $X_s$.

::: proposition prop:gpr-ou-time-change (Two descriptions) {lean="none: this library has only the covariance, not the continuous paths and part 2"}
1. Let $B$ be a Brownian motion, $\sigma > 0$ and $\lambda > 0$. Then
$$ X_t = \sigma e^{-\lambda t} B(e^{2 \lambda t}) \qquad (t \in \mathbb{R}) $$
is an Ornstein-Uhlenbeck process, and almost surely its paths are continuous.
2. Let $X$ be an Ornstein-Uhlenbeck process on $T$, let $s \in T$ and $h > 0$. Then
$$ X_{s+h} = e^{-\lambda h} X_s + W , \qquad W \sim \mathcal{N}\big( 0, \sigma^2 (1 - e^{-2 \lambda h}) \big) , $$ {#eq:gpr-ou-step}
where $W$ is independent of $\mathcal{F}_s$. So the conditional law of $X_{s+h}$ given $\mathcal{F}_s$ depends only on $X_s$, and $X$ has the [[markov-property]].
:::

::: proof
1. The values of $X$ at finitely many times are a linear image of a Gaussian vector, so $X$ is a centered Gaussian process (@prop:lind-gaussian-linear). For $s \le t$ its covariance is $\sigma^2 e^{-\lambda(s + t)} \min(e^{2 \lambda s}, e^{2 \lambda t}) = \sigma^2 e^{-\lambda (t - s)}$. The paths are continuous where those of $B$ are.

2. Let $W = X_{s+h} - e^{-\lambda h} X_s$. For $u \le s$
$$ \operatorname{Cov}(W, X_u) = \sigma^2 \big( e^{-\lambda (s + h - u)} - e^{-\lambda h} e^{-\lambda (s - u)} \big) = 0 . $$
For $u_1, \ldots, u_n \le s$ the vector $(W, X_{u_1}, \ldots, X_{u_n})$ is Gaussian, so $W$ is independent of $(X_{u_1}, \ldots, X_{u_n})$ (@prop:lind-uncorrelated-independent). The events given by finitely many $X_u$ with $u \le s$ form a π-system that generates $\mathcal{F}_s$. By @thm:indep-pi-system, $W$ is independent of $\mathcal{F}_s$. Its variance is $\sigma^2 (1 - 2 e^{-2 \lambda h} + e^{-2 \lambda h})$.

As $X_s$ is $\mathcal{F}_s$-measurable and $W$ is independent of $\mathcal{F}_s$, the conditional law of $X_{s+h}$ given $\mathcal{F}_s$ is $\mathcal{N}(e^{-\lambda h} X_s, \sigma^2(1 - e^{-2 \lambda h}))$.
:::

The proof of part 2 uses that uncorrelated variables are independent. This holds because all variables are coordinates of one Gaussian vector. It is false for normal variables that are not jointly Gaussian.

The recursion @eq:gpr-ou-step gives an exact simulation on a grid, with no error from the size $h$ of the step. It also describes the process from a fixed start. If $X_0 = x_0$ and the variables $W$ are as before, then $X_t \sim \mathcal{N}(e^{-\lambda t} x_0, \sigma^2 (1 - e^{-2 \lambda t}))$. The law tends to $\mathcal{N}(0, \sigma^2)$ (@fig:gpr-ou). A start with the law $\mathcal{N}(0, \sigma^2)$, independent of the later $W$, gives the stationary process of @def:gpr-ou.

::: figure fig:gpr-ou {fig=p4-gpr-ou width=1.0}
Three simulated paths of @eq:gpr-ou-step with $\sigma = \lambda = 1$, started at $4$, $0$ and $-4$, from numpy seed $4$. The dashed curves are the means $\pm 4 e^{-t}$. The band is the interval $\pm 1.96$ of the stationary law.
:::

## The only stationary Gaussian Markov processes

Exponential functions are the only continuous functions, other than $0$, with $\rho(a + b) = \rho(a) \rho(b)$, and the Markov property forces this equation. A process $X$ is continuous in probability when $\mathbb{P}(|X_{t+h} - X_t| > \varepsilon) \to 0$ as $h \to 0$, for each $t$ and each $\varepsilon > 0$.

::: proposition prop:gpr-doob (Stationary Gaussian Markov processes) {lean="none: the functional equation for the correlation needs an argument on measurable solutions, which is not in Lean yet"}
Let $(X_t)_{t \ge 0}$ be a stationary Gaussian process that has the Markov property and is continuous in probability. Then there are $\sigma \ge 0$ and $\lambda \ge 0$ with $\operatorname{Cov}(X_s, X_t) = \sigma^2 e^{-\lambda |s - t|}$ for all $s, t \ge 0$.
:::

::: proof
Plan: show that the covariance is continuous, turn the Markov property into an equation for it, and solve the equation.

We subtract the constant mean, which changes neither the hypotheses nor the covariance $r$. If $r(0) = 0$, take $\sigma = 0$. Let $r(0) > 0$ and $\rho = r / r(0)$.

*Continuity.* The variable $X_h - X_0$ is normal with the mean $0$ and the variance $v_h = 2(r(0) - r(h))$. For a standard normal $Z$ we have $\mathbb{P}(|X_h - X_0| > \varepsilon) = \mathbb{P}(\sqrt{v_h} |Z| > \varepsilon)$, and this tends to $0$ only if $v_h \to 0$. So $r(h) \to r(0)$ as $h \to 0$. By stationarity and @lem:gpr-mean-square, $r$ is continuous on $[0, \infty)$.

*The equation.* Let $a, b > 0$. The Markov property gives $\mathbb{E}[X_{a+b} \mid \mathcal{F}_a] = \mathbb{E}[X_{a+b} \mid X_a]$. The right side is $\rho(b) X_a$ by @prop:cexp-gaussian, since $\operatorname{Var} X_a = r(0) > 0$. We multiply by the $\mathcal{F}_a$-measurable variable $X_0$ and take the mean. This gives $r(a + b) = \rho(b) r(a)$, or
$$ \rho(a + b) = \rho(a) \rho(b) . $$

*The solution.* First $\rho(a) = \rho(a/2)^2 \ge 0$. If $\rho(a) = 0$ for some $a > 0$, then $\rho(a / 2^n) = 0$ for all $n$, against $\rho(h) \to 1$. So $\rho > 0$, and $q = -\ln \rho$ is continuous with $q(a + b) = q(a) + q(b)$. Hence $q(a) = \lambda a$ with $\lambda = q(1)$, first for rational $a$ and then for all $a$. As $|\rho| \le 1$, we have $\lambda \ge 0$. Take $\sigma^2 = r(0)$.
:::

For $\sigma > 0$ and $\lambda > 0$ this is the Ornstein-Uhlenbeck process. For $\sigma > 0$ and $\lambda = 0$ we have $\mathbb{E}[(X_t - X_0)^2] = 0$, so $X_t = X_0$ almost surely for each $t$. Continuity in probability cannot be left out. The independent variables of @pit:gpr-white-noise are stationary, Gaussian and Markov, and their covariance is not of this form.

The squared exponential with $\sigma^2 = 1$ is stationary, Gaussian and continuous in probability, but not exponential. So it is not Markov: the value at $t$ does not hold all that the past says about the future. Its past also shows the slope.

::: check chk:gpr-ou
1. An Ornstein-Uhlenbeck process with $\sigma = 1$ has $\operatorname{Cov}(X_0, X_1) = \frac12$. Find $\lambda$, and the law of $X_2$ given $X_1 = 1$ and $X_0 = 5$.
2. Is $r(h) = \frac12 (e^{-|h|} + e^{-2|h|})$ the covariance of a stationary Gaussian Markov process? Is it a covariance?
:::
