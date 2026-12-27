---
title: The power near the hypothesis
---

Now we can compare tests by their power near the hypothesis. P2 gave the relative efficiency of the sign test and of Wilcoxon's test and used a formula without a proof (@sec:perm-efficiency). Here is the proof.

## The slope of a test

Parameters of the form $\theta_0 + h/\sqrt n$ are called **local alternatives**. If the power of the tests $\phi_n$ at $\theta_0 + h/\sqrt n$ goes to $\pi(h)$ for every $h$, then $\pi$ is their **asymptotic power function**.

::: theorem thm:cgla-slope (Slope and power) {lean="none: rests on thm:cgla-lan"}
Let the model have local asymptotic normality at $\theta_0 \in \mathbb{R}^k$, with the score $s$. Let $T_n$ be real statistics with
$$ \sqrt n \, (T_n - \mu_0) = \frac{1}{\sqrt n} \sum_{i=1}^n \psi(X_i) + o_P(1) \quad \text{under } \theta_0 , $$ {#eq:cgla-influence}
where $E_{\theta_0} \psi = 0$ and $\tau^2 = E_{\theta_0} \psi^2 \in (0, \infty)$. Let $0 < \alpha < 1$, and let the test reject if $\sqrt n \, (T_n - \mu_0) > k_n$, with $k_n \to \tau z_\alpha$ in probability under $\theta_0$. Then the size at $\theta_0$ goes to $\alpha$, and for $h_n \to h$ the power at $\theta_0 + h_n/\sqrt n$ goes to
$$ \Phi( c^{\mathsf T} h - z_\alpha ) , \qquad c = \frac{E_{\theta_0} [ \psi \, s ]}{\tau} \in \mathbb{R}^k . $$ {#eq:cgla-slope}
:::

::: proof
By part 2 of @cor:cgla-linear the left side of @eq:cgla-influence converges under $\theta_0 + h_n/\sqrt n$ to $N(\tau c^{\mathsf T} h, \tau^2)$. The laws are contiguous to those under $\theta_0$. So $k_n \to \tau z_\alpha$ in probability also there, by statement 4 of @thm:cgla-first-lemma. By @thm:wconv-slutsky the power goes to $P(\tau c^{\mathsf T} h + \tau Z > \tau z_\alpha)$ with $Z \sim N(0, 1)$. For $h_n = 0$ this is $\alpha$.
:::

The vector $c$ is the *slope* of the test. The number $k_n$ may contain an estimate, $k_n = \hat\tau_n z_\alpha$ with $\hat\tau_n \to \tau$. If $k_n$ is a number such that the size goes to $\alpha$, then $k_n \to \tau z_\alpha$, because the limit law has a positive density.

By the Cauchy-Schwarz inequality $c^{\mathsf T} h \le (h^{\mathsf T} I h)^{1/2}$. For a real parameter no slope is larger than $\sqrt I$, and the statistic $\Delta_n$ has this slope. All these are limits for each fixed $h$. They say nothing about alternatives at a fixed distance.

::: example ex:cgla-sign-slope (Mean and signs)
For $N(\theta, 1)$ at $\theta_0 = 0$ the mean has $\psi(x) = x$ and the slope $1 = \sqrt I$. The share of positive values has $\psi = \mathbf{1}\{x > 0\} - \frac12$, $\tau = \frac12$ and the slope $2 \varphi_0(0) = 0.7979$, as in @ex:cgla-sign. At $h = 2$ the limits of the power are $0.6388$ and $0.4804$. For the sign test to have the power $0.6388$ too, $h$ must be larger by the factor $1/0.7979$. With $\theta = h/\sqrt n$ this means that it needs $1/0.7979^2 = 1.57$ times as many data.
:::

## From slopes to sample sizes

The last step of the example took the limit formula as if it were exact. The efficiency of @def:perm-are is a limit of least sample sizes, for all sequences of alternatives. The next lemma makes the step. It uses no likelihood ratio.

We need the following objects. For each $\theta$ in $[0, \bar\theta)$ and each $n \ge n_0$ the sample of size $n$ has a law $P_{n, \theta}$. The test of size $n$ uses statistics $T_n$ and $\hat\tau_n > 0$ of this sample. There are real functions $\mu$ and $\tau$ of $\theta$. The test rejects the hypothesis $\theta = 0$ if
$$ S_n = \sqrt n \, \frac{T_n - \mu(0)}{\hat\tau_n} > c_n , $$ {#eq:cgla-studentized}
where $c_n$ is the least number for which the size is at most $\alpha$. It exists, since $P_{n, 0}(S_n > c)$ is continuous from the right in $c$.

::: lemma lem:cgla-sample-sizes (Least sample sizes) {lean="none: Mathlib has no tests and no power functions"}
Let $0 < \alpha < \beta < 1$. Suppose:

1. for each $n$, $P_{n, \theta} \to P_{n, 0}$ in total variation for $\theta \downarrow 0$;
2. for every sequence $\theta_n \ge 0$ with $\theta_n \to 0$, under $P_{n, \theta_n}$,
$$ \sqrt n \, \frac{T_n - \mu(\theta_n)}{\tau(\theta_n)} \Rightarrow N(0, 1) \quad \text{and} \quad \frac{\hat\tau_n}{\tau(0)} \to 1 \text{ in probability} ; $$
3. $\tau$ is continuous at $0$ with $\tau(0) > 0$, and $\mu$ has a derivative $\mu'(0) > 0$ from the right.

Let $n(\theta)$ be the least $n \ge n_0$ for which the test has at least the power $\beta$ at $\theta$. Then $n(\theta)$ is finite for small $\theta > 0$, and
$$ \theta^2 \, n(\theta) \to \big( z_\alpha + \Phi^{-1}(\beta) \big)^2 \, \frac{\tau(0)^2}{\mu'(0)^2} , \qquad \theta \downarrow 0 . $$ {#eq:cgla-sample-size}
:::

::: proof
*The critical values.* For $\theta_n = 0$ condition 2 gives $S_n \Rightarrow N(0, 1)$. For $\delta > 0$ the size for the critical value $z_\alpha + \delta$ has a limit below $\alpha$, and for $z_\alpha - \delta$ a limit above $\alpha$. So $z_\alpha - \delta < c_n \le z_\alpha + \delta$ for large $n$. Hence $c_n \to z_\alpha$.

*The power along a sequence.* Let $\theta_n \ge 0$, $\theta_n \to 0$, and let $\sqrt n \, \theta_n \to b \in [0, \infty]$ along a subsequence. We write
$$ S_n = \frac{\tau(\theta_n)}{\hat\tau_n} \cdot \sqrt n \, \frac{T_n - \mu(\theta_n)}{\tau(\theta_n)} + \frac{\sqrt n \, ( \mu(\theta_n) - \mu(0) )}{\hat\tau_n} . $$
The first term converges in law to $N(0, 1)$. The second one goes to $b \, \mu'(0)/\tau(0)$ in probability, since $\mu(\theta_n) - \mu(0) = \theta_n (\mu'(0) + o(1))$. So along the subsequence the power goes to
$$ G(b) = \Phi \Big( b \, \frac{\mu'(0)}{\tau(0)} - z_\alpha \Big) , \qquad G(\infty) = 1 . $$ {#eq:cgla-power-b}
Let $b^* = (z_\alpha + \Phi^{-1}(\beta)) \, \tau(0)/\mu'(0)$. Since $\beta > \alpha$, $b^* > 0$. We have $G(b^*) = \beta$, and $G$ is strictly increasing.

*Sequences of sizes.* It is enough to treat an arbitrary sequence $\theta_j \downarrow 0$ and to find a subsequence with the right limit. Let $n_1 < n_2 < \cdots$ be sample sizes that belong to $\theta_1, \theta_2, \ldots$. We give the other sizes the parameter $0$. This is a full sequence that goes to $0$, so the last step applies to it along the sizes $n_j$.

*Upper bound.* Let $b > b^*$ and $n_j = \lceil b^2/\theta_j^2 \rceil$. A subsequence of the $n_j$ is strictly increasing, and $\sqrt{n_j} \, \theta_j \to b$. So the power goes to $G(b) > \beta$. Hence $n(\theta_j) \le n_j$ for large $j$ in the subsequence, and $\limsup_j \theta_j^2 n(\theta_j) \le b^2$ there. Since every sequence has such a subsequence, $n(\theta)$ is finite for small $\theta$, and the upper limit of $\theta^2 n(\theta)$ is at most $b^{*2}$.

*Lower bound.* For each fixed $n$ the power at $\theta$ goes to the power at $0$ by condition 1, and this is at most $\alpha < \beta$. So $n(\theta) \to \infty$ for $\theta \downarrow 0$. Let $n_j = n(\theta_j)$. After passing to a subsequence these sizes are strictly increasing and $\sqrt{n_j} \, \theta_j \to b \in [0, b^*]$. The power for $n_j$ at $\theta_j$ is at least $\beta$, so $G(b) \ge \beta$ and $b \ge b^*$.
:::

So two tests with the functions $\mu_1, \tau_1$ and $\mu_2, \tau_2$ have an efficiency in the sense of @def:perm-are. The efficiency of test 2 with respect to test 1 is
$$ \lim_{\theta \downarrow 0} \frac{n_1(\theta)}{n_2(\theta)} = \frac{\mu_2'(0)^2 / \tau_2(0)^2}{\mu_1'(0)^2 / \tau_1(0)^2} , $$ {#eq:cgla-efficiency}
for all $\alpha < \beta$ and along every sequence $\theta \downarrow 0$. The "tests of the level $\alpha$" are here the tests with the least critical value that keeps the level.

In a model with local asymptotic normality at $0$ and a statistic as in @eq:cgla-influence with $\mu_0 = \mu(0)$ and $\tau = \tau(0)$, both results describe the same limit law of $\sqrt n \, (T_n - \mu(0))$ under $h/\sqrt n$. So then the slope is $c = \mu'(0)/\tau(0)$.

## Three tests for a shift

::: theorem thm:cgla-wilcoxon (Efficiency of the sign test and of Wilcoxon's tests) {lean="none: rests on lem:cgla-sample-sizes"}
Let $f$ be a density on $\mathbb{R}$ with a finite variance $\sigma^2 > 0$. The data have the density $f(x - \theta)$, the hypothesis is $\theta = 0$, and the alternative is $\theta > 0$. The efficiencies with respect to the t test exist and have the following values.

1. For the sign test: $4 \sigma^2 f(0)^2$, if $f$ is symmetric about $0$ and continuous at $0$ with $f(0) > 0$.
2. For Wilcoxon's signed-rank test: $12 \sigma^2 \big( \int f^2 \big)^2$, if $f$ is symmetric about $0$ and $\int f^2 < \infty$.
3. For the rank-sum test against the t test for two samples: the same number as in part 2, if $\int f^2 < \infty$. Here $m$ values have the density $f(x)$ and $n$ have the density $f(x - \theta)$, with $N = m + n \to \infty$ and $m/N \to \lambda \in (0, 1)$. No symmetry is needed.
:::

Part 1 proves @prop:perm-are-sign, and part 2 proves @eq:perm-are-wilcoxon. The model need not have local asymptotic normality: $f$ may be uniform. So the proof verifies the conditions of @lem:cgla-sample-sizes directly.

::: proof
*Condition 1.* Translations are continuous in $L^1(\mathbb{R})$: this is true for continuous functions with a compact support, and these are dense. So the law of one observation is continuous in $\theta$ in total variation, and so is the product law for each fixed $n$.

*The t test.* Let $T_n = \bar X$, $\mu(\theta) = \theta$ and $\tau = \sigma$, and let $\hat\tau_n$ be the sample standard deviation, which is positive for $n \ge 2$ with chance $1$. Under $\theta_n$ the variables $\bar X - \theta_n$ and $\hat\tau_n$ have the same joint law as under $0$. So condition 2 follows from the central limit theorem and the law of large numbers. Here $\mu'(0)^2/\tau(0)^2 = 1/\sigma^2$.

*The sign test.* Let $T_n$ be the share of positive values and $\hat\tau_n = \frac12$. By symmetry $\mu(\theta) = P_\theta(X_1 > 0) = \frac12 + \int_0^\theta f$. This has the derivative $f(0)$ at $0$. The count $n T_n$ is a sum of independent indicators with the variance $n \tau(\theta_n)^2$, where $\tau^2 = \mu (1 - \mu) \to \frac14$. The centered indicators are bounded, and the variance of the sum goes to infinity. So Lindeberg's condition holds, and @thm:lind-lindeberg-feller gives condition 2. The quotient is $\mu'(0)^2/\tau(0)^2 = 4 f(0)^2$.

*The signed-rank test.* Let $F$ be the distribution function of $f$. The signed-rank statistic is the number of pairs $i \le j$ with $X_i + X_j > 0$ (@prop:perm-u-pairs is the form for two samples). Divided by $\binom n2$ it is
$$ T_n = U_n + \frac{2 \hat p}{n - 1} , \qquad U_n = \binom n2^{-1} \sum_{i < j} \mathbf{1} \{ X_i + X_j > 0 \} , $$
where $\hat p$ is the share of positive values. The last term is at most $\frac{2}{n - 1}$ and vanishes after the scaling by $\sqrt n$. Let $\mu(\theta) = P_\theta(X_1 + X_2 > 0)$. The sum of two values with the density $f$ has the density $g(u) = \int f(x) f(u - x) \, dx$. For $f \in L^2$ this function is continuous, by the Cauchy-Schwarz inequality and the continuity of translations in $L^2$. By symmetry $g(0) = \int f^2$. So $\mu(\theta) = \frac12 + \int_0^{2 \theta} g$ has the derivative $2 \int f^2$ at $0$.

For the limit law we use the projection of Section 6.4. With $X_i = \theta + e_i$ the kernel has $P_\theta(x + X_2 > 0) = F(x + \theta)$. So by @thm:dlth-hajek-projection
$$ U_n - \mu(\theta) = \frac2n \sum_{i=1}^n \big( F(e_i + 2 \theta) - \mu(\theta) \big) + R_n , $$ {#eq:cgla-signed-projection}
with $E R_n = 0$. Let $\zeta_1(\theta) = \operatorname{Var} F(e_1 + 2 \theta)$, and let $\zeta_2(\theta) \le \frac14$ be the variance of the kernel. By @thm:unbi-u-variance and @eq:dlth-pythagoras
$$ E R_n^2 = \frac{4 (n - 2) \zeta_1 + 2 \zeta_2}{n (n - 1)} - \frac{4 \zeta_1}{n} = \frac{2 \zeta_2 - 4 \zeta_1}{n (n - 1)} \le \frac{1}{2 n (n - 1)} . $$ {#eq:cgla-rest-bound}
This bound holds for all $\theta$ at once, so $\sqrt n \, R_n \to 0$ in probability under $\theta_n$. The variables $F(e_i + 2 \theta_n)$ are independent and bounded, and their variance goes to $\operatorname{Var} F(e_1) = \frac1{12}$ by dominated convergence. So @thm:lind-lindeberg-feller gives condition 2 with $\tau(\theta)^2 = 4 \zeta_1(\theta)$ and the constant $\hat\tau_n = \tau(0) = 1/\sqrt 3$. The quotient is $\mu'(0)^2/\tau(0)^2 = 4 (\int f^2)^2 \cdot 3$.

*Two samples.* The sample size is $N$. Condition 1 holds as before. For the t test let $T_N = \bar Y - \bar X$, $\mu(\theta) = \theta$, $\tau^2 = \sigma^2/(\lambda (1 - \lambda))$ and $\hat\tau_N^2 = S_p^2 N^2/(mn)$ with the pooled variance $S_p^2$. Again a shift does not change the joint law of the errors. For the rank-sum test let $T_N = \hat\theta$ be the share of the pairs with $X_i < Y_j$. The projection @eq:dlth-wilcoxon is true for any two laws. Here it reads
$$ \hat\theta - \mu(\theta) = \frac1n \sum_{j=1}^n \big( F(e'_j + \theta) - \mu(\theta) \big) - \frac1m \sum_{i=1}^m \big( F(e_i - \theta) - 1 + \mu(\theta) \big) + \rho_{mn} , $$
where $e_i$ and $e'_j$ are the errors and $E \rho_{mn}^2 \le \frac{1}{4mn}$ for every $\theta$. As before, all variances go to $\frac1{12}$ under $\theta_N \to 0$, and
$$ \tau(\theta)^2 = \frac{\operatorname{Var} F(e_1 + \theta)}{1 - \lambda} + \frac{\operatorname{Var} F(e_1 - \theta)}{\lambda} , \quad \tau(0)^2 = \frac{1}{12 \lambda (1 - \lambda)} = \hat\tau_N^2 . $$
The difference of an error of the second and one of the first sample has the density $\int f(x + u) f(x) \, dx$. It is symmetric in $u$, continuous, and $\int f^2$ at $u = 0$. So $\mu(\theta) = P_\theta(X_1 < Y_1)$ has the derivative $\int f^2$. The quotient of $(\int f^2)^2 \cdot 12 \lambda (1 - \lambda)$ and $\lambda (1 - \lambda)/\sigma^2$ is $12 \sigma^2 (\int f^2)^2$.
:::

The table gives the numbers for four laws. The efficiency of Wilcoxon's test is at least $0.864$ for every $f$ (@thm:perm-hodges-lehmann-bound). The efficiency of the sign test can be as near to $0$ as one likes.

| law | sign test | Wilcoxon's test |
| --- | --- | --- |
| normal | $\frac2\pi = 0.637$ | $\frac3\pi = 0.955$ |
| logistic | $\frac{\pi^2}{12} = 0.822$ | $\frac{\pi^2}{9} = 1.097$ |
| Laplace | $2$ | $1.5$ |
| uniform | $\frac13$ | $1$ |

::: figure fig:cgla-slopes {fig=p7-cgla-slopes width=0.98 panels=2}
Asymptotic power functions $\Phi(c h - z_\alpha)$ at the level $5$ percent of the t test (solid), Wilcoxon's signed-rank test (dashed) and the sign test (dotted), for a shift $h \sigma/\sqrt n$. (a) Normal data. (b) Laplace data: the order of the three tests is reversed.
:::

## Chi-squared statistics

::: proposition prop:cgla-noncentral (Noncentral limit laws) {lean="none: rests on thm:dlth-wilks"}
Let $\theta_0$ satisfy the hypothesis $\gamma(\theta) = 0$ with $r$ conditions, and let all assumptions of @thm:dlth-wilks hold at $\theta_0$. Let $h_n \to h \in \mathbb{R}^k$. Then under $\theta_0 + h_n/\sqrt n$ the likelihood ratio, Wald and score statistics converge in law to the [[noncentral-chi-squared-distribution|noncentral chi-squared law]] $\chi^2(r, \lambda)$ with the noncentrality
$$ \lambda = (\dot\gamma h)^{\mathsf T} \big( \dot\gamma \, I^{-1} \dot\gamma^{\mathsf T} \big)^{-1} \dot\gamma h . $$ {#eq:cgla-noncentral}
:::

::: proof
The assumptions contain the information conditions on a ball around $\theta_0$. So the model has local asymptotic normality at $\theta_0$, and $I$ is invertible. Let $\Sigma = \dot\gamma I^{-1} \dot\gamma^{\mathsf T}$ and $Y_n = \dot\gamma I^{-1} \Delta_n$. The proof of @thm:dlth-wilks shows more than the theorem says: under $\theta_0$ each of the three statistics is
$$ Y_n^{\mathsf T} \Sigma^{-1} Y_n + o_P(1) . $$ {#eq:cgla-quadratic-form}
There it is $Z_n^{\mathsf T} K (K^{\mathsf T} K)^{-1} K^{\mathsf T} Z_n + o_P(1)$, in coordinates where $\gamma$ is the linear map $J$, with $K = I^{-1/2} J^{\mathsf T}$ and $Z_n = I^{-1/2} \Delta_n$. So $K^{\mathsf T} Z_n = J I^{-1} \Delta_n$ and $K^{\mathsf T} K = J I^{-1} J^{\mathsf T}$. A smooth change of coordinates does not change these two expressions.

By contiguity the rest is $o_P(1)$ under $\theta_0 + h_n/\sqrt n$ too. There $\Delta_n \Rightarrow N(Ih, I)$, so $Y_n \Rightarrow N(\dot\gamma h, \Sigma)$ and $\Sigma^{-1/2} Y_n \Rightarrow N(\Sigma^{-1/2} \dot\gamma h, \mathbf{1}_r)$. The squared length of this vector has the law of @def:nlm-noncentral-chi-squared with $\lambda = \lvert \Sigma^{-1/2} \dot\gamma h \rvert^2$.
:::

A shift inside the hypothesis has $\dot\gamma h = 0$ and changes nothing. All other directions compete for the same $r$ degrees of freedom.

*One condition.* For $r = 1$ a chi-squared statistic does not see the sign of $\gamma$. A one-sided test of $\gamma(\theta) \le 0$ takes the signed root of Wald's statistic. It rejects if $\sqrt n \, \gamma(\hat\theta) > z_\alpha \hat v^{1/2}$, where $\hat v = \dot\gamma I^{-1} \dot\gamma^{\mathsf T}$ at $\hat\theta$. The proof of @thm:dlth-wilks shows that $\sqrt n \, \gamma(\hat\theta) = \dot\gamma I^{-1} \Delta_n + o_P(1)$ under $\theta_0$. So by @thm:cgla-slope its power at $\theta_0 + h/\sqrt n$ goes to
$$ \Phi \Big( \frac{\dot\gamma h}{\sqrt{\dot\gamma I^{-1} \dot\gamma^{\mathsf T}}} - z_\alpha \Big) . $$ {#eq:cgla-one-sided}
Section 10.9 shows that no test does better.

::: check chk:cgla-power
1. Two tests have the slopes $1$ and $\frac12$. How many times more data does the second one need for the same power?
2. Compute the efficiency of Wilcoxon's test with respect to the sign test for the Laplace law and for the uniform law.
3. Why does the proof for the signed-rank test need a bound @eq:cgla-rest-bound that holds for all $\theta$?
:::
