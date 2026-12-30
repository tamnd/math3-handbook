---
title: Gaussian processes and the definition
---

The limits in @prop:brown-walk-fdd are Gaussian vectors with the covariance $\min(t_i, t_j)$. A family of random variables whose finite subfamilies are all Gaussian vectors has a name.

::: definition def:brown-gaussian-process (Gaussian process)
Let $T$ be a set. A family $(X_t)_{t \in T}$ of random variables on one probability space is a **Gaussian process** if for all $t_1, \ldots, t_m \in T$ the vector $(X_{t_1}, \ldots, X_{t_m})$ is a Gaussian vector (@def:lind-gaussian-vector). Its mean function is $\mu(t) = \mathbb{E} X_t$, and its covariance function is $c(s, t) = \operatorname{Cov}(X_s, X_t)$.
:::

::: lean def:brown-gaussian-process
:::

The law of a Gaussian vector is fixed by its mean and its covariance. So $\mu$ and $c$ fix all the laws $\mathbb{P}\big((X_{t_1}, \ldots, X_{t_m}) \in A\big)$, the finite-dimensional laws of the process. The covariance function is positive semidefinite: for $a_1, \ldots, a_m \in \mathbb{R}$,
$$ \sum_{i, j} a_i a_j \, c(t_i, t_j) = \operatorname{Var}\Big( \sum_i a_i X_{t_i} \Big) \ge 0 . $$
Conversely, let $\mu$ be a function and $c$ a positive semidefinite symmetric function on $T \times T$. For $t_1, \ldots, t_m$ take the law $N\big((\mu(t_i)), (c(t_i, t_j))\big)$, which exists by part 1 of @prop:lind-gaussian-linear. These laws are consistent, since a sub-vector of a Gaussian vector is Gaussian with the sub-matrix as its covariance. For countable $T$, Kolmogorov's extension theorem (@thm:indep-kolmogorov-extension) gives a Gaussian process with the mean $\mu$ and the covariance $c$. The same proof works for any set $T$ [@durrett2019].

For $T = [0, \infty)$ and $c(s, t) = \min(s, t)$ the positivity has a short proof. Since $\min(s, t) = \int_0^\infty \mathbf{1}_{[0, s]}(u) \mathbf{1}_{[0, t]}(u) \, du$,
$$ \sum_{i, j} a_i a_j \min(t_i, t_j) = \int_0^\infty \Big( \sum_i a_i \mathbf{1}_{[0, t_i]}(u) \Big)^2 du \ge 0 . $$ {#eq:brown-min-psd}
@fig:brown-covariance draws the function $\min(s, t)$ and checks it against walks.

::: figure fig:brown-covariance {fig=p3-brown-covariance width=1.0 panels=2}
The covariance $\min(s, t)$, from numpy seed $2$. (a) The square $[0, 1]^2$ shaded by $\min(s, t)$, darker for larger values, with the level lines at $\frac14$, $\frac12$ and $\frac34$. Each level line has a corner on the diagonal. (b) The sections $t \mapsto \min(s, t)$ for $s = \frac14, \frac12, \frac34$. The dots are sample covariances of $W_{64}(s)$ and $W_{64}(t)$ over $20\,000$ walks, at $t = k/8$.
:::

## Brownian motion

::: definition def:brown-brownian (Brownian motion)
A family $(B_t)_{t \ge 0}$ of random variables is a **Brownian motion** if

1. it is a Gaussian process with the mean $0$ and the covariance $\operatorname{Cov}(B_s, B_t) = \min(s, t)$, and
2. for almost every $\omega$, the path $t \mapsto B_t(\omega)$ is continuous on $[0, \infty)$.
:::

::: lean def:brown-brownian
:::

Since $\operatorname{Var} B_0 = 0$, we have $B_0 = 0$ almost surely. The standard equivalent definition uses increments.

::: proposition prop:brown-increments (Brownian motion by its increments)
Let $(B_t)_{t \ge 0}$ be a family of random variables. Then part 1 of @def:brown-brownian holds if and only if $B_0 = 0$ almost surely and, for all $0 = t_0 < t_1 < \cdots < t_m$, the increments $B_{t_i} - B_{t_{i-1}}$ are independent with the laws $N(0, t_i - t_{i-1})$.
:::

::: proof
Suppose part 1 holds. The vector of increments is a linear image of $(B_{t_0}, \ldots, B_{t_m})$, so it is Gaussian by part 2 of @prop:lind-gaussian-linear. Its variances are $t_i - 2 t_{i-1} + t_{i-1} = t_i - t_{i-1}$. For $i < j$, $t_{i-1} < t_i \le t_{j-1} < t_j$, so
$$ \operatorname{Cov}(B_{t_i} - B_{t_{i-1}}, B_{t_j} - B_{t_{j-1}}) = t_i - t_i - t_{i-1} + t_{i-1} = 0 . $$
By @prop:lind-uncorrelated-independent the increments are independent.

Conversely, independent normal variables form a Gaussian vector, since the characteristic function of the vector is the product of the factors $e^{-u_i^2 (t_i - t_{i-1})/2}$. For $0 < t_1 < \cdots < t_m$ the vector $(B_{t_1}, \ldots, B_{t_m})$ is the image of the increments under the matrix of ones below the diagonal. So it is Gaussian with the covariance $\min(t_i, t_j)$, by the computation at the end of the proof of @prop:brown-walk-fdd. Any finite set of times sorts into this form, with $B_0 = 0$ added.
:::

::: lean prop:brown-increments
:::

So $B_t - B_s \sim N(0, t - s)$ for $s < t$, and the increment over a time $h$ has the size $\sqrt{h}$, much larger than $h$ for small $h$. This already hints that the paths are rough. In Mathlib, part 1 of the definition is `ProbabilityTheory.IsPreBrownianReal`, and `IsBrownianReal` adds the continuous paths.

## Continuity is a separate demand

The finite-dimensional laws do not decide whether the paths are continuous. Let $B$ be a Brownian motion, and let $U$ be uniform on $[0, 1]$ and independent of $B$. Put
$$ B'_t = B_t + \mathbf{1}_{\{t = U\}} . $$
For each fixed $t$, $\mathbb{P}(B'_t \ne B_t) = \mathbb{P}(U = t) = 0$. So any finite family $(B'_{t_1}, \ldots, B'_{t_m})$ equals $(B_{t_1}, \ldots, B_{t_m})$ almost surely, and $B'$ satisfies part 1. But almost no path of $B'$ is continuous, since each path jumps by $1$ at $U$.

The process that Kolmogorov's theorem builds lives on $\mathbb{R}^{[0, \infty)}$ with the product σ-algebra. Each event in that σ-algebra is decided by the values at countably many times, since such events form a σ-algebra that contains the cylinders. The set of continuous functions is not of this kind. So that construction cannot give continuous paths. We need a direct construction, and @sec:brown-levy gives one.

::: check chk:brown-definition
1. Let $B$ be a Brownian motion. Find the law of $B_3 - B_1$ and the covariance of $B_1$ and $B_3 - B_1$.
2. Is $c(s, t) = \max(s, t)$ positive semidefinite on $[0, \infty)$? Test the times $1$ and $2$ with $a = (1, -1)$.
3. Let $X_t = tZ$ with $Z \sim N(0, 1)$. Is $X$ a Gaussian process? Find its covariance, and say why it is not a Brownian motion.
:::
