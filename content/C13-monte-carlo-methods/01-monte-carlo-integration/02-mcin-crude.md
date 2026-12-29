---
title: The crude estimator
---

In @sec:mcin-opening the target was an area or an integral over a cube. Every such problem has the same form: a mean of a function under a law that we can sample.

::: definition def:mcin-integration-problem (Integration problem and crude estimator) {lean="none: the integral is MeasureTheory.integral; Mathlib has no name for the estimator"}
Let $\pi$ be a probability measure on a measurable space $(E, \mathcal{E})$, and let $f \colon E \to \mathbb{R}$ be measurable with $\pi(\lvert f \rvert) < \infty$. The integration problem asks for

$$ \theta = \pi(f) = \int_E f \, d\pi . $$

Let $X_1, X_2, \dots$ be independent with the law $\pi$. The *crude estimator* from $n$ samples is $\hat{\theta}_n = \frac{1}{n} \sum_{i=1}^{n} f(X_i)$. When $\pi(f^2) < \infty$ we write $\sigma^2 = \operatorname{Var}_\pi f = \pi(f^2) - \theta^2$.
:::

This is the [[monte-carlo-estimator|Monte Carlo estimator]] of P1 (@def:monte-carlo-estimator), with $h = f$ and $X \sim \pi$. P1 asks for $\pi(f^2) < \infty$ from the start; here we ask only for $\pi(\lvert f \rvert) < \infty$, and we add the second moment when a statement needs it. An integral $\int_A g(x) \, dx$ over a set $A$ of finite volume $\lvert A \rvert$ has this form with $\pi$ uniform on $A$ and $f = \lvert A \rvert g$. In @sec:mcin-opening, $A$ was the unit square and $f$ the indicator of the quarter disc.

P1 proved the main facts for $f \in L^2(\pi)$ (@thm:monte-carlo-error): the estimator is unbiased, its variance is $\sigma^2/n$, and the error over $\sigma/\sqrt{n}$ tends to a normal law. The next result says that the first moment is enough for convergence.

::: proposition prop:mcin-consistency (Consistency and variance of the crude estimator) {lean="none: part 1 is ProbabilityTheory.strong_law_ae and part 2 is ProbabilityTheory.IndepFun.variance_sum; the statement for the estimator is not in Mathlib"}
Let $\theta = \pi(f)$ and $\hat{\theta}_n$ be as in @def:mcin-integration-problem.

1. If $\pi(\lvert f \rvert) < \infty$, then $\hat{\theta}_n \to \theta$ almost surely.
2. If $\pi(f^2) < \infty$, then $\mathbb{E} \hat{\theta}_n = \theta$ and $\mathbb{E} (\hat{\theta}_n - \theta)^2 = \operatorname{Var} \hat{\theta}_n = \sigma^2/n$.
:::

::: proof
Put $Y_i = f(X_i)$. The $Y_i$ are independent, because each is a measurable function of one $X_i$. They have the same law, the image of $\pi$ under $f$. By the formula for the mean of an image measure, $\mathbb{E} \lvert Y_1 \rvert = \pi(\lvert f \rvert)$ and $\mathbb{E} Y_1 = \pi(f) = \theta$.

1. The $Y_i$ are independent, have one law, and $\mathbb{E} \lvert Y_1 \rvert < \infty$. By the [[kolmogorov-strong-law|strong law of large numbers]] in the form of @prop:slaw-iid-truncation (or @thm:strong-law of P1), $\frac{1}{n} \sum_{i \le n} Y_i \to \mathbb{E} Y_1 = \theta$ almost surely.
2. Now $\mathbb{E} Y_1^2 = \pi(f^2) < \infty$, so $\operatorname{Var} Y_1 = \pi(f^2) - \theta^2 = \sigma^2$. By linearity $\mathbb{E} \hat{\theta}_n = \theta$, so the mean square error equals the variance. The variance of a sum of independent variables is the sum of the variances (@thm:variance-of-sum), so $\operatorname{Var} \sum_{i \le n} Y_i = n \sigma^2$ and $\operatorname{Var} \hat{\theta}_n = n\sigma^2/n^2 = \sigma^2/n$.
:::

The root mean square error is $\sigma/\sqrt{n}$, the [[standard-error|standard error]] of the estimate. The dimension of $E$ enters only through $\sigma$. This is the first answer to the question of @sec:mcin-opening. For the integrand @eq:mcin-exp-product, $\sigma_d^2 = (\pi(f_1^2))^d - 1$ with the one-variable factor $f_1(t) = e^t/(e - 1)$, because the factors are independent under the uniform law. This gives $\sigma_d^2 = 1.081977^d - 1$, the constant of the table in @sec:mcin-opening.

## A mean without a variance

Part 1 asks for less than part 2, and the gap matters. Let $\pi$ be uniform on $(0, 1]$ and $f(x) = x^{-3/4}$. Then

$$ \pi(f) = \int_0^1 x^{-3/4} \, dx = 4 , \qquad \pi(f^2) = \int_0^1 x^{-3/2} \, dx = \infty . $$

So $\hat{\theta}_n \to 4$ almost surely, but $\sigma^2 = \infty$, and @thm:monte-carlo-error says nothing. How fast is the convergence? The program ran 200 independent copies for each $n$, with the seeds $(34, r)$ for $r = 0, \dots, 199$, and took the median of $\lvert \hat{\theta}_n - 4 \rvert$.

| $n$ | $10^2$ | $10^3$ | $10^4$ | $10^5$ |
| --- | --- | --- | --- | --- |
| median of $\lvert \hat{\theta}_n - 4 \rvert$ | $0.89$ | $0.52$ | $0.27$ | $0.17$ |
| $n^{1/4}$ times the median | $2.8$ | $2.9$ | $2.7$ | $3.1$ |

The error falls like $n^{-1/4}$, not like $n^{-1/2}$. Here is a heuristic reason. The smallest of $n$ uniform points is of order $1/n$, so the largest value of $f$ is of order $n^{3/4}$. This one value moves the mean by $n^{3/4}/n = n^{-1/4}$. A single rare point controls the error.

Worse, the usual interval fails. The interval $\hat{\theta}_n \pm 1.96 s_n/\sqrt{n}$ uses the sample variance $s_n^2$ of @def:monte-carlo-estimator. In 10000 runs with the seeds $(36, r)$ it covered the value 4 in a fraction $0.49$, $0.59$, $0.62$ and $0.65$ of the runs for $n = 10$, $10^2$, $10^3$ and $10^4$. These are far from $0.95$. In almost all misses the whole interval lay below 4. Most samples miss the rare large values, so both $\hat{\theta}_n$ and $s_n$ come out too small.

One run shows the warning sign. With the seed $(35, 0)$ the program found $s_n = 6.4$, $21.6$ and $159.1$ for $n = 10^2$, $10^4$ and $10^6$. A sample standard deviation that keeps growing with $n$ suggests that $\sigma = \infty$.

::: pitfall pit:mcin-infinite-variance (A finite mean is not enough for an interval)
The estimator converges whenever $\pi(\lvert f \rvert) < \infty$, but an interval needs $\pi(f^2) < \infty$. A program cannot check this from a sample. Check it by analysis before you trust an interval, for example by bounding $f$ near its singular points.
:::

::: check chk:mcin-crude

1. Write $\int_0^2 \sin^2(x^3) \, dx$ as $\pi(f)$ with $\pi$ uniform on $[0, 2]$. What is $f$?
2. For which $a > 0$ does the crude estimator of $\int_0^1 x^{-a} \, dx$ converge almost surely? For which $a$ is its variance finite?
3. If $\sigma = 2$, how many samples give a root mean square error of $0.01$?
:::
