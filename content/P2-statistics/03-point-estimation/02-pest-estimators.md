---
title: Estimators
---

A factory numbers its machines $1, 2, \dots, N$ in the order it makes them. Sara sees five machines, with the numbers 14, 61, 33, 87 and 52. How many machines has the factory made? Two answers come to mind. The numbers are spread evenly over $1, \dots, N$, so their mean should be near the middle $\frac{N+1}{2}$. The mean is 49.4, and this gives $2 \cdot 49.4 - 1 = 97.8$. Or we can start from the largest number, 87. The five numbers cut $1, \dots, N$ into pieces, and the gap above 87 should be about as long as the mean gap between the numbers. This gives $87 + \frac{87}{5} - 1 = 103.4$. Which rule should Sara trust? To answer, we look at each rule as a random variable, and we ask how it behaves over all the samples that could have occurred.

## Estimators and bias

::: definition def:pest-estimator (Estimator)
Let $\{P_\theta : \theta \in \Theta\}$ be a model for the data $X$, and let $g(\theta)$ be the number we want to know. An **estimator** of $g(\theta)$ is a statistic $T = t(X)$ used to guess $g(\theta)$. Here $t$ is a known function on the sample space, and it does not depend on $\theta$. The value $t(x)$ at the observed data is the estimate.
:::

The definition asks little. The constant $T = 7$ is an estimator, and so is the first observation. The definition only excludes rules that use the unknown $\theta$. The quality of an estimator is not in the definition. It comes from the law of $T$ under each $P_\theta$, which Chapter 2 calls the [[sampling-distribution|sampling distribution]] of $T$ (@def:sdist-sampling-distribution). An estimator of $\theta$ is often written $\hat\theta$, and $\hat\theta_n$ when we want to show the size $n$ of the sample.

::: definition def:pest-bias (Bias and unbiased estimators)
Let $T$ be an estimator of $g(\theta)$ with $E_\theta |T| < \infty$ for each $\theta$. The **bias** of $T$ is the function
$$ b_T(\theta) = E_\theta T - g(\theta) , \qquad \theta \in \Theta . $$
The estimator is **unbiased** when $b_T(\theta) = 0$ for every $\theta \in \Theta$.
:::

The words "for every $\theta$" matter. The constant $T = 7$ has the bias $7 - \theta$, which is 0 when $\theta = 7$. It is not unbiased, because the condition must hold at the unknown true value, whatever it is.

::: example ex:pest-mean-variance-bias
Let $X_1, \dots, X_n$ be a sample from any law with the mean $\mu$ and the variance $\sigma^2$. The [[sample-mean|sample mean]] $\bar X_n$ has $E \bar X_n = \mu$ by @thm:linearity-expectation, so it is an unbiased estimator of $\mu$. Its variance is $\frac{\sigma^2}{n}$ by @thm:variance-of-sum.

For the variance, put $W = \sum_{i=1}^n (X_i - \bar X_n)^2 = \sum_{i=1}^n X_i^2 - n \bar X_n^2$. With $E X_i^2 = \sigma^2 + \mu^2$ and $E \bar X_n^2 = \frac{\sigma^2}{n} + \mu^2$ (@prop:variance-formula),
$$ E W = n(\sigma^2 + \mu^2) - n \Big( \frac{\sigma^2}{n} + \mu^2 \Big) = (n - 1) \sigma^2 . $$
So the [[sample-variance|sample variance]] $S_n^2 = \frac{W}{n-1}$ of Chapter 1 (@def:desc-sample-variance) is unbiased for $\sigma^2$. The variance with the divisor $n$, $\hat\sigma_n^2 = \frac{W}{n}$, has the mean $\frac{n-1}{n} \sigma^2$ and the bias $-\frac{\sigma^2}{n}$. It is too small on average. The reason is that the deviations are taken from $\bar X_n$, which lies closer to the data than $\mu$ does.
:::

::: example ex:pest-uniform-max-bias
In the uniform model on $(0, \theta)$, the largest observation $M_n = \max_i X_i$ can never exceed $\theta$. So $M_n < \theta$ with probability 1, and $E_\theta M_n < \theta$: the estimator $M_n$ is biased. Its distribution function is $P_\theta(M_n \le m) = P_\theta(X_1 \le m)^n = (m/\theta)^n$ for $0 \le m \le \theta$, so $M_n$ has the density $\frac{n m^{n-1}}{\theta^n}$ and
$$ E_\theta M_n = \int_0^\theta m \, \frac{n m^{n-1}}{\theta^n} \, dm = \frac{n}{n+1} \theta . $$
Hence $\frac{n+1}{n} M_n$ is unbiased.
:::

::: pitfall pit:pest-bias-not-invariant (Unbiased for $\sigma^2$ does not mean unbiased for $\sigma$)
If $T$ is unbiased for $\theta$, then $h(T)$ is in general not unbiased for $h(\theta)$. The sample standard deviation $S_n = \sqrt{S_n^2}$ is biased for $\sigma$. The square root is concave, so Jensen's inequality (@thm:jensen) gives $E S_n \le \sqrt{E S_n^2} = \sigma$, with equality only when $S_n$ is constant. For a normal sample of size 2, $S_2 = |X_1 - X_2| / \sqrt 2$, and $E S_2 = \frac{2\sigma}{\sqrt{2\pi}} \approx 0.80\,\sigma$.
:::

## The mean squared error

Bias measures the error on average, but a small average error can hide large errors in both directions. We need a measure that counts both.

::: definition def:pest-mse (Mean squared error)
The **mean squared error** of an estimator $T$ of $g(\theta)$ is the function
$$ \operatorname{MSE}_T(\theta) = E_\theta \big( T - g(\theta) \big)^2 , \qquad \theta \in \Theta . $$
:::

The square root of the variance of $T$ is the [[standard-error|standard error]] of $T$. The next theorem splits the mean squared error into a part from the bias and a part from the variance.

::: theorem thm:pest-bias-variance (Bias and variance)
If $E_\theta T^2 < \infty$, then
$$ \operatorname{MSE}_T(\theta) = \operatorname{Var}_\theta T + b_T(\theta)^2 . $$
:::

::: proof
Fix $\theta$ and put $m = E_\theta T$. Then $T - g(\theta) = (T - m) + b_T(\theta)$, where $b_T(\theta) = m - g(\theta)$ is a number. Square and take the mean:
$$ E_\theta (T - g(\theta))^2 = E_\theta (T - m)^2 + 2 b_T(\theta) \, E_\theta (T - m) + b_T(\theta)^2 . $$
The middle term is 0, because $E_\theta(T - m) = 0$. The first term is $\operatorname{Var}_\theta T$ (@def:variance).
:::

So an estimator can fail in two ways. Its values can be centred away from the target, or they can be spread widely around their centre. @fig:pest-bias-variance shows the four cases. For an unbiased estimator the mean squared error is the variance.

::: figure fig:pest-bias-variance {fig=p2-pest-bias-variance width=1}
Four sampling densities of an estimator of $\theta = 0$, each normal with the bias $b$ and the standard deviation $s$. The mean squared error $s^2 + b^2$ is 0.09 for $b = 0$, $s = 0.3$; 0.73 for $b = 0.8$, $s = 0.3$; 0.64 for $b = 0$, $s = 0.8$; and 1.28 for $b = 0.8$, $s = 0.8$.
:::

## Bias against variance: estimating a normal variance

For a normal sample the law of $W = \sum_i (X_i - \bar X_n)^2$ is known. Chapter 2 proves that $W / \sigma^2$ has the [[chi-squared-distribution|chi-squared law]] with $n - 1$ degrees of freedom (@thm:sdist-normal-sample). This is the gamma law with the shape $\frac{n-1}{2}$ and the rate $\frac12$, so $E W = (n - 1)\sigma^2$ and $\operatorname{Var} W = 2(n - 1)\sigma^4$ by @thm:gamma-mean-variance.

::: proposition prop:pest-s2-mse (Estimators of a normal variance)
Let $X_1, \dots, X_n$ be a normal sample with $n \ge 2$, and for $d > 0$ let $V_d = W / d$. Then
$$ \operatorname{MSE}_{V_d}(\sigma^2) = \frac{2(n - 1) + (n - 1 - d)^2}{d^2} \, \sigma^4 . $$
In particular $S_n^2 = V_{n-1}$ has the mean squared error $\frac{2\sigma^4}{n-1}$, and $\hat\sigma_n^2 = V_n$ has $\frac{2n - 1}{n^2} \sigma^4$, which is smaller. Among all $V_d$, the smallest mean squared error is $\frac{2\sigma^4}{n+1}$, at $d = n + 1$.
:::

::: proof
$V_d$ has the variance $\frac{2(n-1)\sigma^4}{d^2}$ and the bias $\frac{(n-1)\sigma^2}{d} - \sigma^2 = \frac{(n - 1 - d)\sigma^2}{d}$. Add the variance and the squared bias (@thm:pest-bias-variance). For the minimum, put $u = \frac1d$. The mean squared error divided by $\sigma^4$ is
$$ 2(n - 1)u^2 + \big( (n - 1)u - 1 \big)^2 = (n^2 - 1) u^2 - 2(n - 1) u + 1 , $$
a quadratic in $u$ with the minimum at $u = \frac{n-1}{n^2 - 1} = \frac{1}{n+1}$. Its value there is $1 - \frac{n-1}{n+1} = \frac{2}{n+1}$. Finally $\frac{2n-1}{n^2} < \frac{2}{n-1}$, because $(2n - 1)(n - 1) = 2n^2 - 3n + 1 < 2n^2$.
:::

With $n = 5$ and $\sigma^2 = 4$, the sample variance has the mean squared error $\frac{2 \cdot 16}{4} = 8$, and $\hat\sigma_5^2$ has $\frac{9 \cdot 16}{25} = 5.76$. The biased estimator is better by about 28 percent. It gives up a little bias, and in return its variance falls by the factor $\big(\frac{n-1}{n}\big)^2$. @fig:pest-s2-mse shows the three errors for $n$ from 2 to 20. The differences are large for small samples and vanish as $n$ grows.

::: figure fig:pest-s2-mse {fig=p2-pest-s2-mse width=0.75}
The mean squared errors of $W/(n-1)$, $W/n$ and $W/(n+1)$ as estimators of $\sigma^2 = 1$ for normal samples of size $n = 2, \dots, 20$. The divisor $n + 1$ is the best of the three for each $n$, and the unbiased divisor $n - 1$ is the worst.
:::

::: pitfall pit:pest-unbiased-not-best (Unbiased is not the same as best)
Unbiasedness is one property among others, and it can cost more than it gives, as for $S_n^2$ above. In some models the only unbiased estimator is absurd. Let $X$ be one Poisson observation, and suppose we want $g(\lambda) = e^{-2\lambda}$. If $E_\lambda t(X) = e^{-2\lambda}$ for all $\lambda > 0$, then $\sum_k t(k) \frac{\lambda^k}{k!} = e^{-\lambda}$, and the series of $e^{-\lambda}$ forces $t(k) = (-1)^k$. This estimator takes only the values 1 and $-1$, and it guesses a probability between 0 and 1 by the number $-1$ whenever $X$ is odd.
:::

## The serial number problem

We return to Sara's machines. In the serial number model, the $n$ numbers are drawn without replacement from $1, \dots, N$. Let $M$ be the largest number seen and $\bar X$ the mean of the numbers.

::: proposition prop:pest-uniform-max (Estimators from the maximum)
1. In the uniform model on $(0, \theta)$, the estimator $\frac{n+1}{n} M_n$ is unbiased with the mean squared error $\frac{\theta^2}{n(n+2)}$, and $2 \bar X_n$ is unbiased with the mean squared error $\frac{\theta^2}{3n}$.
2. In the serial number model, $(1 + \frac1n) M - 1$ and $2 \bar X - 1$ are unbiased estimators of $N$, with the variances
$$ \frac{(N - n)(N + 1)}{n(n + 2)} \qquad \text{and} \qquad \frac{(N - n)(N + 1)}{3n} . $$
:::

::: proof
1. The density of $M_n$ in @ex:pest-uniform-max-bias gives $E_\theta M_n^2 = \frac{n}{n+2} \theta^2$, so
$$ \operatorname{Var}_\theta \Big( \frac{n+1}{n} M_n \Big) = \frac{(n+1)^2}{n^2} \cdot \frac{n \theta^2}{n+2} - \theta^2 = \frac{(n+1)^2 - n(n+2)}{n(n+2)} \, \theta^2 = \frac{\theta^2}{n(n+2)} . $$
The uniform law on $(0, \theta)$ has the mean $\frac\theta2$ and the variance $\frac{\theta^2}{12}$ (@prop:cl-uniform-facts), so $2\bar X_n$ has the mean $\theta$ and the variance $\frac{4}{n} \cdot \frac{\theta^2}{12} = \frac{\theta^2}{3n}$.

2. The event $\{M = m\}$ means that $m$ is drawn and the other $n - 1$ numbers come from $1, \dots, m - 1$, so $P_N(M = m) = \binom{m-1}{n-1} / \binom{N}{n}$ for $n \le m \le N$. Since $m \binom{m-1}{n-1} = n \binom{m}{n}$, and the sum of $\binom{m}{n}$ over $m = n, \dots, N$ is $\binom{N+1}{n+1}$ by the hockey stick rule of Pascal's triangle,
$$ E_N M = \frac{n}{\binom Nn} \sum_{m=n}^N \binom mn = \frac{n \binom{N+1}{n+1}}{\binom Nn} = \frac{n(N+1)}{n+1} . $$
So $(1 + \frac1n) M - 1 = \frac{n+1}{n} M - 1$ has the mean $N$. In the same way $m(m+1)\binom{m-1}{n-1} = n(n+1)\binom{m+1}{n+1}$ gives $E_N M(M+1) = \frac{n(N+1)(N+2)}{n+2}$, and the variance follows after some algebra (@exr:pest-uniform-multiple). For the mean, each number is uniform on $1, \dots, N$, with the mean $\frac{N+1}{2}$ and the variance $\frac{N^2 - 1}{12}$. The draws are not independent, but each pair has the same covariance $c$. If we drew all $N$ numbers, their sum would be the constant $\frac{N(N+1)}{2}$, so $0 = N \frac{N^2 - 1}{12} + N(N - 1)c$ and $c = -\frac{N+1}{12}$. For $n$ draws, @thm:variance-of-sum then gives $\operatorname{Var}(n \bar X) = n \frac{N^2 - 1}{12} + n(n - 1)c = \frac{n(N + 1)(N - n)}{12}$, as in the hypergeometric law (@prop:dl-hypergeometric-mean-variance). So $\operatorname{Var}(2\bar X) = \frac{4}{n^2} \cdot \frac{n(N + 1)(N - n)}{12} = \frac{(N - n)(N + 1)}{3n}$.
:::

Both estimators are unbiased, but for $n \ge 2$ the one from the maximum has the smaller variance, because $n(n + 2) > 3n$. With $N = 100$ and $n = 5$, the variances are $274.1$ and $639.7$: standard errors of about 17 and 25 machines. @fig:pest-serial-numbers shows the two exact sampling laws. The estimator from the maximum is never larger than $\frac65 \cdot 100 - 1 = 119$, and most of its mass is near 100. Sara's estimate from the maximum, 103.4, is the better one.

::: figure fig:pest-serial-numbers {fig=p2-pest-serial-numbers width=1}
The exact sampling laws of two unbiased estimators of $N = 100$ from $n = 5$ serial numbers, as histograms with the bin width 10. The estimator $\frac65 M - 1$ (colour) has a sharp edge at 119 and the standard error 16.6. The estimator $2\bar X - 1$ (grey) is wider, with the standard error 25.3.
:::

## Measuring an estimator by simulation

For most estimators the sampling law has no formula. Then we simulate. We draw many samples from $P_\theta$ for a fixed $\theta$, compute the estimate on each, and compare the estimates with $g(\theta)$. The law of large numbers (@thm:strong-law) makes the averages converge to the bias and the mean squared error.

::: algorithm alg:pest-mse (Monte Carlo bias and mean squared error)
Input: a sampler of $P_\theta$, an estimator $t$, the sample size $n$, the number of repetitions $R$ and the true value $g(\theta)$. Output: estimates of the bias and of the mean squared error, with their standard errors.

1. For $k = 1, \dots, R$, draw a sample $x^{(k)}$ of size $n$ from $P_\theta$, and set $e_k = t(x^{(k)})$ and $q_k = (e_k - g(\theta))^2$.
2. Compute the mean $\bar e$ and the sample variance $v_e$ of $e_1, \dots, e_R$, and the mean $\bar q$ and the sample variance $v_q$ of $q_1, \dots, q_R$.
3. Return the bias $\bar e - g(\theta)$ with the standard error $\sqrt{v_e / R}$, and the mean squared error $\bar q$ with the standard error $\sqrt{v_q / R}$.
:::

The package `examples/P2/estimate` does this in Go. A sampler and an estimator are functions, and `MonteCarlo` returns the summary.

```go file=examples/P2/estimate/estimate.go region=mse
e := make([]float64, reps)  // the estimates
sq := make([]float64, reps) // the squared errors
for k := range reps {
    e[k] = est(sample(rng, n))
    sq[k] = (e[k] - theta) * (e[k] - theta)
}
m, v := MeanVar(e)
mse, vsq := MeanVar(sq)
r := float64(reps)
return Result{Mean: m, Bias: m - theta, BiasSE: math.Sqrt(v / r), Var: v,
    MSE: mse, MSESE: math.Sqrt(vsq / r)}
```

The standard errors come from the central limit theorem (@thm:clt) applied to the $R$ independent estimates. With $R = 200000$ normal samples of size 5 with $\sigma^2 = 4$, the program gives the mean squared error $7.88 \pm 0.04$ for $S_5^2$ and $5.70 \pm 0.02$ for $\hat\sigma_5^2$, where $\pm$ marks one standard error. The exact values are 8 and 5.76. Both results are low by about 3 standard errors, and they move together because both runs use the same samples. For the serial number estimators `SerialMax` and `SerialMean` with $N = 100$ and $n = 5$, the simulation gives the variances 274.7 and 643.4, near the exact 274.1 and 639.7. The tests of the package also check both estimators exactly, by an average over all $\binom{12}{3} = 220$ samples of 3 numbers out of 12.

::: check chk:pest-estimators
1. Let $X_1, X_2$ be a sample with the mean $\mu$. Is $\frac{X_1 + 3X_2}{4}$ unbiased for $\mu$? Which has the smaller variance, it or $\bar X_2$?
2. An estimator has the bias 0.2 and the standard error 0.3. Find its mean squared error.
3. Sara sees the serial numbers 23, 9, 41. Compute both unbiased estimates of $N$.
:::
