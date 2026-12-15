---
title: Monte Carlo estimates and their errors
---

A simulation usually ends with a number: a mean, a probability, an integral. Chapter 10 estimated such numbers by sample means, with an error bar from Hoeffding's inequality for bounded variables (@alg:monte-carlo). Chapter 11 gave a sharper error bar from the central limit theorem (@ex:clt-monte-carlo). This section puts the two together as the standard error of a Monte Carlo estimate, and then shows two ways to make the error smaller with the same number of samples.

## The estimator and its error

::: definition def:monte-carlo-estimator (Monte Carlo estimator)
Let $X_1, X_2, \dots$ be independent with the law of $X$, and let $h$ be a function with $\mathbb{E}[h(X)^2] < \infty$. The **Monte Carlo estimator** of $\theta = \mathbb{E}[h(X)]$ from $n$ samples is
$$ \hat\theta_n = \frac1n \sum_{k=1}^{n} h(X_k) . $$
With the sample variance $s_n^2 = \frac{1}{n - 1} \sum_{k=1}^{n} \big( h(X_k) - \hat\theta_n \big)^2$, the number $s_n / \sqrt n$ is the [standard error]{.idx} of the estimate.
:::

The estimator covers many cases. A probability $\mathbb{P}(X \in A)$ is the mean of $h = \mathbf{1}_A$. An integral $\int_0^1 h(u) \, du$ is $\mathbb{E}[h(U)]$ for a uniform $U$. Take a quantity that a simulation computes, such as the length of a queue after an hour. Its mean is $\mathbb{E}[h(U_1, U_2, \dots)]$, where $h$ runs the simulation on the uniform numbers that it draws.

::: theorem thm:monte-carlo-error (The error of a Monte Carlo estimate)
Let $\hat\theta_n$ be the Monte Carlo estimator of $\theta = \mathbb{E}[h(X)]$, and let $\sigma^2 = \operatorname{Var}(h(X))$. Then:

1. $\mathbb{E}[\hat\theta_n] = \theta$ and $\operatorname{Var}(\hat\theta_n) = \sigma^2 / n$.
2. $\hat\theta_n \to \theta$ almost surely as $n \to \infty$.
3. If $\sigma > 0$, then for each $z > 0$,
$$ \mathbb{P}\Big( |\hat\theta_n - \theta| \le z \frac{\sigma}{\sqrt n} \Big) \to 2\Phi(z) - 1 \quad \text{as } n \to \infty . $$
:::

::: proof
The variables $Y_k = h(X_k)$ are independent with the law of $h(X)$ (@prop:jd-functions-independent), with the mean $\theta$ and the variance $\sigma^2$. Part 1 is linearity of expectation and @thm:variance-of-sum for independent variables: $\operatorname{Var}(\hat\theta_n) = \frac{1}{n^2} \cdot n \sigma^2$. Part 2 is the strong law of large numbers (@thm:strong-law) for the $Y_k$. For part 3, the standardized sum $Z_n = \sqrt n (\hat\theta_n - \theta) / \sigma$ converges in distribution to $\mathcal N(0, 1)$ by @thm:clt. Since $\Phi$ is continuous, $\mathbb{P}(-z \le Z_n \le z) \to \Phi(z) - \Phi(-z) = 2\Phi(z) - 1$.
:::

In practice $\sigma$ is unknown, and the program uses $s_n$ in its place. The interval $\hat\theta_n \pm 1.96 \, s_n / \sqrt n$ then has the asymptotic level $0.95$, as @def:confidence-interval and the remark after it say. This is the error bar of a Monte Carlo estimate: report the estimate with its standard error, and the reader can form the interval.

Three facts follow from the theorem, and they rule the practice of simulation.

- The error falls like $1/\sqrt n$. One more correct digit needs 100 times as many samples.
- The constant is the standard deviation $\sigma$ of one sample. To halve the error, one can take four times the samples, or find a variable with the same mean and half the standard deviation.
- The rate does not depend on the dimension. A Riemann sum on a grid with $n$ points in $d$ dimensions has an error of the order $n^{-1/d}$ for a smooth function, and Monte Carlo keeps $n^{-1/2}$. In 1 dimension Monte Carlo loses to the trapezoidal rule. In 10 dimensions it wins.

The functions `MonteCarlo` and `estimate` of `examples/P1/sampling` compute the estimate and its standard error.

```go file=examples/P1/sampling/sampling.go region=monte-carlo
x := make([]float64, n)
for k := range x {
    x[k] = h(rng.Float64())
}
return estimate(x)
```

::: example ex:sim-mc-exp (A worked example: the mean of e^U)
Estimate $\theta = \mathbb{E}[e^U] = \int_0^1 e^u \, du = e - 1 \approx 1.718282$. The variance of one sample is
$$ \sigma^2 = \mathbb{E}[e^{2U}] - (e - 1)^2 = \frac{e^2 - 1}{2} - (e - 1)^2 \approx 0.242036 , $$
so $\sigma \approx 0.49197$. The test of the package gives:

| $n$ | estimate | standard error $s_n / \sqrt n$ | $\sigma / \sqrt n$ | error |
|---:|---:|---:|---:|---:|
| $10^2$ | $1.69760$ | $0.05101$ | $0.04920$ | $-0.02068$ |
| $10^3$ | $1.74727$ | $0.01541$ | $0.01556$ | $0.02899$ |
| $10^4$ | $1.70776$ | $0.00487$ | $0.00492$ | $-0.01053$ |
| $10^5$ | $1.71917$ | $0.00156$ | $0.00156$ | $0.00088$ |
| $10^6$ | $1.71887$ | $0.00049$ | $0.00049$ | $0.00058$ |

The standard error tracks $\sigma / \sqrt n$ closely, even for $n = 100$. The errors are of the size of the standard error, sometimes twice as large, as for $n = 10^3$ and $n = 10^4$: a normal variable is beyond $2$ standard deviations with the probability $0.046$. The test also forms 1000 independent intervals $\hat\theta_n \pm 1.96 \, s_n / \sqrt n$ with $n = 1000$, and 950 of them contain $e - 1$.
:::

@fig:monte-carlo-error shows the rate on logarithmic scales. The root mean square error of many independent estimates lies on a line of the slope $-\frac12$. The error of one long run wanders around the line. It dips far below it where the estimate crosses the true value, and nothing can be learned from such a dip.

::: figure fig:monte-carlo-error {fig=p1-monte-carlo-error width=0.9}
The error of the Monte Carlo estimate of $\mathbb{E}[e^U] = e - 1$ against the number $n$ of samples, on logarithmic scales. The dots are the root mean square errors of 200 independent estimates for each $n$, and the line is $\sigma / \sqrt n$, with $\sigma = 0.4920$ and the slope $-\frac12$. The grey path is the error of one run as $n$ grows.
:::

## How many samples

Before a long run, a short run gives an estimate of $\sigma$. To reach the half-width $\varepsilon$ of a 95 percent interval, solve $1.96 \, \sigma / \sqrt n = \varepsilon$:
$$ n = \Big( \frac{1.96 \, \sigma}{\varepsilon} \Big)^2 . $$
For a probability $p$, $\sigma^2 = p(1 - p)$, and the error is best measured relative to $p$. The relative half-width $\varepsilon / p$ needs
$$ n = \frac{1.96^2 (1 - p)}{p \, (\varepsilon / p)^2} \approx \frac{3.84}{p \, (\varepsilon/p)^2} $$
samples for a small $p$. For $p = 10^{-6}$ and a relative error of 10 percent this is $3.84 \cdot 10^8$ samples, and most of them show nothing. Rare events need the methods of the next part or of @exr:sim-importance.

## Antithetic variables

The constant $\sigma$ is the target of the methods of variance reduction. The first one uses the uniform numbers twice. If $U$ is uniform, so is $1 - U$ (@prop:cl-uniform-facts). So $h(U)$ and $h(1 - U)$ have the same mean $\theta$, and so does their average
$$ A = \frac{h(U) + h(1 - U)}{2} . $$
The two terms are dependent. When $h$ is increasing, a large $h(U)$ comes with a small $h(1 - U)$, and the errors cancel in part.

::: proposition prop:sim-antithetic (Antithetic pairs)
Let $U$ be uniform on $(0, 1)$, let $h$ be a function with $\mathbb{E}[h(U)^2] < \infty$, $\sigma^2 = \operatorname{Var}(h(U))$, and let $\rho$ be the correlation of $h(U)$ and $h(1 - U)$. Then
$$ \operatorname{Var}(A) = \frac{\sigma^2}{2} (1 + \rho) . $$
If $h$ is monotone, then $\rho \le 0$, so $\operatorname{Var}(A) \le \frac{\sigma^2}{2}$.
:::

::: proof
The variables $h(U)$ and $h(1 - U)$ have the same law, so the same variance $\sigma^2$. By @thm:variance-of-sum,
$$ \operatorname{Var}(A) = \frac14 \big( \sigma^2 + \sigma^2 + 2 \rho \sigma^2 \big) = \frac{\sigma^2}{2} (1 + \rho) . $$
Let $h$ be increasing; the decreasing case is the same with $-h$. For all $u$ and $v$ in $(0, 1)$, the numbers $h(u) - h(v)$ and $h(1 - u) - h(1 - v)$ have opposite signs or are 0, because $u \ge v$ gives $1 - u \le 1 - v$. So
$$ \big( h(u) - h(v) \big) \big( h(1 - u) - h(1 - v) \big) \le 0 . $$
Put $u = U$ and $v = V$ with $V$ an independent copy of $U$, and take expectations. Expand the product. The pairs $(U, 1 - U)$ and $(V, 1 - V)$ have the same law and are independent, so the four terms give
$$ 2 \, \mathbb{E}[h(U) h(1 - U)] - 2 \, \mathbb{E}[h(U)] \, \mathbb{E}[h(1 - V)] = 2 \operatorname{Cov}\big(h(U), h(1 - U)\big) \le 0 . $$
So $\rho \le 0$.
:::

A pair costs two evaluations of $h$. The fair comparison is with the mean of two independent samples, of the variance $\frac{\sigma^2}{2}$. So antithetic pairs reduce the variance by the factor $1 + \rho$, and they help exactly when $\rho < 0$. For a function $h$ that is far from monotone the method can lose: for $h(u) = (u - \frac12)^2$, $h(1 - u) = h(u)$, and $\rho = 1$.

```go file=examples/P1/sampling/sampling.go region=antithetic
x := make([]float64, n/2)
for k := range x {
    u := rng.Float64()
    x[k] = (h(u) + h(1-u)) / 2
}
e := estimate(x)
e.N = 2 * len(x)
return e
```

For $h(u) = e^u$, the product is $h(U) h(1 - U) = e$, a constant. So
$$ \operatorname{Cov}\big(e^U, e^{1-U}\big) = e - (e - 1)^2 \approx -0.234211 , \qquad \rho \approx \frac{-0.234211}{0.242036} \approx -0.968 . $$
The variance of a pair is $\frac{0.242036}{2} \cdot 0.0323 \approx 0.00391$, against $0.121018$ for two independent samples: a factor of about 31. With $10^5$ evaluations of $h$, the test of the package finds the standard error $0.000279$ with antithetic pairs, against $0.001557$ for plain Monte Carlo, a ratio of variances of $31.1$. @fig:antithetic shows the pairs and the two kinds of estimates.

::: figure fig:antithetic {fig=p1-antithetic width=1}
Antithetic pairs for $\mathbb{E}[e^U] = e - 1$. (a) 300 pairs $(e^U, e^{1-U})$. They lie on the curve $y = e / x$, with the correlation $-0.968$. (b) The histograms of 2000 estimates, each from 100 uniform numbers: plain means of 100 values (wide, the standard deviation $0.049$), and means of 50 antithetic pairs (narrow, $0.0088$). Both are centred at $e - 1$ (dashed).
:::

## Control variates

The second method uses a variable whose mean is known. Let $c(X)$ be such a variable, with the known mean $\mu_c = \mathbb{E}[c(X)]$. For each number $b$,
$$ h(X) - b \big( c(X) - \mu_c \big) $$
has the mean $\theta$. By @prop:jd-covariance-rules its variance is
$$ v(b) = \sigma^2 - 2b \operatorname{Cov}(h, c) + b^2 \operatorname{Var}(c) , $$
where $h$ and $c$ stand for $h(X)$ and $c(X)$. This quadratic in $b$ is smallest at
$$ b^* = \frac{\operatorname{Cov}(h, c)}{\operatorname{Var}(c)} , \qquad v(b^*) = \sigma^2 \big( 1 - \rho_{hc}^2 \big) , $$ {#eq:sim-control}
where $\rho_{hc}$ is the correlation of $h(X)$ and $c(X)$ (@exr:sim-control-optimal). A control variate that is strongly correlated with $h$, in either direction, removes most of the variance. The program does not know $b^*$, and it estimates it by the sample covariance and the sample variance. The function `Control` of the package does so.

For $h(u) = e^u$ take $c(u) = u$, with $\mu_c = \frac12$ and $\operatorname{Var}(c) = \frac1{12}$. Then $\operatorname{Cov}(e^U, U) = \mathbb{E}[U e^U] - \frac{e - 1}{2} = 1 - \frac{e-1}{2} \approx 0.140859$, so $b^* \approx 1.690$ and $\rho_{hc}^2 \approx 0.9837$. The variance falls by the factor $1 / (1 - 0.9837) \approx 61$. The test finds the standard error $0.000198$ and the ratio $61.7$, with $b$ estimated from the same $10^5$ samples.

The control variate is the first term of a better idea: $e^u \approx 1 + u$ near 0, and the method subtracts a part of $h$ that can be integrated exactly. More terms, such as $c(u) = u^2$ in addition, need a regression on several controls, and the factor grows.

::: pitfall pit:sim-dependent-error (A standard error from dependent samples)
The standard error $s_n / \sqrt n$ assumes independent samples. The two values of an antithetic pair are dependent, so the program must compute the standard error from the $n/2$ pair means, not from the $n$ values, as the function `Antithetic` does. The same holds for the states of a Markov chain in @sec:sim-metropolis, where the error can be many times larger than $s_n / \sqrt n$.
:::

::: check chk:sim-monte-carlo
1. A run of $10^4$ samples gives $\hat\theta = 3.2$ and $s = 2$. Give a 95 percent interval. How many samples give a half-width of $0.01$?
2. Estimate $\int_0^1 \sqrt{u} \, du$ by antithetic pairs. Is the variance smaller than with independent samples? Why?
3. For $h(u) = e^u$ the control $c(u) = u$ removes 98 percent of the variance. What fraction does the control $c(u) = 1 - u$ remove?
:::
