---
title: Criteria without a derivative
---

The function $\operatorname{sgn}(x - \theta)$ jumps, so the median does not satisfy the classical conditions. But its criterion is convex. Nils Lid Hjort and David Pollard showed that this makes the proof short [@hjortpollard1993].

## A convex function near a quadratic one

::: theorem thm:mzes-convex-normal (Limit laws for convex criteria) {lean="none: Mathlib has no asymptotic theory of estimators"}
1. Let $A_n$ be random convex functions on $\mathbb{R}^k$ with real values and
$$ A_n(h) = \tfrac12 h^{\mathsf T} V h + U_n^{\mathsf T} h + C_n + r_n(h) , $$ {#eq:mzes-quadratic}
where $V$ is symmetric and positive definite, $U_n = O_P(1)$, the $C_n$ are random numbers, and $r_n(h) \to 0$ in probability for each $h$. If $A_n(\hat h_n) \le \inf A_n + o_P(1)$, then $\hat h_n = - V^{-1} U_n + o_P(1)$.
2. Let $X_1, X_2, \ldots$ be independent real variables with one law. Let $\rho$ be convex on $\mathbb{R}$, and let $\psi(u)$ lie between its left and its right derivative at $u$. Let $\lambda(s) = E \, \psi(X_1 - \theta_0 - s)$. Suppose that $E \, \psi(X_1 - \theta_0 - s)^2 < \infty$ for all $s$ near $0$, that $\lambda(0) = 0$, and that $\lambda$ has a derivative $\lambda'(0) = -V < 0$. If $\sum_i \rho(X_i - \hat\theta_n) \le \inf_\theta \sum_i \rho(X_i - \theta) + o_P(1)$, then
$$ \sqrt n \, (\hat\theta_n - \theta_0) \Rightarrow N \Big( 0, \frac{E \, \psi(X_1 - \theta_0)^2}{V^2} \Big) . $$ {#eq:mzes-location-law}
:::

::: proof
*Part 1.* The functions $A_n(h) - U_n^{\mathsf T} h - C_n$ are convex, and they converge to $\frac12 h^{\mathsf T} V h$ at each point. By @lem:mzes-convexity $\Delta_n = \sup \{ \lvert r_n(h) \rvert : \lvert h \rvert \le K \} \to 0$ in probability for each $K$. Let $a_n = - V^{-1} U_n$. The quadratic part of $A_n$ is $\frac12 (h - a_n)^{\mathsf T} V (h - a_n)$ plus a term without $h$. Let $\lambda_1 > 0$ be the least eigenvalue of $V$ and $0 < \delta < 1$. If $\lvert a_n \rvert \le K - 1$, then each $h$ with $\lvert h - a_n \rvert = \delta$ has
$$ A_n(h) - A_n(a_n) \ge \tfrac12 \lambda_1 \delta^2 - 2 \Delta_n . $$
If the right side is positive, then by convexity this bound holds for all $h$ outside the ball around $a_n$ with the radius $\delta$, as in @eq:mzes-cone. So $\lvert \hat h_n - a_n \rvert < \delta$, up to an event whose chance goes to $0$, and up to $P(\lvert a_n \rvert > K - 1)$. Since $a_n = O_P(1)$, this last chance is as small as we like for large $K$ and all large $n$.

*Part 2.* Let $Y_i = X_i - \theta_0$ and $h = \sqrt n (\theta - \theta_0)$. The function
$$ A_n(h) = \sum_{i = 1}^n \Big( \rho \big( Y_i - \tfrac{h}{\sqrt n} \big) - \rho(Y_i) \Big) $$
is convex, with the lowest points of the criterion. For $s = h/\sqrt n$ we have $\rho(Y - s) - \rho(Y) = - \int_0^s \psi(Y - u) \, du = - s \psi(Y) + R$ with
$$ R = \int_0^s \big( \psi(Y) - \psi(Y - u) \big) \, du , \qquad 0 \le R \le \lvert s \rvert \, \lvert \psi(Y) - \psi(Y - s) \rvert , $$ {#eq:mzes-remainder}
since $\psi$ is nondecreasing. We compute the mean and the variance of the sum of the remainders $R_i$. By Fubini's theorem $E R = - \int_0^s \lambda(u) \, du = \frac12 V s^2 + o(s^2)$, so $\sum_i E R_i \to \frac12 V h^2$. The variance of the sum is at most $n E R^2 \le h^2 E \lvert \psi(Y) - \psi(Y - s) \rvert^2$. For $s \downarrow 0$ the difference $\psi(Y) - \psi(Y - s) \ge 0$ decreases to a limit $J \ge 0$. Its mean $\lambda(0) - \lambda(s)$ goes to $0$, so $J = 0$ almost surely. By dominated convergence the mean of the square goes to $0$ too. The case $s \uparrow 0$ is the same. So $\sum_i R_i \to \frac12 V h^2$ in probability, and @eq:mzes-quadratic holds with $k = 1$, $C_n = 0$ and $U_n = - \frac{1}{\sqrt n} \sum_i \psi(Y_i)$. Here $E \psi(Y_i) = \lambda(0) = 0$. By part 1 and the central limit theorem $\sqrt n (\hat\theta_n - \theta_0) = - U_n / V + o_P(1)$ has the limit law @eq:mzes-location-law.
:::

The function $\psi$ may jump. Only its mean $\lambda$ needs a derivative, and only at one point. The mean smooths the jumps.

::: example ex:mzes-quantiles (Quantiles and Huber's estimator)
*Quantiles.* Let $\psi(u) = \tau - \mathbf{1}\{u < 0\}$, and let the distribution function $F$ have a derivative $f(\xi) > 0$ at the $\tau$-quantile $\xi$. Then $\lambda(s) = \tau - P(X < \xi + s)$, $V = f(\xi)$ and $E \psi^2 = \tau (1 - \tau)$. So the sample quantile has
$$ \sqrt n \, (\hat\xi_n - \xi) \Rightarrow N \Big( 0, \frac{\tau (1 - \tau)}{f(\xi)^2} \Big) . $$ {#eq:mzes-quantile-law}
This is @prop:sdist-quantile-asymptotic, with a condition at one point only. The median has the variance $1/(4 f(\xi)^2)$. This is $\frac\pi2 = 1.571$ for $N(0, 1)$ and $\frac{\pi^2}{4} = 2.467$ for the Cauchy law.

*Huber's estimator.* Let $\psi(u) = \max(-k, \min(k, u))$, and let the law of $Y = X - \theta_0$ be symmetric without mass at $\pm k$. Then $V = P(\lvert Y \rvert < k)$, and the variance of the limit law is
$$ \frac{E \min(Y^2, k^2)}{P(\lvert Y \rvert < k)^2} . $$ {#eq:mzes-huber-variance}
For $N(0, 1)$ and $k = 1.345$ it is $1/0.950$. So for normal data Huber's estimator keeps $95$ percent of the efficiency of the mean.
:::

## The least sum of absolute errors

The question of P2 on fits that resist outliers (@thm:nlm-gauss-markov is about linear estimators only) has this answer for regression.

::: example ex:mzes-lad (Regression with absolute errors)
Let $y_i = z_i^{\mathsf T} \beta_0 + e_i$ with fixed vectors $z_i \in \mathbb{R}^k$. The errors $e_i$ are independent with one distribution function $F$, with $F(0) = \frac12$ and a derivative $f(0) > 0$ at $0$. Let $\frac1n \sum_{i \le n} z_i z_i^{\mathsf T} \to Q$ with a positive definite $Q$, and $\max_{i \le n} \lvert z_i \rvert / \sqrt n \to 0$. Let $\hat\beta_n$ be a lowest point of $\sum_i \lvert y_i - z_i^{\mathsf T} \beta \rvert$. Then
$$ \sqrt n \, (\hat\beta_n - \beta_0) \Rightarrow N \Big( 0, \frac{1}{4 f(0)^2} Q^{-1} \Big) . $$ {#eq:mzes-lad-law}
*Proof.* Let $h = \sqrt n (\beta - \beta_0)$ and $c_i = z_i^{\mathsf T} h / \sqrt n$, and let $c = \max_i \lvert c_i \rvert$. Then $c \to 0$. The convex function is
$$ A_n(h) = \sum_i \big( \lvert e_i - c_i \rvert - \lvert e_i \rvert \big) = - \sum_i c_i \operatorname{sgn}(e_i) + \sum_i R_i $$
with $R_i = 2 \int_0^{c_i} (\mathbf{1}\{e_i \le u\} - \mathbf{1}\{e_i \le 0\}) \, du$ almost surely. So $E R_i = 2 \int_0^{c_i} (F(u) - F(0)) \, du = f(0) c_i^2 + o(1) c_i^2$, where the term $o(1)$ is uniform in $i$ because $c \to 0$. Hence $\sum_i E R_i \to f(0) \, h^{\mathsf T} Q h$. Further $0 \le R_i \le 2 \lvert c_i \rvert \mathbf{1}\{\lvert e_i \rvert \le c\}$, so the variance of the sum is at most $4 \sum_i c_i^2 \, P(\lvert e_1 \rvert \le c) \to 0$. So @eq:mzes-quadratic holds with $V = 2 f(0) Q$ and $U_n = - \frac{1}{\sqrt n} \sum_i z_i \operatorname{sgn}(e_i)$. For $a \ne 0$ the terms of $a^{\mathsf T} U_n$ have a bound that goes to $0$, and the variance goes to $a^{\mathsf T} Q a$. By @thm:lind-lindeberg-feller and @thm:chf-cramer-wold $U_n \Rightarrow N(0, Q)$. Part 1 of @thm:mzes-convex-normal gives the limit law of $V^{-1} U_n$, and this is @eq:mzes-lad-law.
:::

Least squares has the limit variance $\sigma^2 Q^{-1}$ if the errors have the variance $\sigma^2$. The two differ by the factor $1/(4 f(0)^2 \sigma^2)$, as for the median and the mean (@prop:pest-median-efficiency). With absolute errors a large $e_i$ has a bounded effect. A bad vector $z_i$ is another matter: one point far out in the design can still pull the whole fit. For other quantiles of $y$ given $z$ replace the absolute value by the check function [@koenker1978].

::: check chk:mzes-least-absolute
1. Compute the variance of the limit law of the median for the uniform law on $(0, 1)$ and for the density $\frac12 e^{-\lvert x \rvert}$.
2. Where does part 2 of @thm:mzes-convex-normal fail for the median of a fair coin with the values $0$ and $1$?
3. In @ex:mzes-lad, let $k = 1$ and $z_i = 2^i$. Which condition fails?
:::
