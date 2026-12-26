---
title: "The Markov property"
---

The solution of an ordinary equation $x' = b(x)$ after the time $t$ is the solution from $x(t)$, so the future depends on the past only through the present. For @eq:ssde-sde the same holds in law: after the time $t$ the noise is fresh, and the solution starts again from $X_t$. In this section $b$ and $\sigma$ do not depend on $t$ and satisfy @eq:ssde-lipschitz, and $X^x$ is the flow of @thm:ssde-flow. For a bounded Borel function $f$ on $\mathbb{R}^d$ and $s \ge 0$ let
$$ P_s f(x) = \mathbb{E} f(X^x_s) . $$ {#eq:ssde-semigroup}
The map $(x, \omega) \mapsto X^x_s(\omega)$ is continuous in $x$ and measurable in $\omega$, so it is jointly measurable, and $P_s f$ is a bounded Borel function by Fubini's theorem.

::: proposition prop:ssde-feller (The Feller property)
If $f$ is bounded and continuous, then so is $P_s f$, for every $s \ge 0$.
:::

::: proof
Let $x_n \to x$. By the continuity of the flow, $X^{x_n}_s \to X^x_s$ for every $\omega$, so $f(X^{x_n}_s) \to f(X^x_s)$. These values are bounded by $\sup \lvert f \rvert$, and dominated convergence (@thm:mct-dominated) gives $P_s f(x_n) \to P_s f(x)$.
:::

::: theorem thm:ssde-markov (The Markov property)
Let $x \in \mathbb{R}^d$, let $f$ be bounded and Borel, and let $s \ge 0$.
1. For every $t \ge 0$, $\mathbb{E}[f(X^x_{t + s}) \mid \mathcal{F}_t] = P_s f(X^x_t)$ almost surely.
2. For every stopping time $\tau$ with $\tau < \infty$ almost surely, $\mathbb{E}[f(X^x_{\tau + s}) \mid \mathcal{F}_\tau] = P_s f(X^x_\tau)$ almost surely.
:::

::: proof
*Step 1: the law of $X^y_s$ depends only on $y$.* Let $W$ be a Brownian motion in $\mathbb{R}^m$ for some filtration $(\mathcal{G}_u)$ with the usual conditions, perhaps on another space, and let $\tilde X^y$ be the solution driven by $W$ from $y$. Let $X^n$ and $\tilde X^n$ be the Picard iterates from $y$ of Step 2 of @thm:ssde-existence, driven by $B$ and by $W$. The claim is that $(X^n, B)$ and $(\tilde X^n, W)$ have the same finite-dimensional laws. For $n = 0$ this holds, since $X^0 = \tilde X^0 = y$. If it holds for $n$, then by @prop:itoi-riemann the value $X^{n + 1}_r$ is a limit in probability of the left sums
$$ y + \sum_k b(X^n_{r_k}) (r_{k + 1} - r_k) + \sum_k \sigma(X^n_{r_k}) (B_{r_{k + 1}} - B_{r_k}) $$
along partitions of $[0, r]$, and $\tilde X^{n + 1}_r$ is the limit of the same function of $(\tilde X^n, W)$. Limits in probability of the same functions of vectors with equal laws have equal laws, which gives the claim for $n + 1$. As $X^n_s \to X^y_s$ and $\tilde X^n_s \to \tilde X^y_s$ in $L^2$, the variables $X^y_s$ and $\tilde X^y_s$ have the same law. The same argument shows that $\tilde X^y_s$ is measurable for the completion of $\sigma(W)$.

*Step 2: a fresh start at the time $t$.* Let $W_u = B_{t + u} - B_t$ and $\mathcal{G}_u = \mathcal{F}_{t + u}$. Then $W$ is a $(\mathcal{G}_u)$ Brownian motion, independent of $\mathcal{G}_0 = \mathcal{F}_t$. Let $Z_u = X^x_{t + u}$ and $\xi = X^x_t$, which is $\mathcal{G}_0$-measurable and in $L^2$. Then
$$ Z_u = \xi + \int_0^u b(Z_r) \, dr + \int_0^u \sigma(Z_r) \, dW_r , $$
since $\int_t^{t + u} \sigma(X^x_r) \, dB_r$ and $\int_0^u \sigma(Z_r) \, dW_r$ are limits in probability of the same left sums. So $Z$ is the strong solution driven by $W$ from $\xi$.

*Step 3: $Z_s = \tilde X^\xi_s$.* Let $\tilde X$ be the flow driven by $W$. If $\xi$ takes countably many values $y_k$ on the events $A_k \in \mathcal{G}_0$, then $\sum_k \mathbf{1}_{A_k} \tilde X^{y_k}$ solves the equation from $\xi$, because an indicator of an event of $\mathcal{G}_0$ can be taken out of both integrals (check it on elementary integrands). By pathwise uniqueness it is $Z$, so $Z_s = \tilde X^\xi_s$. For general $\xi$, let $\xi_n$ be $\xi$ rounded down to the grid $2^{-n} \mathbb{Z}^d$. The solution from $\xi_n$ is $\tilde X^{\xi_n}$, and it tends to $Z$ in $L^2$ by @prop:ssde-dependence. At the same time $\tilde X^{\xi_n}_s \to \tilde X^\xi_s$ for every $\omega$, by the continuity of the flow. So $Z_s = \tilde X^\xi_s$ almost surely.

*Step 4: freezing the start.* Let $\varphi(y) = \mathbb{E} f(\tilde X^y_s)$, which is $P_s f(y)$ by Step 1. Let $A \in \mathcal{G}_0$, and let first $f$ be bounded and continuous. For countably valued $\xi$ as in Step 3, the variable $\tilde X^{y_k}_s$ is independent of $\mathcal{G}_0$ by Step 1, so
$$ \mathbb{E}[f(\tilde X^\xi_s) ; A] = \sum_k \mathbb{E}[f(\tilde X^{y_k}_s) ; A \cap A_k] = \sum_k \varphi(y_k) \, \mathbb{P}(A \cap A_k) = \mathbb{E}[\varphi(\xi) ; A] . $$
For general $\xi$, apply this to $\xi_n$. As $n \to \infty$, $f(\tilde X^{\xi_n}_s) \to f(\tilde X^\xi_s)$ by the continuity of the flow, and $\varphi(\xi_n) \to \varphi(\xi)$ by @prop:ssde-feller, so dominated convergence gives $\mathbb{E}[f(Z_s) ; A] = \mathbb{E}[P_s f(\xi) ; A]$. The indicator of a closed set is a decreasing limit of bounded continuous functions, so the identity holds for it. The Borel sets $C$ for which it holds with $f = \mathbf{1}_C$ form a λ-system, and the closed sets form a π-system that generates the Borel sets, so by @thm:salg-pi-lambda it holds for all Borel sets, then for simple functions, and by uniform limits for bounded Borel $f$. This is part 1.

*Part 2.* If $\tau$ takes countably many values $t_k$, let $A \in \mathcal{F}_\tau$. Then $A \cap \{\tau = t_k\} \in \mathcal{F}_{t_k}$, and part 1 at each $t_k$ gives $\mathbb{E}[f(X^x_{\tau + s}) ; A] = \mathbb{E}[P_s f(X^x_\tau) ; A]$. For general $\tau$, let $\tau_n = 2^{-n} \lceil 2^n \tau \rceil$. These stopping times decrease to $\tau$, and $\mathcal{F}_\tau \subseteq \mathcal{F}_{\tau_n}$, so the identity holds with $\tau_n$ for every $A \in \mathcal{F}_\tau$. For bounded continuous $f$, both sides converge as $n \to \infty$, by the continuity of the paths, @prop:ssde-feller and dominated convergence. The step from continuous to Borel $f$ is as in Step 4.
:::

The functions $P_s$ form a semigroup: by the tower rule and part 1,
$$ P_{t + s} f(x) = \mathbb{E} \, \mathbb{E}[f(X^x_{t + s}) \mid \mathcal{F}_t] = \mathbb{E} \, P_s f(X^x_t) = P_t (P_s f)(x) . $$
So the solution is a Markov process with the transition semigroup $(P_t)$. Chapter 12 finds its generator, the operator $\mathcal{L}$ of Section 5.7. Step 1 returns in Chapter 6, where pathwise uniqueness gives uniqueness of the law even for solutions on different spaces.

::: check chk:ssde-markov
1. For $dX = dB$ in $\mathbb{R}$, write $P_s f(x)$ as an integral against the standard normal density.
2. Why does the proof need coefficients that do not depend on $t$? What replaces $P_s$ if they do?
:::
