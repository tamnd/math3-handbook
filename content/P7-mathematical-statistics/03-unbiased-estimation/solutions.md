---
title: Solutions
---

## Check yourself

::: answer chk:unbi-opening
1. The share is $\frac{2}{10} = 0.2$. The others are $e^{-2} = 0.1353$ and $0.9^{20} = 0.1216$.
2. As in @eq:unbi-silent-mean the mean of $a^S$ is $e^{-10\lambda(1 - a)}$. It is $e^{-2\lambda}$ for all $\lambda$ exactly for $a = 0.8$. The estimate $0.8^S$ is useful for the chance that the next two seconds have no particle.
3. With $x = \frac{\lambda}{10}$ the claim is $x < e^x - 1$, which is true for every $x > 0$.
:::

::: answer chk:unbi-umvu
1. Let $\theta_0 \in \Theta$, and let $U$ be an unbiased estimator of zero with a finite variance at $\theta_0$. Then $E_{\theta_0}((\delta_1 + \delta_2) U) = 0 + 0$. The variance of $\delta_1 + \delta_2$ is finite, so @thm:unbi-zero-covariance applies.
2. Since $p(2 - p) = 1 - (1 - p)^2$, we need $a = 1$ and $b - a = -1$. So $\delta(j) = 1$ for $j \ne 0$ and $\delta(0) = 0$. This is the indicator of $\{X \ne 0\}$.
3. $E_\theta X^2 = \theta^2 + 1$, so $X^2 - 1$ is unbiased. The statistic $X$ is complete and sufficient by @thm:smod-full-rank-complete, and the variance of $X^2$ is finite. So $X^2 - 1$ is the best one by @thm:unbi-convex-loss. For $\lvert X \rvert < 1$ it is a negative estimate of a square.
:::

::: answer chk:unbi-methods
1. By @ex:unbi-bernoulli it is $\binom72 / \binom{10}{2} = \frac{21}{45} = 0.4667$. This is less than $0.7^2 = 0.49$. The square of the share is too large on average, by $\frac{p(1 - p)}{10}$.
2. The estimate is $4 \cdot \frac54 - 1 = 4$. For $N = n = 4$ the variance is $0$, since the sample contains all numbers.
3. The mean of $a^S$ is $e^{-10\lambda(1 - a)}$, so $a = 0.7$. The estimate $0.7^S$ has values in $(0, 1]$ and decreases with $S$. It is useful, in contrast to the one from a single count.
:::

::: answer chk:unbi-information
1. The score of one toss $x \in \{0, 1\}$ is $\frac{x}{p} - \frac{1 - x}{1 - p} = \frac{x - p}{p(1 - p)}$. So the information in $n$ tosses about $p$ is $\frac{n}{p(1 - p)}$. For $\eta = \ln \frac{p}{1 - p}$ we have $\frac{dp}{d\eta} = p(1 - p)$. By @eq:unbi-reparametrize the information about $\eta$ is $n p(1 - p)$, the variance of the number of heads.
2. On $(0, \theta)$ the density is $\frac1\theta$, and the derivative of its logarithm is $-\frac1\theta$. The mean is $-\frac1\theta$ and not $0$, so part 4 fails.
3. At $\theta = 0$ the score is $X$. The conditional mean of $X$ given its sign is $\pm \sqrt{2/\pi}$, and this is the score of $T$. So $I_T(0) = \frac2\pi = 0.637$. The sign keeps about two thirds of the information.
:::

::: answer chk:unbi-cramer-rao
1. For a known $\theta_2$ it is $\frac{1}{I_{11}} = \frac12$. The inverse matrix is $\begin{pmatrix} 1 & -1 \\ -1 & 2 \end{pmatrix}$, so for an unknown $\theta_2$ it is $1$. Indeed $I_{11 \cdot 2} = 2 - 1 = 1$.
2. Here $\dot\psi = (1, -1)$, and the bound is $1 + 2 + 2 = 5$.
3. The statistic $cX$ has the mean $\psi(\theta) = c\theta$, so it is no unbiased estimator of $\theta$. The bound for it is $c \cdot 1 \cdot c = c^2$, and this is its variance.
:::

::: answer chk:unbi-hcr
1. Here $L = e^{h(X - \theta) - h^2/2}$. The mean of $L^2$ is $e^{2h^2 - h^2} = e^{h^2}$, so $\chi^2 = e^{h^2} - 1$. The bound is $\frac{h^2}{e^{h^2} - 1}$. It is below $1$ for every $h \ne 0$ and tends to $1$ for $h \to 0$. So the supremum is $1$, the Cramér-Rao bound.
2. For $n = 1$ we have $\frac{1}{1 - u} - 1 = \frac{u}{1 - u}$, and the function is $u(1 - u)$. The bound is $\frac{\theta^2}{4}$, for $u = \frac12$. The best unbiased estimator $2X$ has the variance $\frac{\theta^2}{3}$.
3. Now $h$ is an integer. The function $\frac{h^2}{e^{h^2} - 1}$ decreases in $\lvert h \rvert$, so the best bound is at $h = \pm 1$. It is $\frac{1}{e - 1} = 0.582$.
:::

::: answer chk:unbi-van-trees
1. Without data the best $T$ is a constant, and the smallest left side is the variance of the prior. So $\operatorname{Var} \theta \ge \frac{1}{J(w)}$ for a variable $\theta$ with the density $w$.
2. This density is not $0$ at the ends. So the integral of the derivative in @eq:unbi-parts leaves the terms at $\pm m$.
3. With the information $n$ the bound is $\frac{1}{n + \pi^2/m^2}$. It is at least $\frac{0.9}{n}$ exactly if $\frac{\pi^2}{m^2} \le \frac n9$, that is, for $m \ge \frac{3\pi}{\sqrt n} = \frac{9.42}{\sqrt n}$.
:::

::: answer chk:unbi-u-statistics
1. We have $2 \sum_{i < j} X_i X_j = n^2 \bar X^2 - \sum_i X_i^2 = n(n - 1) \bar X^2 - (n - 1) S^2$. So the U-statistic is $\bar X^2 - \frac{S^2}{n}$. It estimates $\mu^2$. Here $h_1(x) = \mu x$ and $\zeta_1 = \mu^2 \sigma^2$. If the law is not a unit mass, this is $0$ exactly for $\mu = 0$.
2. The kernel $h(x) = \mathbf{1}\{x \le t\}$ with $r = 1$ gives the share of the values up to $t$. Its variance is $\frac{\zeta_1}{n} = \frac{F(t)(1 - F(t))}{n}$.
3. The absolute values $1, 2, 4$ have the ranks $1, 2, 3$, and the positive values have the ranks $2$ and $3$. So $W^+ = 5$. The pairs $i \le j$ with a positive sum are $(2, 2)$, $(4, 4)$, $(-1, 2)$, $(-1, 4)$ and $(2, 4)$, which are also five.
:::

::: answer chk:unbi-random-effects
1. The batch means are $2$ and $6$, and the mean of all values is $4$. So $M_B = S_B = 2 \cdot (4 + 4) = 16$, $S_W = 2 + 8 = 10$ and $M_W = 5$. The estimates are $\hat\sigma^2 = 5$ and $\hat\sigma_A^2 = \frac{16 - 5}{2} = 5.5$.
2. The variance of $\bar X$ is $\frac{\tau^2}{30}$, and $M_B$ estimates $\tau^2$. So the standard deviation is about $\sqrt{11271.5/30} = 19.4$. Thirty independent values with the variance $M_W$ would give $\sqrt{2451.25/30} = 9.0$. The values of one batch are not independent.
3. About $\frac12$. Both mean squares have the mean $\sigma^2$, and for large $k$ the law of $M_B - M_W$ is nearly normal with the mean $0$.
:::

::: answer chk:unbi-computing
1. Let $f(t) = a + bt + ct^2$. Then $\frac{f(t + \varepsilon) - f(t - \varepsilon)}{2\varepsilon} = b + 2ct = f'(t)$. This is the case for $N(\theta, 1)$, where the logarithm of the density is $-\frac12 (x - \theta)^2$ plus a constant.
2. The score in $b$ loses the term $-\frac ab$, so its mean is $\frac{ab}{b^2} = 2$ and not $0$. The score in $a$ loses the term $-\ln b$, which is $0$ for $b = 1$, so its mean stays $0$. The program reports about $(0, 2)$ and a large $z$.
3. Here $\bar X^2 = 4$, and the values without one of the two are $9$ and $1$. So $\hat\psi_J = 2 \cdot 4 - \frac12 (9 + 1) = 3 = X_1 X_2$. It is the U-statistic with the kernel $xy$.
:::

## Exercises

::: solution exr:unbi-poisson-square
The sum $S$ is sufficient and complete, with the Poisson law of mean $n\lambda$. So $E_\lambda S(S - 1) = \sum_{s \ge 2} e^{-n\lambda} \frac{(n\lambda)^s}{(s - 2)!} = n^2 \lambda^2$. The best unbiased estimator is $\frac{S(S - 1)}{n^2}$. All moments of $S$ are finite.
:::

::: solution exr:unbi-exponential-information
The score of one value in $\beta$ is $-\frac1\beta + \frac{x}{\beta^2}$, with the variance $\frac{\beta^2}{\beta^4} = \frac{1}{\beta^2}$. So the information about $\beta$ is $\frac{n}{\beta^2}$. With $\beta = \frac1\rho$ and $\frac{d\beta}{d\rho} = -\frac{1}{\rho^2}$ the information about the rate $\rho$ is $n \rho^2 \cdot \frac{1}{\rho^4} = \frac{n}{\rho^2}$.

The mean $\bar X$ is unbiased for $\beta$ with the variance $\frac{\beta^2}{n}$, so it reaches the bound.

An estimator $T$ of $\rho$ that reaches the bound at each $\rho$ satisfies $T = \rho + \frac{\rho^2}{n} ( \frac n\rho - n \bar X ) = 2\rho - \rho^2 \bar X$ almost surely, by @thm:unbi-cramer-rao. (Its variance is $\frac{\rho^2}{n}$, so $E_\rho T^2$ is bounded near each $\rho$.) For two different rates this gives two different functions of $\bar X$, which would have to agree almost surely. Then $\bar X$ would be constant. So no unbiased estimator of the rate reaches the bound at each $\rho$.
:::

::: solution exr:unbi-normal-information
Let $Z = \frac{X - \mu}{\sigma}$. The scores in $\mu$ and $\sigma$ are $\frac Z\sigma$ and $\frac{Z^2 - 1}{\sigma}$. Since $E Z^2 = 1$, $E(Z^3 - Z) = 0$ and $E(Z^2 - 1)^2 = 3 - 2 + 1 = 2$, the matrix is $\operatorname{diag}(\frac{1}{\sigma^2}, \frac{2}{\sigma^2})$.

For $v = \sigma^2$ we have $\frac{d\sigma}{dv} = \frac{1}{2\sigma}$. By @eq:unbi-reparametrize the matrix in $(\mu, \sigma^2)$ is $\operatorname{diag}(\frac{1}{\sigma^2}, \frac{1}{2\sigma^4})$. So the bound for $\sigma^2$ from $n$ values is $\frac{2\sigma^4}{n}$.

By @eq:unbi-variance-of-variance the variance of $S^2$ is $\frac{2\sigma^4}{n - 1}$. It does not reach the bound for any $n$. Still $S^2$ is the best unbiased estimator, because $(\bar X, S^2)$ is sufficient and complete.
:::

::: solution exr:unbi-root
By @ex:unbi-bernoulli the mean of every statistic is a polynomial $g(p)$. The derivative of a polynomial is bounded on $(0, 1)$. The derivative $\frac{1}{2\sqrt p}$ of $\sqrt p$ is not. So $\sqrt p$ is not such a function.
:::

::: solution exr:unbi-exponential-of-mean
The mean $\bar X$ is sufficient and complete, with the law $N(\theta, \frac1n)$. Since $E_\theta e^{t \bar X} = e^{t\theta + t^2/(2n)}$, the best unbiased estimator is $\delta = e^{\bar X - 1/(2n)}$. Its second moment is $e^{-1/n} e^{2\theta + 2/n} = e^{2\theta + 1/n}$. So its variance is $e^{2\theta}(e^{1/n} - 1)$.

The information is $n$, and the derivative of $e^\theta$ is $e^\theta$. So the Cramér-Rao bound is $\frac1n e^{2\theta}$. It is smaller, because $e^x - 1 > x$ for $x > 0$.

Take $\theta' = \theta + h$ in @thm:unbi-hcr. Then $L = e^{nh(\bar X - \theta) - nh^2/2}$ and $\chi^2 = e^{nh^2} - 1$. For $h = \frac1n$ the bound is $\frac{e^{2\theta}(e^{1/n} - 1)^2}{e^{1/n} - 1}$. This is exactly the variance of $\delta$. The reason is that $L$ is a multiple of $e^{\bar X}$ for this $h$.
:::

::: solution exr:unbi-groups
Let $q = 1 - p$. By the first question of @chk:unbi-information the number of defective items has the information $\frac{10}{pq}$. The test is positive with the chance $g(p) = 1 - q^{10}$. This is one toss with the chance $g(p)$, so by @eq:unbi-reparametrize its information is
$$ \frac{g'(p)^2}{g(p)(1 - g(p))} = \frac{(10 q^9)^2}{(1 - q^{10}) \, q^{10}} = \frac{100 q^8}{1 - q^{10}} . $$
The share is $\frac{10 p q^9}{1 - q^{10}}$. For $p = 0.01$ it is $0.955$, and for $p = 0.2$ it is $0.301$. If defects are rare, one test of the group tells almost as much as ten single tests.
:::

::: solution exr:unbi-product
The information matrix for $(\alpha, \beta)$ is the unit matrix, and $\psi = \alpha\beta$ has $\dot\psi = (\beta, \alpha)$. So the bound is $\alpha^2 + \beta^2$.

The product $XY$ is unbiased. The pair $(X, Y)$ is sufficient and complete by @thm:smod-full-rank-complete, so $XY$ is the best unbiased estimator. Its variance is $(\alpha^2 + 1)(\beta^2 + 1) - \alpha^2 \beta^2 = \alpha^2 + \beta^2 + 1$.
:::

::: solution exr:unbi-equality-family
Let $\psi(\theta) = E_\theta T$. By @thm:unbi-cramer-rao $\psi$ is continuously differentiable, and for each $\theta$
$$ T = \psi(\theta) + \frac{\dot\psi(\theta)}{I(\theta)} \, s_\theta \quad P_\theta\text{-almost surely}. $$
If $\dot\psi(\theta) = 0$ for one $\theta$, then $T$ is constant $P_\theta$-almost surely. The null sets are the same for all parameters, so this is excluded. Hence $s_\theta = c(\theta)(T - \psi(\theta))$ almost surely, with the continuous function $c = I/\dot\psi$.

The exceptional set depends on $\theta$. Take the union $N$ of these sets for the rational $\theta \in \Theta$. It is a null set for all $P_\theta$, so $N \cap \mathcal{X}_0$ is a $\mu$-null set. For $x \in \mathcal{X}_0 \setminus N$ both sides are continuous in $\theta$ and agree for rational $\theta$. So they agree for all $\theta$. Integrate from $\theta_0$ to $\theta$:
$$ \begin{aligned} \ln p_\theta(x) - \ln p_{\theta_0}(x) &= a(\theta) T(x) - b(\theta) , \\ a(\theta) &= \int_{\theta_0}^\theta c(t) \, dt , \quad b(\theta) = \int_{\theta_0}^\theta c(t) \psi(t) \, dt . \end{aligned} $$
For $x \notin \mathcal{X}_0$ both densities are $0$.
:::

::: solution exr:unbi-location
Condition 1 holds with $\mathcal{X}_0 = \mathbb{R}$, and condition 2 holds because $f$ is continuously differentiable. The score is $s_\theta(x) = -\frac{f'(x - \theta)}{f(x - \theta)}$. So
$$ I(\theta) = \int \frac{f'(x - \theta)^2}{f(x - \theta)} \, dx = J , $$
which is finite and constant, hence continuous. This is condition 3.

For the logistic law $f = F' = F(1 - F)$ and $f' = f \, (1 - 2F)$. So $J$ is the mean of $(1 - 2F(X))^2$. The variable $F(X)$ is uniform on $(0, 1)$, and $J = \int_0^1 (1 - 2u)^2 \, du = \frac13$.
:::

::: solution exr:unbi-gini
Write $x = \frac12 + t$. Then $h_1(x) = \int_0^1 \lvert x - y \rvert \, dy = \frac{x^2 + (1 - x)^2}{2} = \frac14 + t^2$. For the uniform law $E t^2 = \frac{1}{12}$ and $E t^4 = \frac{1}{80}$. So the statistic estimates $\frac14 + \frac{1}{12} = \frac13$, and $\zeta_1 = \frac{1}{80} - \frac{1}{144} = \frac{1}{180}$.

Also $E(X_1 - X_2)^2 = 2 \cdot \frac{1}{12} = \frac16$, so $\zeta_2 = \frac16 - \frac19 = \frac{1}{18}$. By @eq:unbi-u-variance
$$ \operatorname{Var} U_n = \frac{2}{n(n - 1)} \Big( \frac{2(n - 2)}{180} + \frac{1}{18} \Big) = \frac{n + 3}{45 \, n (n - 1)} . $$
:::

::: solution exr:unbi-same-information
*Part 1.* Fix $\theta_0$. By part 3 of @thm:unbi-information-loss $s_\theta = v_\theta(T)$ $P_\theta$-almost surely, for each $\theta$. The exceptional set is a null set for all laws of the model.

Let $\theta \in \Theta$. The set $\Theta$ is open and connected, so there is a path $\gamma \colon [0, 1] \to \Theta$ of finitely many segments from $\theta_0$ to $\theta$. For $x \in \mathcal{X}_0$ the function $t \mapsto \ln p_{\gamma(t)}(x)$ is continuous, and it has a continuous derivative on each segment. Hence
$$ \ln p_\theta(x) - \ln p_{\theta_0}(x) = \int_0^1 \dot\gamma(t)^{\mathsf T} s_{\gamma(t)}(x) \, dt = \lim_{N \to \infty} \frac1N \sum_{j=1}^N \dot\gamma(\tfrac jN)^{\mathsf T} s_{\gamma(j/N)}(x) . $$
At the finitely many corners take $\dot\gamma = 0$. The points $\frac jN$ are countably many. So outside one null set we can replace each $s_{\gamma(j/N)}(x)$ by $v_{\gamma(j/N)}(T(x))$. The sums are then measurable functions of $T(x)$. Let $G_\theta(T(x))$ be their limit where it exists, and $0$ elsewhere. Then $p_\theta(x) = e^{G_\theta(T(x))} p_{\theta_0}(x)$ for $\mu$-almost every $x$. By @thm:smod-factorization $T$ is sufficient.

*Part 2.* Let $X = (Y, Z)$ with independent $Y$ and $Z$ in $\{0, 1\}$. Let $P_\theta(Y = 1) = \frac{1 + \theta}{4}$. Let $P_\theta(Z = 1)$ be $\frac14$ for $\theta < 1$ and $\frac34$ for $\theta > 2$. All four chances are positive and have continuous derivatives on $\Theta$, so the information conditions hold. The chance of $Z$ is constant near each $\theta$, so the score depends only on $Y$. For $T = Y$ we get $I_T = I$. But the law of $Z$ given $Y$ is not the same on the two intervals, so $T$ is not sufficient.
:::

::: solution exr:unbi-van-trees-vector
*The matrix $M$.* Let $v \ne 0$ and $v^{\mathsf T} M v = 0$. Both parts of $M$ are positive semidefinite, so $\int (v^{\mathsf T} \nabla u)^2 \, d\theta = 0$. Since $\nabla u$ is continuous, $u$ is constant on each line with the direction $v$. It is $0$ far away on the line, so $u = 0$. This contradicts $\int u^2 \, d\theta = 1$. So $M$ is positive definite.

*The identity.* Let the left side be finite. Where $u = 0$, the function $u \ge 0$ has a minimum, so $\nabla u = 0$ there. Let $D_\theta(x) = s_\theta(x) + \frac{2 \nabla u(\theta)}{u(\theta)}$, where the quotient is $0$ if $u(\theta) = 0$. Then $\nabla_\theta (p_\theta(x) w(\theta)) = D_\theta(x) \, p_\theta(x) \, w(\theta)$ for $x \in \mathcal{X}_0$. The function $(T(x) - \psi(\theta)) \, p_\theta(x) \, w(\theta)$ is continuously differentiable in $\theta$ and $0$ outside a compact subset of $\Theta$. So the integral of each partial derivative over $\mathbb{R}^k$ is $0$: integrate first over that coordinate. Hence
$$ \int (T(x) - \psi(\theta)) \, D_\theta(x) \, p_\theta(x) \, w(\theta) \, d\theta = \int \nabla\psi(\theta) \, p_\theta(x) \, w(\theta) \, d\theta . $$

*The inequality.* Let $Q$ be the law of $(\theta, X)$ with the density $p_\theta(x) w(\theta)$. Since $E_\theta s_\theta = 0$, the mixed terms vanish and
$$ \int D D^{\mathsf T} \, dQ = \int I w \, d\theta + 4 \int \nabla u \, \nabla u^{\mathsf T} \, d\theta = M . $$
So $(T - \psi) D$ is integrable under $Q$. The gradient of $\psi$ is bounded where $w > 0$. By @thm:fub-fubini the integral of the identity over $x$ gives $\int (T - \psi) D \, dQ = a$. For $c = M^{-1} a$ the Cauchy-Schwarz inequality gives
$$ \begin{aligned} (a^{\mathsf T} M^{-1} a)^2 &= \Big( \int (T - \psi) \, c^{\mathsf T} D \, dQ \Big)^2 \\ &\le \int (T - \psi)^2 \, dQ \cdot c^{\mathsf T} M c = \int (T - \psi)^2 \, dQ \cdot a^{\mathsf T} M^{-1} a . \end{aligned} $$
For $a \ne 0$ divide by $a^{\mathsf T} M^{-1} a > 0$. For $a = 0$ there is nothing to prove.
:::

::: solution exr:unbi-hcr-constant
Put $x = nu$. Then $n^2 B_n$ is the supremum over $0 < x < n$ of $\frac{x^2}{(1 - x/n)^{-n} - 1}$. Let $g(x) = \frac{x^2}{e^x - 1}$.

*Upper bound.* From $-\ln(1 - t) \ge t$ we get $(1 - \frac xn)^{-n} \ge e^x$. So $n^2 B_n \le \sup_{x > 0} g(x)$ for every $n$.

*Lower bound.* For a fixed $x > 0$ and $n > x$ we have $n^2 B_n \ge \frac{x^2}{(1 - x/n)^{-n} - 1} \to g(x)$. So the lower limit of $n^2 B_n$ is at least $\sup g$. Together $n^2 B_n \to \sup_{x > 0} g(x)$.

*The maximum.* The function $g$ is positive and tends to $0$ for $x \to 0$ and for $x \to \infty$. So it has a maximum, and there $g'(x) = 0$. This means $2x(e^x - 1) = x^2 e^x$, or $x = 2(1 - e^{-x})$. The function $x - 2(1 - e^{-x})$ is $0$ at $0$, has the slope $-1$ there, is strictly convex and tends to infinity. So it has exactly one positive zero, $x = 1.5936$, and $g(1.5936) = 0.6476$. The best distance is $u \approx \frac{1.59}{n}$.
:::

::: solution exr:unbi-negative-chance
`NegativeChance(6, 5, ratio)` and `NegativeChance(15, 2, ratio)` give

| ratio $\sigma_A^2/\sigma^2$ | $0$ | $0.1$ | $0.2$ | $0.5$ | $1$ | $2$ |
| --- | --- | --- | --- | --- | --- | --- |
| six batches of five | $0.561$ | $0.348$ | $0.227$ | $0.084$ | $0.028$ | $0.007$ |
| fifteen batches of two | $0.502$ | $0.369$ | $0.267$ | $0.102$ | $0.023$ | $0.002$ |

For six batches the chance is below $0.05$ for ratios above about $0.71$, and for fifteen batches above about $0.73$. For the ratios $0.1$, $0.2$ and $0.5$ six batches of five have the smaller chance, and for the ratios $1$ and $2$ fifteen batches of two.
:::

::: solution exr:unbi-lean
By the theorem of Pythagoras $\lVert d + u \rVert^2 = \lVert d \rVert^2 + \lVert u \rVert^2$.

```lean
example {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℝ H] (Z : Submodule ℝ H)
    (d : H) (hd : ∀ u ∈ Z, inner ℝ d u = 0) (u : H) (hu : u ∈ Z) :
    ‖d‖ ≤ ‖d + u‖ := by
  have h : ‖d + u‖ ^ 2 = ‖d‖ ^ 2 + ‖u‖ ^ 2 := by
    rw [norm_add_sq_real, hd u hu]
    ring
  have h' : ‖d‖ ^ 2 ≤ ‖d + u‖ ^ 2 := by
    rw [h]
    exact le_add_of_nonneg_right (sq_nonneg ‖u‖)
  exact (sq_le_sq₀ (norm_nonneg d) (norm_nonneg (d + u))).mp h'
```
:::
