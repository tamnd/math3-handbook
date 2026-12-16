---
title: Exercises
---

::: exercise exr:pest-three-biases {level=1}
Let $X_1, \dots, X_n$ be a sample with the mean $\mu$ and the variance $\sigma^2$, with $n \ge 2$. Consider the estimators $T_1 = X_1$, $T_2 = \frac{X_1 + X_2}{2}$ and $T_3 = \frac{1}{n+1} \sum_{i=1}^n X_i$ of $\mu$.

1. Find the bias and the variance of each estimator.
2. Find the mean squared error of each estimator, and of $\bar X_n$.
3. For $n = 9$ and $\sigma = 1$, for which $\mu$ does $T_3$ have a smaller mean squared error than $\bar X_n$?
:::

::: exercise exr:pest-mse-mean {level=1}
Let $X_1, \dots, X_n$ be Bernoulli with the parameter $p$.

1. Find the mean squared error of $\bar X_n$ as an estimator of $p$.
2. Find its largest value over $p \in [0, 1]$.
3. How large must $n$ be so that the mean squared error is at most $0.001$ for every $p$?
:::

::: exercise exr:pest-poisson-moments {level=1}
Kenji counts the cars that pass his window in 8 one-minute periods: 2, 0, 3, 1, 1, 4, 2, 3.

1. Assume a Poisson model. Find the method of moments estimate of $\lambda$ from the first moment.
2. The Poisson law also has the variance $\lambda$. Find the estimate $\hat\sigma_n^2$ of the variance. Does the second moment give the same estimate of $\lambda$?
3. Estimate the probability of a minute with no car, by putting the estimate of part 1 into $e^{-\lambda}$.
:::

::: exercise exr:pest-s2-normal-mse {level=2}
Let $X_1, \dots, X_{10}$ be a normal sample with $\sigma^2 = 9$, and $W = \sum_i (X_i - \bar X)^2$.

1. Find the bias, the variance and the mean squared error of $\frac W9$, $\frac{W}{10}$ and $\frac{W}{11}$ as estimators of $\sigma^2$.
2. By what percentage is the mean squared error of $\frac{W}{11}$ below that of $S^2$?
3. Show that for any $n \ge 2$ the ratio of the mean squared errors of $\frac{W}{n+1}$ and $S_n^2$ is $\frac{n-1}{n+1}$.
:::

::: exercise exr:pest-uniform-multiple {level=2}
1. In the uniform model on $(0, \theta)$, find the constant $c$ that minimizes the mean squared error of $cM_n$, and show that the smallest error is $\frac{\theta^2}{(n+1)^2}$. Compare with $\frac{\theta^2}{n(n+2)}$ for the unbiased multiple.
2. In the serial number model, use $E_N M(M+1) = \frac{n(N+1)(N+2)}{n+2}$ from the proof of @prop:pest-uniform-max to show that
$$ \operatorname{Var}_N M = \frac{n(N + 1)(N - n)}{(n + 1)^2 (n + 2)} , $$
and deduce the variance of $(1 + \frac1n)M - 1$.
:::

::: exercise exr:pest-factorization-four {level=2}
Use @thm:pest-factorization to find a sufficient statistic in each model, for a sample $X_1, \dots, X_n$.

1. $\mathcal{N}(\mu, 1)$ with $\mu$ unknown.
2. $\mathcal{N}(0, \sigma^2)$ with $\sigma^2$ unknown.
3. The gamma law with a known shape $\alpha$ and an unknown rate $\beta$.
4. The uniform law on $(\theta, \theta + 1)$ with $\theta \in \mathbb{R}$. Here the sufficient statistic has two components, although $\theta$ has one.
:::

::: exercise exr:pest-beta-family {level=2}
1. Write the beta law with the density $\frac{x^{\alpha - 1}(1 - x)^{\beta - 1}}{B(\alpha, \beta)}$ on $(0, 1)$ (@def:beta-law) as a two-parameter exponential family. Name $h$, $T$, $\eta$ and $B(\theta)$.
2. Find a sufficient statistic for a sample of size $n$.
3. With $\beta = 1$ fixed, find $A(\eta)$ for the natural parameter $\eta = \alpha$ and use @prop:pest-expfam-moments to find $E \log X$.
:::

::: exercise exr:pest-s2-consistent {level=2}
Let $X_1, X_2, \dots$ be a sample with $E X_1^4 < \infty$, the variance $\sigma^2$ and the fourth central moment $\mu_4$. One can show that
$$ \operatorname{Var} S_n^2 = \frac1n \Big( \mu_4 - \frac{n - 3}{n - 1} \sigma^4 \Big) . $$

1. Use this formula and @prop:pest-mse-consistent to prove that $S_n^2$ is consistent for $\sigma^2$.
2. Check the formula for normal data, where $\mu_4 = 3\sigma^4$, against @prop:pest-s2-mse.
:::

::: exercise exr:pest-identifiable {level=2}
Ana weighs an object of the unknown mass $\mu_1$ on a scale with the unknown offset $\mu_2$. Each reading is $X_i \sim \mathcal{N}(\mu_1 + \mu_2, 1)$, independent.

1. Show that the model with $\theta = (\mu_1, \mu_2) \in \mathbb{R}^2$ is not identifiable.
2. Which functions $g(\mu_1, \mu_2)$ can have a consistent estimator?
3. Ana also weighs a reference object of the known mass 1 kg, with readings $Y_j \sim \mathcal{N}(1 + \mu_2, 1)$. Show that the joint model for the $X_i$ and $Y_j$ is identifiable, and give consistent estimators of $\mu_1$ and $\mu_2$.
:::

::: exercise exr:pest-capture-bias {level=2}
In the capture model, let $K$ be hypergeometric with the parameters $N$, $M$ and $n$.

1. Show that $P_N(K = 0) > 0$ when $N - M \ge n$. Explain why $\hat N = \frac{nM}{K}$ has no finite mean.
2. Use $\frac{1}{k+1} \binom Mk = \frac{1}{M+1} \binom{M+1}{k+1}$ and the identity of Vandermonde to show that
$$ E_N \Big[ \frac{(M + 1)(n + 1)}{K + 1} \Big] = N + 1 - \frac{(n + 1) \binom{N - M}{n + 1}}{\binom Nn} . $$
3. Deduce that $\tilde N = \frac{(M + 1)(n + 1)}{K + 1} - 1$ is unbiased for $N$ when $M + n \ge N$. Compute $\tilde N$ for Minh's data.
:::

::: exercise exr:pest-compute {level=2 compute=true}
Use the package `examples/P2/estimate` with the sampler `Uniform(1)`, $n = 10$ and $R = 100000$ repetitions to estimate the bias, the variance and the mean squared error of four estimators of $\theta = 1$: $2\bar X_n$, $M_n$, $\frac{n+1}{n} M_n$ and $\frac{n+2}{n+1} M_n$. Write the last one and $2\bar X_n$ as small functions of the type `Estimator`.

1. Compare each estimate with the exact value from @prop:pest-uniform-max and @exr:pest-uniform-multiple. Are the differences within 3 standard errors?
2. Repeat with $n = 100$. How do the mean squared errors scale with $n$?
3. Run the same program with the sampler `Normal(0, 1)` in place of `Uniform(1)` and the estimators $\bar X_n$ and `Median` of $\mu = 0$, for $n = 11$. Compare the ratio of the variances with the limit $\frac2\pi$ and with the exact value in @pit:pest-efficiency-asymptotic.
:::

::: exercise exr:pest-rb-convex {level=3}
Let $L$ be a convex function on $\mathbb{R}$, and define the risk $R_\delta(\theta) = E_\theta L\big(\delta - g(\theta)\big)$. Let $T$ be sufficient and $\delta^* = E(\delta \mid T)$.

1. Prove that $R_{\delta^*}(\theta) \le R_\delta(\theta)$ for every $\theta$, by the conditional form of Jensen's inequality, $L(E(Y \mid T)) \le E(L(Y) \mid T)$.
2. Derive part 2 of @thm:pest-rao-blackwell, as an inequality, from part 1.
3. Give an example of a loss function that is not convex for which the conclusion fails. (Try $L(u) = 1\{|u| > c\}$ in the Bernoulli model.)
:::

::: exercise exr:pest-order-sufficient {level=3}
Let $X_1, \dots, X_n$ be independent with a common mass function $f(x; \theta)$ on a countable set, and let $X_{(1)} \le \dots \le X_{(n)}$ be the sorted sample, the [[sample-order-statistic|order statistics]] of @def:desc-order-statistics.

1. Show with @thm:pest-factorization that the sorted sample is sufficient for $\theta$, whatever the model.
2. Compute the conditional law of $(X_1, \dots, X_n)$ given the sorted sample directly, when the $n$ values are distinct. What changes when some values repeat?
:::

::: exercise exr:pest-mvu-poisson-one {level=3}
Let $X_1, \dots, X_n$ be a Poisson sample, $n \ge 2$, and $T = \sum_i X_i$. We want $g(\lambda) = P_\lambda(X_1 = 1) = \lambda e^{-\lambda}$.

1. Start from $\delta = 1\{X_1 = 1\}$ and show that $E(\delta \mid T) = \frac Tn \big( 1 - \frac1n \big)^{T - 1}$.
2. Prove that this is the minimum variance unbiased estimator of $\lambda e^{-\lambda}$.
3. Check the unbiasedness directly with the probability generating function of $T$.
:::

::: exercise exr:pest-gamma-consistency {level=3}
1. Prove that the method of moments estimators $\hat\alpha$ and $\hat\beta$ of @ex:pest-gamma-moments are strongly consistent. State which moments of the gamma law you use.
2. In the exponential model ($\alpha = 1$ known), the method of moments gives $\hat\lambda = \frac{1}{\bar X_n}$. Using the gamma law of $\sum_i X_i$ (@thm:gamma-mean-variance and its density), show that $E_\lambda \hat\lambda = \frac{n}{n - 1} \lambda$ for $n \ge 2$.
3. Show that $\frac{n - 1}{\sum_i X_i}$ is the minimum variance unbiased estimator of $\lambda$, and that it is consistent.
:::

::: exercise exr:pest-pearson-crabs {level=4 source=pearson1894}
In 1894 Karl Pearson fitted a mixture of two normal laws to measurements of crabs by matching five moments, and reduced the problem to an equation of degree 9. Here is a smaller version. Let one observation have the density $\lambda \varphi(x - \mu) + (1 - \lambda) \varphi(x - \nu)$, with known unit variances and $\mu < \nu$, as in @ex:pest-mixture-labels.

1. Write $X = Y + Z$, where $Y$ takes the value $\mu$ with the probability $\lambda$ and $\nu$ with the probability $1 - \lambda$, and $Z \sim \mathcal{N}(0, 1)$ is independent of $Y$. Find the mean $m$, the variance $v$ and the third central moment $k_3$ of $X$ in terms of $\lambda$, $\mu$ and $d = \nu - \mu$.
2. Show that $v - 1 = \lambda(1 - \lambda) d^2$ and $k_3 = \lambda(1 - \lambda)(2\lambda - 1) d^3$. Solve for $\lambda$, $d$ and $\mu$ when $v > 1$ and $k_3 \ne 0$. How many solutions are there?
3. What goes wrong when the sample gives $\hat v \le 1$? Relate this to @pit:pest-moments-outside.
4. With unknown variances, Pearson needed five moments and the equation of degree 9, which can have more than one admissible root [@amendola2016]. Explain why a sixth moment can choose between two roots, and why this choice is itself random.
:::

::: exercise exr:pest-tanks {level=4 source=ruggles1947}
In the Second World War, analysts at the American Embassy in London estimated the German production of tyres, tanks and other equipment from the serial numbers on captured items [@ruggles1947]. After the war the estimates were compared with German records, and they were closer than the estimates of conventional intelligence [@simon2023].

1. Suppose the serial numbers of 4 captured tanks of one month are 31, 116, 68 and 140, out of $1, \dots, N$. Compute the two unbiased estimates of @prop:pest-uniform-max and their estimated standard errors.
2. Show that the maximum $M$ is sufficient for $N$ in the serial number model.
3. Prove that $M$ is complete.
4. Conclude that $(1 + \frac1n)M - 1$ is the minimum variance unbiased estimator of $N$. How does the model change when several factories use separate ranges?
:::

## Talk about it

- You can use an estimator with the bias 0 and a large variance, or one with a small bias and a small variance. Which would you choose to estimate the size of a fish stock for a fishing quota? Does the answer depend on who pays for an error in each direction?
- Sufficiency says that the order of coin tosses carries no information about $p$. Discuss in a group a case where the order of the results does matter, and what that says about the model.
- The serial number method beat the intelligence reports in the war. Discuss why a simple statistical model can beat expert judgement, and when it might not.
