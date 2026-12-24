---
title: "Solutions"
---

## Check yourself

::: answer chk:conj-posterior
1. It does not contain $p$, so it cancels between the numerator and $m(x)$.
2. $\frac{0.01 \cdot 0.9}{0.01 \cdot 0.9 + 0.99 \cdot 0.05} = \frac{0.009}{0.0585} = 0.154$.
:::

::: answer chk:conj-beta-binomial
1. $\operatorname{Beta}(11, 5)$, with the mean $\frac{11}{16} = 0.6875$ and $w_{10} = \frac{10}{20} = 0.5$.
2. The likelihood $p^k(1-p)^{n-k}$ depends only on the counts.
:::

::: answer chk:conj-families
1. $\operatorname{Gamma}(3 + 15, 1 + 5) = \operatorname{Gamma}(18, 6)$, with the mean 3 calls an hour.
2. $\operatorname{N}(\bar x, \frac{\sigma^2}{n})$: the prior precision tends to 0.
:::

::: answer chk:conj-summaries
1. The length $w(u)$ is symmetric about $u = \frac\alpha2$ and has one minimum, so the minimum is at $\frac\alpha2$.
2. Not always. If the level $c$ cuts both peaks, the set is a union of two intervals.
:::

::: answer chk:conj-decision
1. The posterior variance.
2. The posterior mean $\frac{124}{202} = 0.614$.
:::

::: answer chk:conj-predictive
1. $\frac{\mathrm{B}(26, 8)}{\mathrm{B}(16, 8)} = \prod_{i=0}^{9} \frac{16 + i}{24 + i} = 0.035$, a little more than $0.7^{10} = 0.028$.
2. The new value has its own noise $\sigma^2$, and $\mu$ is uncertain, which adds $\tau_n^2$.
:::

::: answer chk:conj-priors
1. It is improper, since $\int_{\mathbb{R}} 1 \, d\mu = \infty$. Its posterior $\operatorname{N}(\bar x, \frac{\sigma^2}{n})$ is proper for $n \ge 1$.
2. $\pi_J(\lambda) \propto \frac1\lambda$.
:::

::: answer chk:conj-normal-gamma
1. $\mu_n \to \bar x$ and $\kappa_n \to n$: the prior mean loses its weight.
2. Given $\tau$, $\mu$ is normal, but $\tau$ is uncertain. A mixture of normal laws with gamma precisions has heavier tails.
:::

::: answer chk:conj-large-samples
1. The bound on $v_n$ is algebra. The limit $m_n \to p_0$ needs the strong law.
2. $\int_0^1 \binom nk p^k(1-p)^{n-k}\,dp = \binom nk \mathrm{B}(k + 1, n - k + 1) = \frac{1}{n+1}$ for every $k$, by @prop:cl-beta-function.
:::

## Exercises

::: solution exr:conj-beta-data
The posterior is $\operatorname{Beta}(1 + 7, 4 + 18) = \operatorname{Beta}(8, 22)$. Its mean is $\frac{8}{30} = 0.267$ and its mode is $\frac{7}{28} = 0.25$. The maximum likelihood estimate is $\frac{7}{25} = 0.28$. The prior, with the mean 0.2, pulls both summaries down.
:::

::: solution exr:conj-weights
The posterior is $\operatorname{Beta}(36, 14)$, with the mean $\frac{36}{50} = 0.72 = 0.8 \cdot 0.75 + 0.2 \cdot 0.6$. The weight of the data is $\frac{n}{n + 10}$, which equals 0.95 for $n = 190$.
:::

::: solution exr:conj-gamma-rate
Here $s = 20$ and $n = 5$, so the posterior is $\operatorname{Gamma}(24, 6)$, with the mean 4 emails an hour and the standard deviation $\frac{\sqrt{24}}{6} = 0.82$.
:::

::: solution exr:conj-bus-more
By part 2 of @prop:conj-gamma-poisson, the new posterior is $\operatorname{Gamma}(12 + 5, 105 + 30) = \operatorname{Gamma}(17, 135)$. Its mean is $\frac{17}{135} = 0.126$ buses per minute, and its standard deviation is $\frac{\sqrt{17}}{135} = 0.031$. From the prior with all 15 gaps, the sum is $85 + 30 = 115$, and the posterior is $\operatorname{Gamma}(2 + 15, 20 + 115) = \operatorname{Gamma}(17, 135)$, the same law.
:::

::: solution exr:conj-normal-posterior
1. The prior precision is 1 and the data precision is $\frac{4}{4} = 1$. So $\tau_n^2 = 0.5$ and $\mu_n = \frac{20 + 22.5}{2} = 21.25$ mg. The 95% interval is $21.25 \pm 1.96 \sqrt{0.5} = [19.86, 22.64]$ mg.
2. The posterior variance $\frac{1}{1 + n/4}$ does not depend on the readings. It is at most $0.04$ when $1 + \frac n4 \ge 25$, so for $n \ge 96$.
:::

::: solution exr:conj-equal-tailed
1. With $p = \frac{U}{U+V}$, $\frac{p}{1-p} = \frac UV$. Since $2U \sim \chi^2(2a)$ and $2V \sim \chi^2(2b)$, $\frac{bp}{a(1-p)} = \frac{2U/(2a)}{2V/(2b)}$ has the law $F(2a, 2b)$.
2. The posterior is $\operatorname{Beta}(5, 7)$, and $X = \frac{7p}{5(1-p)} \sim F(10, 14)$. Its 0.025 quantile is $\frac{1}{F_{14, 10, 0.025}} = 0.2817$, and its 0.975 quantile is $3.147$. Since $p = \frac{5X}{7 + 5X}$ is increasing in $X$, the interval is $[0.168, 0.692]$.
:::

::: solution exr:conj-predictive-prob
By @prop:conj-beta-binomial-predictive with $m = 10$ and $j = 0$, the probability is $\frac{\mathrm{B}(1, 41)}{\mathrm{B}(1, 31)} = \frac{1/41}{1/31} = \frac{31}{41} = 0.756$. The plug-in answer is 1, which ignores the uncertainty about $p$.
:::

::: solution exr:conj-odds
1. $E\big(\frac{p}{1-p}\big) = \frac{1}{\mathrm{B}(a, b)} \int_0^1 p^{a}(1-p)^{b-2} \, dp = \frac{\mathrm{B}(a + 1, b - 1)}{\mathrm{B}(a, b)} = \frac{a}{b-1}$, by $\mathrm{B}(a, b) = \frac{\Gamma(a)\Gamma(b)}{\Gamma(a+b)}$ and $\Gamma(z + 1) = z\Gamma(z)$. The integral is finite since $b - 1 > 0$.
2. $\frac{16}{7} = 2.29$, against $\frac{0.667}{0.333} = 2.00$. The posterior mean of a convex function is larger than the function of the posterior mean.
3. The logarithm is increasing, so the interval is $[\ln 0.890, \ln 5.11] = [-0.117, 1.630]$.
:::

::: solution exr:conj-median
Let $a < c$ and $g(\theta) = |\theta - c| - |\theta - a|$. Then $g = c - a$ for $\theta \le a$, $g \ge -(c - a)$ for $a < \theta < c$, and $g = -(c - a)$ for $\theta \ge c$. So $g(\theta) \ge (c - a)\big(\mathbb{1}\{\theta \le a\} - \mathbb{1}\{\theta > a\}\big)$, and
$$ \rho(c \mid x) - \rho(a \mid x) \ge (c - a)\big(2P(\theta \le a \mid x) - 1\big) . $$
If $a$ is a posterior median, $P(\theta \le a \mid x) \ge \frac12$, and the right side is at least 0. So $\rho(c) \ge \rho(a)$ for $c > a$. The case $c < a$ is the same with the order reversed, using $P(\theta \ge a \mid x) \ge \frac12$.
:::

::: solution exr:conj-jeffreys-poisson
$\pi_J(\lambda) \propto \lambda^{-1/2}$, an improper prior. The posterior is proportional to $\lambda^{s - 1/2}e^{-n\lambda}$, the law $\operatorname{Gamma}(s + \frac12, n)$. Its shape is positive for every $s \ge 0$, so it is proper even for $s = 0$.
:::

::: solution exr:conj-bus-predictive
1. The predictive survival function is $P(Y > t \mid x) = \big(\frac{b}{b+t}\big)^a$, from the integral of @sec:conj-predictive. Its derivative with the sign changed is $\frac{a b^a}{(b+t)^{a+1}}$.
2. $E(Y \mid x) = \int_0^\infty P(Y > t \mid x) \, dt = \int_0^\infty \big(\frac{b}{b+t}\big)^a dt = \frac{b}{a - 1}$ for $a > 1$. Another way: $E(Y \mid x) = E\big(E(Y \mid \lambda) \mid x\big) = E(\lambda^{-1} \mid x) = \frac{b}{a-1}$.
3. $\frac{105}{11} = 9.55$ minutes, against $\frac{105}{12} = 8.75$ and $8.5$. Since $\frac1\lambda$ is convex, $E(\lambda^{-1}) > \frac{1}{E\lambda}$ by Jensen's inequality, and the predictive mean is the largest of the three.
:::

::: solution exr:conj-expfam
1. The likelihood is $\prod_i h(x_i) \cdot \exp\big(\eta \cdot \sum_i T(x_i) - nA(\eta)\big)$. Times the prior, this is proportional in $\eta$ to $\exp\big(\eta \cdot (\nu + \sum_i T(x_i)) - (n_0 + n)A(\eta)\big)$. The posterior is proper since $m(x) > 0$, and it has the stated form.
2. $e^{\eta\nu}(1 + e^\eta)^{-n_0} = p^\nu(1-p)^{n_0 - \nu}$, since $e^\eta = \frac{p}{1-p}$ and $1 + e^\eta = \frac{1}{1-p}$. With $\frac{d\eta}{dp} = \frac{1}{p(1-p)}$, the density of $p$ is proportional to $p^{\nu - 1}(1-p)^{n_0 - \nu - 1}$. It is proper when $0 < \nu < n_0$.
:::

::: solution exr:conj-normal-gamma-proof
Prior times likelihood is proportional to
$$ \tau^{a_0 + n/2 - 1} e^{-b_0\tau} \cdot \tau^{1/2} \exp\Big(-\frac\tau2\big(\kappa_0(\mu - \mu_0)^2 + n(\mu - \bar x)^2 + q\big)\Big) . $$
By the identity of the hint, the bracket is $\kappa_n(\mu - \mu_n)^2 + 2(b_n - b_0)$. So the expression is $\tau^{a_n - 1}e^{-b_n\tau} \cdot \tau^{1/2}e^{-\kappa_n\tau(\mu - \mu_n)^2/2}$, the $\operatorname{NG}(\mu_n, \kappa_n, a_n, b_n)$ form. The identity follows by expanding both sides as quadratics in $\mu$ and comparing the coefficients.
:::

::: solution exr:conj-concentration
Claim: with $S_n = X_1 + \dots + X_n$, $P(|\lambda - \lambda_0| > \varepsilon \mid S_n) \to 0$ with the probability 1. The posterior $\operatorname{Gamma}(a + S_n, b + n)$ has the mean $m_n = \frac{a + S_n}{b + n} \to \lambda_0$ by the strong law, and the variance $v_n = \frac{a + S_n}{(b+n)^2} = \frac{m_n}{b + n} \to 0$. Chebyshev's inequality for the posterior gives the bound $\frac{v_n + (m_n - \lambda_0)^2}{\varepsilon^2} \to 0$.
:::

::: solution exr:conj-flat-logit
1. $p = \frac{e^\eta}{1 + e^\eta}$ and $\frac{dp}{d\eta} = p(1-p) = \frac{e^\eta}{(1 + e^\eta)^2}$. This is the density of $\eta$. It has a peak at 0 and tends to 0 at both ends, so it is not flat.
2. The density is $\frac{p^{-1/2}(1-p)^{-1/2}}{\pi} \, p(1-p) = \frac{\sqrt{p(1-p)}}{\pi} = \frac{1}{\pi}\frac{e^{\eta/2}}{1 + e^\eta}$. This equals $\frac1\pi\sqrt{I(\eta)}$, as the proposition says.
:::

::: solution exr:conj-unbiased-bayes
Conditioning on $X$: $E(\delta\theta) = E(\delta E(\theta \mid X)) = E\delta^2$. Conditioning on $\theta$: $E(\delta\theta) = E(\theta E(\delta \mid \theta)) = E\theta^2$. So $E(\delta - \theta)^2 = E\delta^2 - 2E(\delta\theta) + E\theta^2 = 0$.
:::

::: hint exr:conj-bayes-essay
1. $P(K = k) = \int_0^1 \binom nk p^k(1-p)^{n-k}\,dp = \binom nk \mathrm{B}(k+1, n-k+1)$.
2. Use @thm:conj-beta-binomial with $a = b = 1$.
3. $P(K = n) = E p^n$ for every $n$, so the prior has the moments $\frac{1}{n+1}$. A law on $[0, 1]$ is fixed by its moments, since polynomials approximate every continuous function uniformly on $[0, 1]$.
:::

::: hint exr:conj-jeffreys-essay
1. The information matrix is diagonal with the entries $\frac{1}{\sigma^2}$ and $\frac{2}{\sigma^2}$.
2. In $\tau = \sigma^{-2}$ the prior is $\tau^{-1/2}$. Then $a_n = \frac n2$, $b_n = \frac q2$ and $\kappa_n = n$ in @thm:conj-normal-gamma. The interval uses $t_{n, \alpha/2}\frac{\sqrt q}{n}$ in place of $t_{n-1, \alpha/2}\frac{\sqrt q}{\sqrt{n(n-1)}}$, so it is a little shorter, and its coverage is below the stated level.
:::

::: hint exr:conj-lindley
1. $\binom nk 2^{-n} \approx \frac{1}{\sqrt{2\pi n/4}}e^{-z^2/2}$, and $B_{01} = (n+1)\binom nk 2^{-n}$.
2. $\sqrt{\frac{2n}{\pi}} = e^{1.96^2/2} = 6.82$ gives $n \approx 73$. For larger $n$ the same $z$ favours $M_0$.
:::

::: hint exr:conj-compute-hpd
1. On $C \setminus D$ the density is at least $c$, and on $D \setminus C$ it is below $c$. Since $P(D) \ge P(C)$, the mass of $D \setminus C$ is at least that of $C \setminus D$, so its length is at least as large.
2. Use the quantile functions of the package `bayes`. For $\operatorname{Beta}(3, 11)$ at 95% you should find $[0.032, 0.421]$.
:::
