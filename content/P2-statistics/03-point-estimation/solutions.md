---
title: Solutions
---

## Check yourself

::: answer chk:pest-models
1. The data are the number $X$ of heads, with $\mathcal{X} = \{0, 1, \dots, 20\}$. The model is $\{\operatorname{Bin}(20, p) : p \in [0, 1]\}$, so $\theta = p$ and $\Theta = [0, 1]$.
2. No: $\theta$ and $-\theta$ give the same law $\mathcal{N}(\theta^2, 1)$. On $[0, \infty)$ the map $\theta \mapsto \theta^2$ is one to one, so the model is identifiable.
3. $\frac{nM}{k} = \frac{600}{7} \approx 85.7$ is not a whole number, so the probability is largest at $N = 85$, the integer part.
:::

::: answer chk:pest-estimators
1. $E \frac{X_1 + 3X_2}{4} = \frac{\mu + 3\mu}{4} = \mu$, so it is unbiased. Its variance is $\frac{1 + 9}{16}\sigma^2 = 0.625\,\sigma^2$, larger than the variance $0.5\,\sigma^2$ of $\bar X_2$.
2. $0.2^2 + 0.3^2 = 0.13$, by @thm:pest-bias-variance.
3. $M = 41$ and $n = 3$ give $\frac43 \cdot 41 - 1 \approx 53.7$. The mean is $\frac{73}{3}$, so $2\bar X - 1 \approx 47.7$.
:::

::: answer chk:pest-consistency
1. No, unless $X_1$ is constant. The probability $P(|X_1 - \mu| > \varepsilon)$ does not depend on $n$, so it does not tend to 0.
2. $\bar X_n \to p$ in probability by the weak law, and $h(u) = u(1 - u)$ is continuous, so @lem:pest-continuous-map gives $\bar X_n(1 - \bar X_n) \to p(1 - p)$.
3. The bias is $-\frac{3\mu}{n+3} + \frac5n \to 0$ and the variance is $\frac{n^2}{(n+3)^2} \cdot \frac{\sigma^2}{n} \to 0$. Apply @prop:pest-mse-consistent.
:::

::: answer chk:pest-moments
1. $\frac{1}{\hat p} = \bar X_n$, so $\hat p = \frac{1}{\bar X_n}$.
2. $\frac{\hat\alpha}{\hat\alpha + 1} = \bar X_n$ gives $\hat\alpha = \frac{\bar X_n}{1 - \bar X_n}$.
3. $\hat\alpha = \frac{9}{4.5} = 2$ and $\hat\beta = \frac{3}{4.5} \approx 0.67$ per millimetre.
:::

::: answer chk:pest-sufficiency
1. $P_p(X = (1, 0) \mid X_1 = 1) = P_p(X_2 = 0) = 1 - p$, which depends on $p$. So $X_1$ is not sufficient.
2. $\prod_i (1 - p)^{x_i - 1} p = p^n (1 - p)^{\sum_i x_i - n}$, so $\sum_i X_i$ is sufficient.
3. The joint density is $(2\pi\sigma^2)^{-n/2} \exp\big( -\frac{1}{2\sigma^2} \sum_i (x_i - \mu)^2 \big)$, so $\sum_i (X_i - \mu)^2$ is sufficient.
:::

::: answer chk:pest-exponential-families
1. $(1 - p)^{k-1} p = \exp\big( k \log(1 - p) + \log\frac{p}{1-p} \big)$. So $T(k) = k$, $h = 1$ on $\{1, 2, \dots\}$, $\eta = \log(1 - p) < 0$, and $A(\eta) = \log\frac{1-p}{p} = \eta - \log(1 - e^\eta)$.
2. $A'(\eta) = \frac{e^\eta}{1 + e^\eta} = p$ and $A''(\eta) = \frac{e^\eta}{(1 + e^\eta)^2} = p(1 - p)$.
3. Yes. The density is $\frac{1}{\sqrt{2\pi}} \exp\big( \frac x\theta - \frac{x^2}{2\theta^2} - \frac12 - \log\theta \big)$, with $T(x) = (x, x^2)$ and $\eta = (\frac1\theta, -\frac{1}{2\theta^2})$. The natural parameter runs over a curve, not an open set of $\mathbb{R}^2$.
:::

::: answer chk:pest-rao-blackwell
1. By symmetry $E(X_i \mid T)$ is the same for each $i$, and the $n$ values add up to $E(T \mid T) = T$. So $E(X_1 \mid T) = \frac Tn = \bar X_n$.
2. $E_p T(T - 1) = \operatorname{Var} T + (E T)^2 - E T = np(1 - p) + n^2 p^2 - np = n(n - 1)p^2$. The statistic $T$ is complete and sufficient, by the result for exponential families, so @thm:pest-lehmann-scheffe applies.
3. $0.9^4 \approx 0.656$ and $e^{-0.4} \approx 0.670$.
:::

::: answer chk:pest-comparison
1. $0.81 + 0.01\,\theta^2 < 1$ exactly when $|\theta| < \sqrt{19} \approx 4.36$.
2. About $101 \cdot \frac2\pi \approx 64$ observations.
3. $f(0) = \frac14$, so the efficiency is $4 \cdot \frac{1}{16} \cdot \frac{\pi^2}{3} = \frac{\pi^2}{12} \approx 0.82$.
:::

## Exercises

::: solution exr:pest-three-biases
1. $T_1$ and $T_2$ are unbiased, with the variances $\sigma^2$ and $\frac{\sigma^2}{2}$. $T_3 = \frac{n}{n+1}\bar X_n$ has the mean $\frac{n}{n+1}\mu$, so the bias $-\frac{\mu}{n+1}$, and the variance $\frac{n\sigma^2}{(n+1)^2}$.
2. The mean squared errors are $\sigma^2$, $\frac{\sigma^2}{2}$, $\frac{n\sigma^2 + \mu^2}{(n+1)^2}$ and $\frac{\sigma^2}{n}$ for $\bar X_n$.
3. With $n = 9$ and $\sigma = 1$, $T_3$ has the error $\frac{9 + \mu^2}{100}$ and $\bar X_9$ has $\frac19$. The first is smaller when $\mu^2 < \frac{100}{9} - 9 = \frac{19}{9}$, that is $|\mu| < 1.45$.
:::

::: solution exr:pest-mse-mean
1. $\bar X_n$ is unbiased, so its error is its variance $\frac{p(1 - p)}{n}$.
2. $p(1 - p)$ is largest at $p = \frac12$, so the largest error is $\frac{1}{4n}$.
3. $\frac{1}{4n} \le 0.001$ when $n \ge 250$.
:::

::: solution exr:pest-poisson-moments
1. The sum is 16, so $\hat\lambda = \bar X = 2$.
2. The sum of squares is 44, so $\hat m_2 = 5.5$ and $\hat\sigma_n^2 = 5.5 - 4 = 1.5$. Matching the variance gives $\hat\lambda = 1.5$, not 2. The method of moments depends on the choice of moments.
3. $e^{-2} \approx 0.135$.
:::

::: solution exr:pest-s2-normal-mse
1. Here $\sigma^4 = 81$, $E W = 81$ and $\operatorname{Var} W = 2 \cdot 9 \cdot 81 = 1458$. For $\frac W9$: bias 0, variance 18, error 18. For $\frac{W}{10}$: bias $-0.9$, variance 14.58, error 15.39. For $\frac{W}{11}$: bias $\frac{81}{11} - 9 \approx -1.64$, variance $\frac{1458}{121} \approx 12.05$, error $\frac{162}{11} \approx 14.73$.
2. $1 - \frac{14.73}{18} \approx 18$ percent.
3. By @prop:pest-s2-mse the errors are $\frac{2\sigma^4}{n+1}$ and $\frac{2\sigma^4}{n-1}$, with the ratio $\frac{n-1}{n+1}$.
:::

::: solution exr:pest-uniform-multiple
1. $E(cM_n - \theta)^2 = c^2 \frac{n}{n+2}\theta^2 - 2c \frac{n}{n+1}\theta^2 + \theta^2$. This quadratic in $c$ is smallest at $c = \frac{n+2}{n+1}$, with the value $\theta^2 \big( 1 - \frac{n(n+2)}{(n+1)^2} \big) = \frac{\theta^2}{(n+1)^2}$. Since $(n + 1)^2 > n(n + 2)$, this is a little below $\frac{\theta^2}{n(n+2)}$.
2. $\operatorname{Var} M = E M(M+1) - E M - (E M)^2 = \frac{n(N+1)(N+2)}{n+2} - \frac{n(N+1)}{n+1} - \frac{n^2(N+1)^2}{(n+1)^2}$. Take out $\frac{n(N+1)}{(n+1)^2(n+2)}$. What remains is $(N + 2)(n + 1)^2 - (n + 1)(n + 2) - n(n + 2)(N + 1) = N - n$. Then $\operatorname{Var}\big( (1 + \frac1n)M - 1 \big) = \frac{(n+1)^2}{n^2} \operatorname{Var} M = \frac{(N+1)(N-n)}{n(n+2)}$.
:::

::: solution exr:pest-factorization-four
1. $\prod_i \varphi(x_i - \mu) = (2\pi)^{-n/2} e^{-\sum_i x_i^2/2} \cdot e^{\mu \sum_i x_i - n\mu^2/2}$, so $\sum_i X_i$ is sufficient.
2. $(2\pi\sigma^2)^{-n/2} e^{-\sum_i x_i^2/(2\sigma^2)}$, so $\sum_i X_i^2$ is sufficient.
3. $\prod_i \frac{\beta^\alpha}{\Gamma(\alpha)} x_i^{\alpha-1} e^{-\beta x_i} = \frac{\prod_i x_i^{\alpha - 1}}{\Gamma(\alpha)^n} \cdot \beta^{n\alpha} e^{-\beta \sum_i x_i}$, so $\sum_i X_i$ is sufficient.
4. The joint density is $1\{\theta < \min_i x_i\} \, 1\{\max_i x_i < \theta + 1\}$, a function of $\theta$ and the pair $(\min_i X_i, \max_i X_i)$, which is sufficient.
:::

::: solution exr:pest-beta-family
1. $f(x) = \frac{1}{x(1 - x)} \exp\big( \alpha \log x + \beta \log(1 - x) - \log B(\alpha, \beta) \big)$ on $(0, 1)$. So $h(x) = \frac{1}{x(1-x)}$, $T(x) = (\log x, \log(1 - x))$, $\eta = (\alpha, \beta)$ and $B(\theta) = \log B(\alpha, \beta)$.
2. $\big( \sum_i \log X_i, \sum_i \log(1 - X_i) \big)$, by @prop:pest-expfam-sufficient.
3. With $\beta = 1$, $f(x) = \alpha x^{\alpha - 1} = \frac1x \exp(\alpha \log x + \log\alpha)$, so $A(\eta) = -\log\eta$. Then $E \log X = A'(\alpha) = -\frac1\alpha$.
:::

::: solution exr:pest-s2-consistent
1. $S_n^2$ is unbiased, and its variance tends to 0, so its error tends to 0 and @prop:pest-mse-consistent applies.
2. With $\mu_4 = 3\sigma^4$, the bracket is $\big( 3 - \frac{n-3}{n-1} \big)\sigma^4 = \frac{2n}{n-1}\sigma^4$, and the variance is $\frac{2\sigma^4}{n-1}$, as in @prop:pest-s2-mse.
:::

::: solution exr:pest-identifiable
1. $(\mu_1, \mu_2)$ and $(\mu_1 + 1, \mu_2 - 1)$ give the same law of the data.
2. Only functions of $\mu_1 + \mu_2$. If $g$ takes different values at two points with the same sum, the argument of @sec:pest-consistency shows that no estimator of $g$ is consistent. Functions $g = k(\mu_1 + \mu_2)$ with $k$ continuous are estimated by $k(\bar X_n)$.
3. The joint law determines the means $\mu_1 + \mu_2$ and $1 + \mu_2$, and these determine $\mu_2$ and then $\mu_1$. As both sample sizes grow, $\bar Y - 1 \to \mu_2$ and $\bar X - \bar Y + 1 \to \mu_1$.
:::

::: solution exr:pest-capture-bias
1. $P_N(K = 0) = \binom{N - M}{n} / \binom Nn > 0$ when $N - M \ge n$. On this event $\hat N = \frac{nM}{0}$ is infinite, so its mean is infinite or undefined.
2. $E_N \frac{1}{K+1} = \frac{1}{(M+1)\binom Nn} \sum_k \binom{M+1}{k+1}\binom{N-M}{n-k}$. With $j = k + 1$, the sum over $j \ge 1$ of $\binom{M+1}{j}\binom{N-M}{n+1-j}$ is $\binom{N+1}{n+1} - \binom{N-M}{n+1}$, by Vandermonde's identity. Multiply by $(M + 1)(n + 1)$ and use $(n + 1)\binom{N+1}{n+1} = (N + 1)\binom Nn$.
3. If $M + n \ge N$, then $N - M < n + 1$ and $\binom{N - M}{n + 1} = 0$. For Minh, $\tilde N = \frac{51 \cdot 41}{9} - 1 \approx 231.3$. Here $M + n = 90$ is far below the likely $N$, so $\tilde N$ is not exactly unbiased. But the last term of part 2 is tiny: for $N = 250$ the bias is about $-0.009$.
:::

::: solution exr:pest-compute
The estimator $2\bar X_n$ is the function `func(x []float64) float64 { return 2 * estimate.Mean(x) }`, and the multiples of $M_n$ use `estimate.Max` in the same way. Each estimator is passed to `MonteCarlo` with `Uniform(1)`, $n = 10$ and $\theta = 1$.

1. The exact values for $n = 10$: $2\bar X_n$ has the bias 0 and the error $\frac{1}{30} \approx 0.0333$. $M_n$ has the bias $-\frac{1}{11} \approx -0.091$, the variance $\frac{10}{121 \cdot 12} \approx 0.0069$ and the error $\frac{2}{132} \approx 0.0152$. $\frac{11}{10}M_n$ has the bias 0 and the error $\frac{1}{120} \approx 0.00833$. $\frac{12}{11}M_n$ has the bias $-\frac{1}{121}$ and the error $\frac{1}{121} \approx 0.00826$. A difference of more than 4 standard errors points to a mistake in the code.
2. For $n = 100$ the error of $2\bar X_n$ is $\frac{1}{300}$, about 10 times smaller. The errors of the multiples of $M_n$ are about $\frac{1}{n^2}$, about 100 times smaller.
3. The ratio of the variances of $\bar X_{11}$ and the median should be near the exact $0.66$, a little above the limit $0.64$.
:::

::: hint exr:pest-rb-convex
For 1, apply the conditional Jensen inequality to $Y = \delta - g(\theta)$, and take the mean with the tower rule. For 2, use $L(u) = u^2$. For 3, take $n = 2$, $\delta = X_1$, $\delta^* = \frac{X_1 + X_2}{2}$, $c = 0.4$ and $p = 0.95$: compute $P(|\delta - p| > c)$ and $P(|\delta^* - p| > c)$.
:::

::: hint exr:pest-order-sufficient
The joint mass function $\prod_i f(x_i; \theta)$ does not change when the $x_i$ are permuted, so it is a function of the sorted values. Given distinct sorted values, each of the $n!$ arrangements has the conditional probability $\frac{1}{n!}$. With repeats, count the distinct arrangements, with the multinomial coefficient.
:::

::: hint exr:pest-mvu-poisson-one
Given $T = t$, $X_1$ has the law $\operatorname{Bin}(t, \frac1n)$, as in @ex:pest-poisson-rao-blackwell. $T$ is complete (@ex:pest-complete-cases). For 3, differentiate $E s^T = e^{n\lambda(s - 1)}$ in $s$ to get $E\, T s^{T-1}$, and put $s = 1 - \frac1n$.
:::

::: hint exr:pest-gamma-consistency
Use @thm:pest-moments-consistent with the image $U$ of the moment map found in @sec:pest-moments; the gamma law has moments of all orders. For 2, $\sum_i X_i$ has the gamma law with the shape $n$ and the rate $\lambda$, and $\int_0^\infty \frac1s \frac{\lambda^n s^{n-1}}{(n-1)!} e^{-\lambda s} \, ds = \frac{\lambda}{n-1}$. For 3, the sum is complete and sufficient in an exponential family.
:::

::: hint exr:pest-pearson-crabs
The variance of $Y$ is $\lambda(1 - \lambda)d^2$, and the third central moment of $Y$ is that of a Bernoulli variable times $d^3$. With $u = 2\lambda - 1$, the two equations give $\frac{u^2}{1 - u^2} = \frac{k_3^2}{4(v - 1)^3}$, and the sign of $u$ is the sign of $k_3$. So the condition $\mu < \nu$ leaves one solution. For 4, the sample sixth moment is itself an estimate, with its own error.
:::

::: hint exr:pest-tanks
For 1, $M = 140$ gives $\frac54 \cdot 140 - 1 = 174$, and the mean $88.75$ gives $176.5$. Plug the estimates into the variances of @prop:pest-uniform-max. For 2, the joint mass function is $1/\binom Nn$ on sets with the maximum at most $N$. For 3, $E_n \phi(M) = \phi(n)$ because $M = n$ when $N = n$; continue upward, using $P_N(M = N) > 0$.
:::
