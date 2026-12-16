---
title: Solutions
---

## Check yourself

::: answer chk:cint-meaning
1. The ten events are independent, so the probability is $0.9^{10} \approx 0.349$.
2. $\alpha^{1/5} = 0.01^{0.2} = 0.398$, so the interval is $[4.7, \frac{4.7}{0.398}] = [4.7, 11.81]$. The higher level gives a longer interval.
3. The confidence coefficient is $\inf_\theta \gamma(\theta) = 0.93$. The interval is not a 95 percent interval, because its coverage is below 0.95 for $\theta \ge 1$.
:::

::: answer chk:cint-pivots
1. $t_{15, 0.025} = 2.131$ and $\frac{s}{\sqrt n} = 0.6$, so the interval is $20.3 \pm 1.279 = [19.02, 21.58]$.
2. $\frac{\bar X_n - \mu}{S_n} = \frac{1}{\sqrt n} \cdot \frac{\bar X_n - \mu}{S_n / \sqrt n}$ has the law of $\frac{T}{\sqrt n}$ with $T \sim t_{n-1}$, which does not depend on $\mu$ or $\sigma$. The law of $\bar X_n - \mu$ is $\mathcal N(0, \frac{\sigma^2}{n})$, which depends on $\sigma$.
3. $s^2 = 1.513$, so the bound is $\frac{9 \cdot 1.513}{4.168} = 3.267$.
:::

::: answer chk:cint-two-samples
1. $s_p^2 = \frac{4 \cdot 4 + 6 \cdot 6}{10} = 5.2$, with $5 + 7 - 2 = 10$ degrees of freedom.
2. $w_1 = 0.8$ and $w_2 = 0.857$, so $\nu = \frac{1.657^2}{0.8^2/4 + 0.857^2/6} = 9.72$.
3. The paired interval uses the variance of the differences, $\sigma_1^2 + \sigma_2^2 - 2\sigma_{12}$. When the two values of a pair have a positive covariance, this variance is much smaller than $\sigma_1^2 + \sigma_2^2$, and the gain is larger than the loss in degrees of freedom.
:::

::: answer chk:cint-proportion
1. $\hat p = 0.3$ and $\sqrt{\hat p(1 - \hat p)/50} = 0.0648$. The Wald interval is $0.3 \pm 0.127 = [0.173, 0.427]$. For Wilson, $c = 0.314$ and $h = 0.123$, so the interval is $[0.191, 0.438]$.
2. $c = \frac{n}{n + z^2} \hat p + \frac{z^2}{n + z^2} \cdot \frac12$ is a weighted mean of $\hat p$ and $\frac12$ with positive weights, so it lies between them.
3. The upper limit solves $P_p(X \le 0) = (1 - p)^n = \frac\alpha2$. For $n = 20$, $p = 1 - 0.025^{1/20} = 0.1684$.
:::

::: answer chk:cint-wald
1. $\hat\lambda = \frac{1}{2.4} = 0.4167$, and the standard error is $\frac{\hat\lambda}{\sqrt{50}} = 0.0589$. The interval is $0.4167 \pm 0.1155 = [0.301, 0.532]$.
2. $g'(\lambda) = \sqrt{I(\lambda)} = \frac1\lambda$ gives $g(\lambda) = \log\lambda$, and $\sqrt n (\log\hat\lambda - \log\lambda) \to \mathcal N(0, 1)$ in law.
3. $\log\hat\lambda \pm \frac{1.96}{\sqrt{50}} = -0.876 \pm 0.277$, and the exponential map gives $[0.316, 0.550]$. It is not symmetric about $\hat\lambda$.
:::

::: answer chk:cint-likelihood
1. With $\ell(p) = 7 \log p + 13 \log(1 - p)$ and $\hat p = 0.35$, the interval is the set of $p$ with $2\bigl(\ell(0.35) - \ell(p)\bigr) \le 3.841$.
2. As a function of $\mu = \frac1\lambda$ the log-likelihood is $-n\log\mu - \frac{s}{\mu}$, which takes the same value at $\mu$ as $\ell$ takes at $\lambda = \frac1\mu$. The maximum value is the same, so the two sets of the definition correspond under $x \mapsto \frac1x$.
3. If the total count $t$ is positive, then $\ell(\lambda) = t \log\lambda - n\lambda \to -\infty$ as $\lambda \to 0$, so the inequality fails near 0.
:::

::: answer chk:cint-prediction
1. The confidence interval is $50 \pm 2.064 \cdot 0.8 = [48.35, 51.65]$. The prediction interval is $50 \pm 2.064 \cdot 4\sqrt{1.04} = 50 \pm 8.42 = [41.58, 58.42]$, about five times as wide.
2. $n \ge \frac{1.96^2}{4 \cdot 0.01^2} = 9604$.
3. $n$ depends on $\frac{\sigma}{E}$ only, so it does not change.
:::

::: answer chk:cint-simultaneous
1. $0.95^{12} \approx 0.540$.
2. Each interval needs the level $1 - \frac{0.05}{12} = 0.9958$. A two-sided normal interval then uses $z_{0.05/24} = 2.865$.
3. $\varepsilon = \sqrt{\frac{\log(2/0.1)}{800}} = 0.0612$, so $2\varepsilon = 0.122$.
:::

## Exercises

::: solution exr:cint-t-data
For brand B, $\bar y = 17.58$, $s_2 = 1.324$ and the standard error is 0.419. With $t_{9, 0.025} = 2.262$, the interval is $[16.63, 18.53]$. For brand A, $s_1 = 1.986$, the standard error is 0.702 and $t_{7, 0.025} = 2.365$, so the interval is $[18.16, 21.49]$. The two intervals overlap, from 18.16 to 18.53. But the pooled interval of @thm:cint-two-sample-t for $\mu_1 - \mu_2$ is $[0.59, 3.90]$, which excludes 0. An overlap of two intervals does not show that the means may be equal, because the standard error of a difference is less than the sum of the two standard errors.
:::

::: solution exr:cint-variance
$7 s_1^2 = 27.615$, so the interval for $\sigma^2$ is $[\frac{27.615}{14.067}, \frac{27.615}{2.167}] = [1.963, 12.74]$, and the interval for $\sigma$ is $[1.401, 3.570]$.
:::

::: solution exr:cint-wilson-eight
$\hat p = 0.4$ and the standard error is 0.1095, so the Wald interval is $0.4 \pm 0.215 = [0.185, 0.615]$. For Wilson, $c = \frac{0.4 + 0.096}{1.192} = 0.416$ and $h = 0.197$, so the interval is $[0.219, 0.613]$. The Wilson centre is moved from 0.4 toward $\frac12$, and the interval is shorter.
:::

::: solution exr:cint-sleep-99
The standard error is $\frac{1.230}{\sqrt{10}} = 0.389$. The 99 percent interval is $1.58 \pm 3.250 \cdot 0.389 = [0.316, 2.844]$. The lower bound is $1.58 - 2.821 \cdot 0.389 = 0.483$. Both exclude 0, so the conclusion survives at the level 99 percent.
:::

::: solution exr:cint-pooled
1. $s_p^2 = \frac{11 \cdot 0.64 + 14 \cdot 0.81}{25} = 0.735$, and the standard error is $\sqrt{0.735 (\frac1{12} + \frac1{15})} = 0.332$. With $t_{25, 0.025} = 2.060$, the interval is $0.6 \pm 0.684 = [-0.084, 1.284]$.
2. $w_1 = 0.0533$ and $w_2 = 0.054$, so the standard error is 0.328 and $\nu = 24.7$. With $t_{24.7, 0.025} \approx 2.061$, the interval is $[-0.075, 1.275]$. The two intervals nearly agree, because the variances and the sizes are close. Both contain 0.
:::

::: solution exr:cint-welch-df
Write $a = w_1$ and $b = w_2$, so that $\nu = \frac{(a + b)^2}{a^2/(m-1) + b^2/(n-1)}$. By the Cauchy-Schwarz inequality,
$$ (a + b)^2 \le \Bigl(\frac{a^2}{m-1} + \frac{b^2}{n-1}\Bigr)\bigl((m - 1) + (n - 1)\bigr), $$
so $\nu \le m + n - 2$, with equality when $\frac{a}{m-1} = \frac{b}{n-1}$. With $k = \min(m, n) - 1$, the denominator is at most $\frac{a^2 + b^2}{k} \le \frac{(a+b)^2}{k}$, so $\nu \ge k$.
:::

::: solution exr:cint-plan
1. $n \ge \frac{1.96^2}{4 \cdot 0.02^2} = 2401$. For 99 percent, $n \ge \frac{2.576^2}{4 \cdot 0.02^2} = 4147.4$, so 4148.
2. $n \ge \bigl(\frac{1.96 \cdot 15}{2}\bigr)^2 = 216.1$, so 217 bags.
:::

::: solution exr:cint-zero
$\hat p = 0$, so the Wald interval is the single point $\{0\}$. The Wilson interval is $[0, 0.278]$, and the Clopper-Pearson interval is $[0, 1 - 0.025^{1/10}] = [0, 0.3085]$. Report Wilson's or Clopper-Pearson's. The Wald interval claims a certainty that ten parts cannot give.
:::

::: solution exr:cint-exponential-mean
The rate interval is $[\frac{\chi^2_{10, 0.975}}{13}, \frac{\chi^2_{10, 0.025}}{13}]$, and $x \mapsto \frac1x$ is decreasing. So the interval for $\frac1\lambda$ is $[\frac{13}{20.483}, \frac{13}{3.247}] = [0.635, 4.004]$ minutes. The lower bound is $\frac{13}{18.307} = 0.710$ minutes.
:::

::: solution exr:cint-coverage-curves
1. The curves are those of @fig:cint-coverage. Over $p \in [0.01, 0.99]$, the mean coverage is 0.889 for Wald, 0.953 for Wilson and 0.973 for Clopper-Pearson.
2. For $n = 100$ the minimum of the Wald coverage on the grid is 0.633, and for $n = 1000$ it is 0.914, both near the ends. The Wald curve approaches 0.95 at each fixed $p$, but not uniformly in $p$.
3. A `Method` for Agresti and Coull computes $\tilde p = \frac{k+2}{n+4}$ and returns $\tilde p \pm z\sqrt{\tilde p(1 - \tilde p)/(n+4)}$. For $n = 30$ its mean coverage is 0.959 and its minimum is 0.934, against 0.953 and 0.899 for Wilson. It is a little more conservative than Wilson's interval.
:::

::: solution exr:cint-one-sided-exact
1. $F_p(x) = P_p(X \le x)$ decreases in $p$ for $x < n$. So $p > p_U^1(x)$ holds if and only if $F_p(x) < \alpha$. Let $x^*$ be the largest $x$ with $F_p(x) < \alpha$. Then $P_p(p > p_U^1(X)) = P_p(X \le x^*) = F_p(x^*) < \alpha$. If no such $x$ exists, the probability is 0.
2. $P_p(X \le 0) = (1 - p)^n = \alpha$ gives $p_U^1(0) = 1 - \alpha^{1/n}$. Since $\alpha^{1/n} = e^{(\log\alpha)/n} \approx 1 + \frac{\log\alpha}{n}$, $p_U^1(0) \approx \frac{-\log 0.05}{n} = \frac{2.996}{n}$. For $n = 10$ the exact bound is 0.259, and for $n = 100$ it is 0.0295.
:::

::: solution exr:cint-arcsine
1. Apply the delta method (@prop:sdist-delta-method) to $\sqrt n(\hat p - p) \to \mathcal N(0, p(1-p))$ with $g(p) = \arcsin\sqrt p$. Then $g'(p) = \frac{1}{2\sqrt{p(1-p)}}$, and $g'(p)^2 p(1 - p) = \frac14$.
2. $\arcsin\sqrt{0.4} = 0.6847$, and the half width is $\frac{1.96}{2\sqrt{20}} = 0.219$. The interval $[0.466, 0.904]$ maps back under $u \mapsto \sin^2 u$ to $[0.202, 0.617]$. It lies close to the Wilson interval $[0.219, 0.613]$.
:::

::: solution exr:cint-wald-low
If $X = 0$, then $\hat p = 0$ and the Wald interval is $\{0\}$, which misses every $p > 0$. So the coverage at $p$ is at most $1 - (1 - p)^n$. For $0 < p < 1 - 0.05^{1/n}$, $(1 - p)^n > 0.05$, and the coverage is below 0.95.
:::

::: solution exr:cint-predict-exponential
1. $2\lambda X_{n+1} \sim \chi^2_2$ and $2\lambda n\bar X_n \sim \chi^2_{2n}$, and they are independent. So $\frac{X_{n+1}}{\bar X_n} = \frac{2\lambda X_{n+1}/2}{2\lambda n\bar X_n/(2n)}$ has the law $F(2, 2n)$, which does not depend on $\lambda$.
2. By @thm:cint-pivot-interval, $[\bar X_n F_{2, 2n, 1-\alpha/2}, \bar X_n F_{2, 2n, \alpha/2}]$ contains $X_{n+1}$ with the probability $1 - \alpha$.
3. $[1.3 \cdot 0.0254, 1.3 \cdot 5.456] = [0.033, 7.09]$ minutes. The interval is far from symmetric about $\bar x$, as the exponential law is.
:::

::: hint exr:cint-neyman
Look for two functions of the sample, a lower and an upper limit. Look for the condition that the probability of the event "lower limit $\le \theta \le$ upper limit" equals the same number for every value of $\theta$. Then ask what that probability refers to once the sample is known.
:::

::: hint exr:cint-brown
For $p = 0.2$ the lowest coverage between $n = 10$ and $n = 100$ is 0.815, at $n = 15$, and the coverage is 0.946 at $n = 30$ but 0.905 at $n = 40$. As $n$ grows, the set of $k$ whose interval covers $p$ changes one value at a time, and the binomial mass at the end values of that set rises and falls.
:::

::: hint exr:cint-wilson-1927
Wilson writes the event $|\hat p - p| \le z\sqrt{p(1-p)/n}$, squares it and solves the quadratic in $p$, as in the proof of @prop:cint-wilson-solves. Compare the centre $c$ with Laplace's rule $\frac{x+1}{n+2}$.
:::
