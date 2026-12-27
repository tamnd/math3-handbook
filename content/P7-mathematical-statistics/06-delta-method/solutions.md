---
title: Solutions
---

## Check yourself

::: answer chk:dlth-opening
1. The expected counts are $7.5$ and $12.5$ in each row. So $G = 2 \big( 10 \ln \frac{10}{7.5} + 10 \ln \frac{10}{12.5} + 5 \ln \frac{5}{7.5} + 15 \ln \frac{15}{12.5} \big) = 2.706$.
2. None. In $X^2$ and $G$ the terms only change their order. The number $\hat\beta$ changes its sign, and $W$ contains its square.
3. $W$, because $\hat\beta$ contains the logarithm of the count and its variance the inverse count. In $G$ the term $0 \ln 0$ is $0$.
:::

::: answer chk:dlth-delta
1. The derivatives at $3$ are $6$ and $e^3$. The limit laws are $N(0, 144)$ and $N(0, 4 e^6)$.
2. Yes. For each $\varepsilon > 0$ we have $P(X_n \ne 0) = \frac1n \to 0$, so even $X_n = o_P(1)$. But $E X_n = 1$ for every $n$.
3. We have $n^{1/4} \lvert T_n \rvert^{1/2} = \lvert \sqrt n \, T_n \rvert^{1/2} \Rightarrow \lvert Z \rvert^{1/2}$ with a standard normal $Z$, by @thm:wconv-mapping. The function $\lvert t \rvert^{1/2}$ has no derivative at $0$.
:::

::: answer chk:dlth-quantiles
1. Here $f(q) = 1$ and $p = \frac12$, so the variance is $\frac14$.
2. Almost surely no datum lies in $(1, 2]$. So the sample median is at most $1$ if $F_n(1) \ge \frac12$, and at least $2$ otherwise. Both cases have a chance that goes to $\frac12$.
3. In the definition of $Z_n(t)$ and in the limit $t_n \to t$. For $f(q) = 0$ the error $\hat q_n - q$ is larger than the order $1/\sqrt n$.
:::

::: answer chk:dlth-projections
1. $\mu_2 X_1 + \mu_1 X_2 - \mu_1 \mu_2$.
2. For a fixed $x$ we have $E \max(x, X_2) = x \cdot x + \int_x^1 u \, du = x^2 + \frac12 (1 - x^2) = \frac12 (1 + x^2)$.
3. The number $\theta$ and the function $h_1$. Both depend on the unknown law, so $\hat U_n$ is a tool for proofs and not an estimate.
:::

::: answer chk:dlth-rank
1. We have $\bar c = \frac nN$ and $C_N^2 = n - N \bar c^2 = n - \frac{n^2}{N} = \frac{mn}{N}$.
2. $T_n = R_1/(n + 1)$, and $R_1$ is uniform on $1, \ldots, n$. The limit law is the uniform law on $(0, 1)$. Condition @eq:dlth-noether fails: the maximum is $1 - \frac1n$.
3. For the four pairs $(0, 0)$, $(0, 1)$, $(1, 0)$, $(1, 1)$ both sides are $\frac12, 1, 0, \frac12$. So $\hat\theta$ is a sum of functions of single observations. It is its own projection, and $\rho_{mn} = 0$.
:::

::: answer chk:dlth-wilks
1. Two: the three equal means satisfy two equations.
2. Here $r = k$ and $\hat\theta^0 = \theta_0$. The statistics are $2(\ell_n(\hat\theta) - \ell_n(\theta_0))$, $n (\hat\theta - \theta_0)^{\mathsf T} I(\hat\theta) (\hat\theta - \theta_0)$ and $n (P_n s_{\theta_0})^{\mathsf T} I(\theta_0)^{-1} P_n s_{\theta_0}$.
3. In step 2. The true point $\theta_0$ lies in $\Theta_0$, so $\hat\theta^0$ can be consistent and its log-likelihood is at least about $\ell_n(\theta_0)$.
:::

::: answer chk:dlth-pearson
1. $8 - 1 - 2 = 5$.
2. The information $A^{\mathsf T} A$ would not be invertible, and $\hat\theta$ would not be unique. If $\pi$ depends on $\theta_1 + \theta_2$ only, there is in truth one parameter, and it costs one degree of freedom.
3. The cells say only that $4$ counts are at least $3$. The mean $0.61$ uses that these counts are $3, 3, 3$ and $4$.
:::

::: answer chk:dlth-boundary
1. The wrong law $\chi^2_1$ gives $0.078$. The right law gives the half, $0.039$.
2. For $\alpha = \frac\pi2$. Then $\cos \alpha = 0$ and $I_{12} = 0$: the two estimates are independent in the limit.
3. Without the restriction $\theta_0$ is an inner point of $B$, the estimate of $\theta_1$ may be negative, and its limit law is normal. So the limit law is $\chi^2_1$. This test also rejects for a large negative estimate, and so it wastes half of its level.
:::

::: answer chk:dlth-f-test
1. For an observation in the group $j$ we have $h_{ii} = 1/n_j$. The largest one goes to $0$ if and only if the smallest group size goes to infinity.
2. The trace of a projection is its rank $p$. So $p/n$ is the mean of the $h_{ii}$, and it goes to $0$ if the largest one does.
3. In the limit of $\operatorname{RSS}/(n - p)$, and in the covariance matrix $\sigma^2 U^{\mathsf T} U = \sigma^2 \mathbf{1}_q$ of $S_n$.
:::

::: answer chk:dlth-bootstrap
1. For $x = \pm 1$. The term is an even function of $x$. So it cancels in $P(\lvert \cdot \rvert \le x)$, and the skewness does not matter at this order.
2. In the bound $\varepsilon/\tau$ for the last term. For $\tau = 0$ the function $\Phi_\tau$ jumps at $0$, and also the convergence to it is not uniform.
3. The point mass at $0$, because all $X_i^*$ are equal to $\bar X$.
:::

::: answer chk:dlth-computing
1. The mean, and $\frac1n \big( \sum_i (x_i - \bar x)^2 \big)^{1/2}$. This is the standard deviation with the divisor $n$, divided by $\sqrt n$.
2. For $t = (\varphi(\bar X) - \varphi(\mu))/\mathrm{se}$ we have $\varphi(\mu) = \varphi(\bar X) - t \, \mathrm{se}$. The largest $t$ gives the smallest $\varphi(\mu)$.
3. One call of @alg:dlth-delta needs $2 \cdot 5 + 1 = 11$ values. With the call for the data itself there are $11 \cdot 4001 = 44011$.
:::

## Exercises

::: solution exr:dlth-reciprocal
The derivatives of $1/t$ and $\ln t$ at $\mu$ are $-1/\mu^2$ and $1/\mu$. By the central limit theorem and @thm:dlth-delta the limit laws are $N(0, \sigma^2/\mu^4)$ and $N(0, \sigma^2/\mu^2)$. For $\bar X \le 0$ the logarithm is not defined. The chance of this goes to $0$, so any value may be used there.

For exponential data $\sigma = \mu$, so the second law is $N(0, 1)$ and has no unknown. The interval $\bar X e^{\pm 1.96/\sqrt n}$ for $\mu$ needs no estimate of the variance.
:::

::: solution exr:dlth-square
Let $\varphi(t) = t^2$. For $\mu \ne 0$ the derivative is $2 \mu$, so $\sqrt n \, (\bar X^2 - \mu^2) \Rightarrow N(0, 4 \mu^2 \sigma^2)$. For $\mu = 0$ the derivative is $0$ and $H = 2$. By @thm:dlth-second-order $n \bar X^2 \Rightarrow \sigma^2 Z^2$ with a standard normal $Z$. So $n \bar X^2/\sigma^2 \Rightarrow \chi^2_1$, and the rate is $n$ and not $\sqrt n$.
:::

::: solution exr:dlth-log-odds
The function $\ln \frac{p}{1 - p}$ has the derivative $\frac{1}{p(1 - p)}$, and $\sqrt{n_1} \, (\hat p_1 - p_1) \Rightarrow N(0, p_1 (1 - p_1))$. By @thm:dlth-delta the error of $\ln \frac{\hat p_1}{1 - \hat p_1}$, multiplied by $\sqrt{n_1}$, has the limit law $N(0, 1/(p_1(1 - p_1)))$. Let
$$ v_1 = \frac{1}{n_1 p_1 (1 - p_1)} = \frac{1}{n_1 p_1} + \frac{1}{n_1 (1 - p_1)} , $$
and let $v_2$ be the same for the second group. The counts in the first row divided by $n_1 p_1$ and by $n_1 (1 - p_1)$ converge to $1$. So the sum of the inverse counts, divided by $v_1 + v_2$, converges to $1$ in probability.

The two groups are independent, and $\hat\beta - \beta$ is the difference of the two errors. Divided by $\sqrt{v_1 + v_2}$ it is $a A_n - b B_n$ with $a^2 + b^2 = 1$ and independent $A_n, B_n \Rightarrow N(0, 1)$. The numbers $a, b$ may depend on $n$. On a subsequence on which they converge, the limit law is $N(0, 1)$. So it is $N(0, 1)$ for the whole sequence.

For the table the standard error is $\sqrt{0.475} = 0.689$. The interval for $\beta$ is $1.504 \pm 1.96 \cdot 0.689$, that is, $(0.153, 2.855)$. The interval for the odds ratio is $(1.17, 17.4)$.
:::

::: solution exr:dlth-median-mean
The error of the mean, multiplied by $\sqrt n$, is $G_n (x - \mu)$. The density at the median is $f = \frac{1}{\sigma \sqrt{2 \pi}}$, so by @thm:dlth-bahadur the error of the median belongs to the function $g(x) = (\frac12 - \mathbf{1}\{x \le \mu\})/f$. The variance of $g$ is $\frac{1}{4 f^2} = \frac\pi2 \sigma^2$. The covariance is
$$ \frac1f E (X - \mu) \big( \tfrac12 - \mathbf{1}\{X \le \mu\} \big) = \frac{1}{2f} E \lvert X - \mu \rvert = \frac{\sigma \sqrt{2 \pi}}{2} \cdot \sigma \sqrt{\frac2\pi} = \sigma^2 . $$
So the limit law of the pair is normal with the mean $0$ and the covariance matrix $\sigma^2 \begin{pmatrix} \pi/2 & 1 \\ 1 & 1 \end{pmatrix}$. The covariance of the difference with the mean is $\sigma^2 - \sigma^2 = 0$. In a normal limit law this gives independence.
:::

::: solution exr:dlth-gini
The kernel is $h(x, y) = \lvert x - y \rvert$ with the order $2$, and $E h^2 < \infty$. By @thm:dlth-u-statistics $\sqrt n \, (U_n - \theta) \Rightarrow N(0, 4 \zeta_1)$ with $\theta = E \lvert X_1 - X_2 \rvert$ and $\zeta_1 = \operatorname{Var} h_1(X_1)$, $h_1(x) = E \lvert x - X_2 \rvert$.

For the exponential law and $x \ge 0$
$$ h_1(x) = \int_0^x (x - y) e^{-y} \, dy + \int_x^\infty (y - x) e^{-y} \, dy = (x - 1 + e^{-x}) + e^{-x} . $$
So $\theta = 1 - 1 + 2 \cdot \frac12 = 1$. With $E e^{-X} = \frac12$, $E e^{-2X} = \frac13$ and $E X e^{-X} = \frac14$ we get $\operatorname{Var} e^{-X} = \frac1{12}$ and $\operatorname{Cov}(X, e^{-X}) = \frac14 - \frac12 = -\frac14$. So
$$ \zeta_1 = \operatorname{Var} X + 4 \operatorname{Var} e^{-X} + 4 \operatorname{Cov}(X, e^{-X}) = 1 + \tfrac13 - 1 = \tfrac13 . $$
The limit law is $N(0, \frac43)$.
:::

::: solution exr:dlth-poisson-tests
The score is $\frac x\theta - 1$ and the information is $\frac1\theta$. The estimate is $\bar x = \frac{50}{40} = 1.25$. With $\theta_0 = 1$
$$ \begin{aligned} Q^L &= 2 n \big( \bar x \ln \tfrac{\bar x}{\theta_0} - \bar x + \theta_0 \big) = 80 \, (0.2789 - 0.25) = 2.314 , \\ Q^W &= n (\bar x - \theta_0)^2 / \bar x = 2.5/1.25 = 2.000 , \\ Q^S &= n (\bar x - \theta_0)^2 / \theta_0 = 40 \cdot 0.0625 = 2.500 . \end{aligned} $$
All three are below $3.841$. No test rejects at $5$ percent.

If all counts are $0$, then $\bar x = 0$ and the estimated variance is $0$. So $Q^W$ is infinite for every $\theta_0 > 0$, although small values of $\theta_0$ agree with the data.
:::

::: solution exr:dlth-invariance
The log-likelihood in the parameter $\eta$ is $\ell_n(g^{-1}(\eta))$. It has the same supremum, so the statistic for the value $g(t)$ is equal to the old statistic for the value $t$. So $g(t)$ is in the new set if and only if $t$ is in the old one. An increasing continuous $g$ maps the ends of an interval to the ends.

The mean $1.25$ has the standard error $\sqrt{1.25/40} = 0.1768$. The direct interval of Wald is $(0.904, 1.596)$. By the delta method the logarithm has the standard error $0.1768/1.25 = 1/\sqrt{50}$. This gives $1.25 \, e^{\pm 1.96/\sqrt{50}}$, that is, $(0.947, 1.649)$. The two intervals differ, so Wald's method depends on the parameter.
:::

::: solution exr:dlth-symmetry
For $i < j$ let $S_{ij} = N_{ij} + N_{ji}$. Under the hypothesis the log-likelihood is $\sum_i N_{ii} \ln \pi_{ii} + \sum_{i < j} S_{ij} \ln \pi_{ij}$ with $\sum_i \pi_{ii} + \sum_{i < j} 2 \pi_{ij} = 1$. In the chances $\pi_{ii}$ and $2 \pi_{ij}$ this is the likelihood of a law on $\frac{a(a + 1)}{2}$ cells. So the maximum is at $\hat\pi_{ii} = N_{ii}/n$ and $\hat\pi_{ij} = S_{ij}/2n$. The cells on the diagonal give $0$, and two symmetric cells give the same term. So
$$ X_n^2 = \sum_{i < j} 2 \, \frac{(N_{ij} - S_{ij}/2)^2}{S_{ij}/2} = \sum_{i < j} \frac{(N_{ij} - N_{ji})^2}{N_{ij} + N_{ji}} . $$
There are $m = a^2$ cells and $k = \frac{a(a + 1)}{2} - 1$ parameters. The map from the parameters to $\pi$ is affine and one-to-one, so both conditions of @thm:dlth-pearson hold. The number of degrees of freedom is $a^2 - 1 - k = \frac{a(a - 1)}{2}$, one for each pair of symmetric cells.
:::

::: solution exr:dlth-two-variances
As in @ex:dlth-correlation the sample variance is a function of two means, and $\sqrt n \, (S_1^2 - \sigma^2) = G_n \big( (X - \mu)^2 - \sigma^2 \big) + o_P(1)$. The divisor $n$ or $n - 1$ changes only the term $o_P(1)$. The limit has the variance $\sigma^4 (\kappa - 1)$. The logarithm has the derivative $1/\sigma^2$, so $\sqrt n \, (\ln S_1^2 - \ln \sigma^2) \Rightarrow N(0, \kappa - 1)$. The samples are independent, so
$$ \sqrt n \, \ln \frac{S_1^2}{S_2^2} \Rightarrow N(0, 2(\kappa - 1)) . $$
For normal data $\kappa = 3$ and the standard deviation is $2$. So the test rejects in the limit if the absolute value is larger than $1.96 \cdot 2 = 3.92$. For $\kappa = 6$ the standard deviation is $\sqrt{10}$, and the size is $2 \Phi(-3.92/\sqrt{10}) = 0.215$. It does not improve with $n$. The $F$ test for means has no such problem (@thm:dlth-f-test).
:::

::: solution exr:dlth-quarter
Let $p$ be the point of $S$ nearest to $Z$. Since $S$ contains $tp$ for all $t \ge 0$, the vectors $Z - p$ and $p$ are orthogonal. So $\lvert Z \rvert^2 - d(Z, S)^2 = \lvert p \rvert^2$. In polar coordinates the angle of $Z$ is uniform on $[0, 2\pi)$ and independent of $\lvert Z \rvert$. There are three cases.

1. $Z \in S$, with the chance $\frac{\alpha}{2\pi}$. Then $p = Z$. Given this, $\lvert p \rvert^2 = \lvert Z \rvert^2$ has the law $\chi^2_2$.
2. The angle between $Z$ and one edge of $S$ is less than $\frac\pi2$, and $Z$ is outside $S$ on the side of this edge. These are two sectors with the angle $\frac\pi2$ each, with the chance $\frac12$ together. In such a sector take coordinates along the edge and at a right angle to it. Both are positive there, and $p$ keeps the first one. Given the signs, its square has the law $\chi^2_1$.
3. The rest is a sector with the angle $2\pi - \alpha - \pi = \pi - \alpha$. Here $p = 0$.

This gives the weights @eq:dlth-weights.

The edges of $I^{1/2} \{ h_1, h_2 \ge 0 \}$ have the directions $I^{1/2} e_1$ and $I^{1/2} e_2$. Their inner product is $e_1^{\mathsf T} I e_2 = I_{12}$, and their squared lengths are $I_{11}$ and $I_{22}$. So $\cos \alpha = I_{12} / \sqrt{I_{11} I_{22}}$.

For $\alpha = \frac\pi2$ the critical value solves $\frac12 P(\chi^2_1 > c) + \frac14 e^{-c/2} = 0.05$. The solution is $c = 4.231$. It lies between $2.706$ and the value $5.991$ of $\chi^2_2$.
:::

::: solution exr:dlth-kendall
The kernel is $h = \operatorname{sgn}(x - x') \operatorname{sgn}(y - y')$. For independent $X_1$ and $Y_1$
$$ h_1(x, y) = E \operatorname{sgn}(x - X_2) \cdot E \operatorname{sgn}(y - Y_2) = (2F(x) - 1)(2G(y) - 1) . $$
The variables $2F(X_1) - 1$ and $2G(Y_1) - 1$ are uniform on $(-1, 1)$ and independent. Each has the mean $0$ and the variance $\frac13$. So $\theta = 0$ and $\zeta_1 = \frac19$, and the projection is
$$ \frac2n \sum_{i=1}^n (2F(X_i) - 1)(2G(Y_i) - 1) . $$
Since $h^2 = 1$ almost surely, $\zeta_2 = 1$. For a pair $\{i, j\}$ there are $2(n - 2)$ pairs with exactly one common index. So
$$ \operatorname{Var} \hat\tau = \binom n2^{-1} \Big( 2(n - 2) \cdot \frac19 + 1 \Big) = \frac{2(2n + 5)}{9n(n - 1)} . $$
By @thm:dlth-u-statistics $\sqrt n \, \hat\tau \Rightarrow N(0, \frac49)$. The law does not depend on $F$ and $G$.

For $Y_1 = X_1$ the kernel is $1$ almost surely. Then $\hat\tau = 1$ and $\zeta_1 = 0$.
:::

::: solution exr:dlth-equations
*Part 1.* The $r$ rows of $\dot\gamma$ at $\theta_0$ are linearly independent. Add vectors $a_{r+1}, \ldots, a_k$ so that all $k$ rows form a basis of $\mathbb{R}^k$. Let
$$ g(\theta) = \big( \gamma(\theta), \, a_{r+1}^{\mathsf T} (\theta - \theta_0), \ldots, a_k^{\mathsf T} (\theta - \theta_0) \big) . $$
This map is twice continuously differentiable, and its derivative at $\theta_0$ is invertible. By @thm:inverse-function it maps a neighbourhood of $\theta_0$ one-to-one onto an open set, with a continuously differentiable inverse $\kappa$. The derivative $\dot\kappa(\lambda) = \dot g(\kappa(\lambda))^{-1}$ is again continuously differentiable, so $\kappa$ is twice continuously differentiable. The set $\gamma = 0$ is the set $g_1 = \cdots = g_r = 0$.

*Part 2.* Let $K = I^{-1/2} \dot\gamma^{\mathsf T}$. By @thm:dlth-delta $\sqrt n \, \gamma(\hat\theta) = \dot\gamma \hat h + o_P(1)$. As in step 4 of the proof of @thm:dlth-wilks
$$ Q_n^W = \lvert \Pi_K Z_n \rvert^2 + o_P(1) , $$
where $\Pi_K$ is the projection onto the range of $K$. This range is the orthogonal complement of $I^{1/2} \ker \dot\gamma$. So it is enough to show that $\gamma$ and $\gamma'$ have the same kernel of the derivative at $\theta_0$. Let $s \in \mathbb{R}^{k - r}$. For small $t$ the point $\kappa(0, ts)$ is a zero of $\gamma$, and so also of $\gamma'$. The derivative at $t = 0$ gives $\dot\gamma' \dot\kappa (0, s) = 0$. The vectors $\dot\kappa (0, s)$ fill the kernel of $\dot\gamma$. So this kernel is contained in the one of $\dot\gamma'$, and both have the dimension $k - r$.
:::

::: solution exr:dlth-boot-square
Let $V^* = \sqrt n \, (\bar X^* - \bar X)$. By the first two steps of the proof of @thm:dlth-bootstrap, applied to the mean itself, the distribution function of $V^*$, given the data, converges to $\Phi(\cdot/\sigma)$ uniformly, almost surely.

We have $n (\bar X^{*2} - \bar X^2) = V^* (V^* + 2 W_n)$. This is negative if and only if $V^*$ lies strictly between $0$ and $-2 W_n$. The chance of this interval is $\Phi(2 \lvert W_n \rvert/\sigma) - \frac12$ up to an error that goes to $0$, by the symmetry of the normal law.

*Conclusion.* The true law of $\bar X^2 - 0$ has no mass below $0$, so $H_n(x) = 0$ for $x < 0$. Hence $\sup_x \lvert \hat H_n(x) - H_n(x) \rvert$ is at least $P^*(\bar X^{*2} < \bar X^2)$. By the central limit theorem this converges in law to $\Phi(2 \lvert Z \rvert) - \frac12$, which is positive almost surely. It is larger than $\frac14$ if $\lvert Z \rvert > 0.337$, and this has the chance $0.736$. So the distance does not go to $0$ in probability.

*A right variable.* Take $n (\bar X^* - \bar X)^2 = V^{*2}$. Given the data, it converges to $\sigma^2 Z^2$, and this is the limit of $n \bar X^2$ by @exr:dlth-square. So the bootstrap must respect the hypothesis that the mean is $0$: it moves the data to the mean $0$ first.
:::

::: solution exr:dlth-degenerate
*Part 1.* We have $h_1(x) = \theta + \sum_j \lambda_j g_j(x) P g_j = \theta$, so $\zeta_1 = 0$. Let $S_j = \frac{1}{\sqrt n} \sum_i g_j(X_i)$. The sum of $g_j(X_i) g_j(X_l)$ over all $i \ne l$ is $n S_j^2 - \sum_i g_j(X_i)^2$. So
$$ n (U_n - \theta) = \frac{n}{n - 1} \sum_{j=1}^m \lambda_j \big( S_j^2 - P_n g_j^2 \big) . $$
By @thm:lind-multivariate $(S_1, \ldots, S_m) \Rightarrow N(0, \mathbf{1}_m)$, and $P_n g_j^2 \to 1$ in probability. Now @thm:wconv-mapping and rule 3 of @lem:dlth-rules give the claim.

*Part 2.* Let the values be $v_1, \ldots, v_m$ with the chances $\pi_a > 0$. The matrix $M$ with the entries $M_{ab} = \sqrt{\pi_a} \, (h(v_a, v_b) - \theta) \sqrt{\pi_b}$ is symmetric. Let $u = (\sqrt{\pi_1}, \ldots, \sqrt{\pi_m})^{\mathsf T}$. If $\zeta_1 = 0$, then $h_1$ is $\theta$ at each value, and this says $M u = 0$. Take an orthonormal basis of eigenvectors of $M$ that contains $u$. For the other eigenvectors $e_j$ with the eigenvalues $\lambda_j$ let $g_j(v_a) = e_{j,a}/\sqrt{\pi_a}$. Then $P g_j = u^{\mathsf T} e_j = 0$ and $P g_i g_j = e_i^{\mathsf T} e_j$. From $M = \sum_j \lambda_j e_j e_j^{\mathsf T}$ we get $h(v_a, v_b) - \theta = \sum_j \lambda_j g_j(v_a) g_j(v_b)$.

*Part 3.* We have $\sum_j N_j^2/\pi_j = \sum_{i, l} \mathbf{1}\{X_i = X_l\}/\pi_{X_i}$. So
$$ X^2 = \sum_j \frac{N_j^2}{n \pi_j} - n = \frac1n \sum_{i, l} h(X_i, X_l) = (n - 1) U_n + \frac1n \sum_i h(X_i, X_i) . $$
Here $h_1(x) = \pi_x/\pi_x - 1 = 0$, so $\theta = 0$ and $\zeta_1 = 0$. The matrix $M$ has the entries $\mathbf{1}\{a = b\} - \sqrt{\pi_a \pi_b}$. So $M = \mathbf{1}_m - u u^{\mathsf T}$, with the eigenvalue $0$ for $u$ and $m - 1$ eigenvalues $1$. By part 1 $n U_n \Rightarrow \sum_{j=1}^{m-1} (Z_j^2 - 1)$. The last mean converges to $\sum_j \pi_j (\frac{1}{\pi_j} - 1) = m - 1$. So $X^2 \Rightarrow \chi^2_{m-1}$.
:::

::: solution exr:dlth-sizes
The sum of the counts has a Poisson law with the mean $0.2 n$. We add its chances over all sums for which a statistic is above $3.841$. For the sum $0$ we count Wald's test as a rejection, since its statistic is infinite.

| $n$ | likelihood ratio | Wald | score |
| --- | --- | --- | --- |
| $20$ | $0.040$ | $0.094$ | $0.069$ |
| $50$ | $0.056$ | $0.074$ | $0.037$ |
| $100$ | $0.043$ | $0.053$ | $0.056$ |
| $200$ | $0.049$ | $0.057$ | $0.047$ |

The likelihood ratio test is the closest one for $n = 20$, $50$ and $200$, and Wald's test for $n = 100$. For small $n$ Wald's test rejects too often: a small sum also makes the estimated variance small. The sizes jump up and down, because the sum is discrete. The program is `TestPoissonSizes` in `examples/P7/asymp/asymp_test.go`.
:::

::: solution exr:dlth-lean
Let $s$ be the slope function of $\varphi$ at $\theta$, with the value $\varphi'(\theta)$ at $\theta$ itself. In Mathlib it is `dslope φ θ`. It is continuous at $\theta$, and $\varphi(t) - \varphi(\theta) = (t - \theta) \, s(t)$ for every $t$. So $s(T_n) \to \varphi'(\theta)$ in probability, and Slutsky's theorem for the product $r_n (T_n - \theta) \cdot s(T_n)$ finishes the proof.

```lean
open MeasureTheory Filter

example {Ω Ω' : Type*} [MeasurableSpace Ω] [MeasurableSpace Ω']
    {μ : Measure Ω} [IsProbabilityMeasure μ] {ν : Measure Ω'} [IsProbabilityMeasure ν]
    (T : ℕ → Ω → ℝ) (Z : Ω' → ℝ) (r : ℕ → ℝ) (θ : ℝ) (φ : ℝ → ℝ)
    (hφ : Measurable φ) (hd : DifferentiableAt ℝ φ θ) (hm : ∀ n, AEMeasurable (T n) μ)
    (hT : TendstoInMeasure μ T atTop (fun _ => θ))
    (h : TendstoInDistribution (fun n ω => r n * (T n ω - θ)) atTop Z (fun _ => μ) ν) :
    TendstoInDistribution (fun n ω => r n * (φ (T n ω) - φ θ)) atTop
      (fun ω => Z ω * deriv φ θ) (fun _ => μ) ν := by
  have hs : Measurable (dslope φ θ) := by
    have he : dslope φ θ =
        fun b => if b = θ then deriv φ θ else (b - θ)⁻¹ * (φ b - φ θ) := by
      ext b
      split_ifs with hb
      · rw [hb, dslope_same]
      · rw [dslope_of_ne _ hb, slope_def_field, div_eq_inv_mul]
    rw [he]
    exact Measurable.ite (measurableSet_singleton θ) measurable_const (by fun_prop)
  have hc : ContinuousAt (dslope φ θ) θ := continuousAt_dslope_same.mpr hd
  have hY : TendstoInMeasure μ (fun n ω => dslope φ θ (T n ω)) atTop
      (fun _ => deriv φ θ) := by
    rw [tendstoInMeasure_iff_dist] at hT ⊢
    intro ε hε
    obtain ⟨δ, hδ, hb⟩ := Metric.continuousAt_iff.mp hc ε hε
    refine tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds (hT δ hδ)
      (fun _ => zero_le) (fun n => measure_mono fun ω hω => ?_)
    by_contra hlt
    have h1 := hb (not_le.mp hlt)
    rw [dslope_same] at h1
    exact absurd hω (not_le.mpr h1)
  have key := h.continuous_comp_prodMk_of_tendstoInMeasure_const
    (g := fun p : ℝ × ℝ => p.1 * p.2) (by fun_prop) hY (fun n => hs.comp_aemeasurable (hm n))
  convert key using 3 with n ω
  rw [← sub_smul_dslope φ θ (T n ω), smul_eq_mul, mul_assoc]
```

This proof needs no remainder term. The rate $r_n$ is arbitrary, since `hT` is a hypothesis. The step `hs` shows that the slope function is measurable.
:::
