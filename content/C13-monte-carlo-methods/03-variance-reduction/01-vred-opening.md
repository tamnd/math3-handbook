---
title: Four estimators of one integral
---

Chapter 1 showed that the error of Monte Carlo is $\sigma/\sqrt{n}$, and that no linear random rule beats the rate $n^{-1/2}$ on all functions of variance 1. The rate is fixed, but the constant $\sigma$ is not. This chapter makes $\sigma$ smaller with the same budget of function values. We start with one integral and four ways to estimate it.

## One integral, four estimators

As in the rest of the volume, $\pi$ is the target law. In this chapter it is the uniform law on $[0, 1]$ or on the cube $[0, 1]^d$, and $\theta = \pi(f)$ is the integral that we want. Let $U, U_1, U_2, \dots$ be independent and uniform on $[0, 1]$, and take

$$ \theta = \int_0^1 e^x \, dx = e - 1 = 1.718282 , \qquad \sigma^2 = \operatorname{Var} e^U = \frac{e^2 - 1}{2} - (e - 1)^2 = 0.242036 . $$

Each estimator below is unbiased. We give its variance by an exact formula, and the program in examples/C13/varred checks each formula by simulation.

1. *Crude.* The [[monte-carlo-estimator|Monte Carlo estimator]] $\frac{1}{4} \sum_{i=1}^{4} e^{U_i}$ uses four values of $f$. Its [[variance|variance]] is $\sigma^2/4 = 0.060509$.
2. *Antithetic pair.* The estimator $A = \frac{1}{2}(e^U + e^{1 - U})$ uses two values of $f$. Since $e^U e^{1 - U} = e$, the [[covariance|covariance]] of the two terms is $e - (e - 1)^2 = -0.234211$. So $\operatorname{Var} A = \frac{1}{2}(\sigma^2 - 0.234211) = 0.003912$.
3. *Control.* The estimator $C = e^U - \beta (U - \frac{1}{2})$ uses one value of $f$ and the value $U$, whose mean $\frac{1}{2}$ we know. Its variance is $\sigma^2 - 2\beta c + \beta^2/12$ with $c = \operatorname{Cov}(e^U, U) = (3 - e)/2 = 0.140859$. The best $\beta$ is $12c = 1.690309$, and then $\operatorname{Var} C = \sigma^2 - 12c^2 = 0.003940$.
4. *Four strata.* The estimator $S = \frac{1}{4} \sum_{k=1}^{4} e^{(k - 1 + U_k)/4}$ puts one point in each quarter of $[0, 1]$. It uses four values of $f$. The terms are independent, so $\operatorname{Var} S = \frac{1}{16} \sum_k \sigma_k^2 = 0.004134$, where $\sigma_k^2$ is the variance of $e^X$ for $X$ uniform on the $k$-th quarter.

For $X$ uniform on $[a, b]$ with $w = b - a$, the variance of $e^X$ is $(e^{2b} - e^{2a})/(2w) - ((e^b - e^a)/w)^2$. This gives the four $\sigma_k^2$. The table compares the estimators at the same cost of four values of $f$. The control costs a little more, because it also computes $U - \frac{1}{2}$, but this is cheap against most $f$.

| estimator | values of $f$ in one estimate | variance of one estimate | variance with 4 values of $f$ | gain over crude |
| --- | --- | --- | --- | --- |
| crude | 1 | $0.242036$ | $0.060509$ | $1$ |
| antithetic pair | 2 | $0.003912$ | $0.001956$ | $30.9$ |
| control with the best $\beta$ | 1 | $0.003940$ | $0.000985$ | $61.4$ |
| one point in each of four strata | 4 | $0.004134$ | $0.004134$ | $14.6$ |

The gain is the ratio of the work-normalized variances of @def:mcin-work-normalized-variance, with the cost counted in values of $f$. By @prop:mcin-efficiency, a gain of 61.4 means that crude Monte Carlo needs about 61 times as many values of $f$ for the same error.

To check the formulas, the program ran each estimator with four values of $f$ $10^6$ times, with the seeds $(3, 1)$ to $(3, 4)$ of the PCG generator of Go. The sample variances of the $10^6$ estimates were $0.06038 \pm 0.00008$, $0.0019565 \pm 0.0000025$, $0.0009837 \pm 0.0000013$ and $0.0041345 \pm 0.0000053$. Here and below, $\pm$ gives one standard error. All four agree with the table within two standard errors. @fig:vred-opening shows 300 estimates of each kind.

::: figure fig:vred-opening {fig=c13-vred-opening width=0.95}
Three hundred estimates of $\int_0^1 e^x \, dx$ for each of the four methods, each estimate with four values of $f$. The dashed line is $e - 1$. The rows from the top are crude Monte Carlo, two antithetic pairs, four points with the control $x$, and one point in each of four strata. The points come from NumPy's generator with the seed $3100$ plus the row number, and the vertical jitter has no meaning.
:::

## What made them work

Each method used one fact about $e^x$.

1. The antithetic pair works because $e^x$ is increasing. A large $e^U$ comes with a small $e^{1 - U}$, so the errors of the two terms cancel in part. @sec:vred-antithetic proves that this holds for every function that is increasing in each coordinate.
2. The control works because $e^x$ is close to a line on $[0, 1]$. The squared correlation of $e^U$ and $U$ is $12c^2/\sigma^2 = 0.98372$, and the control removes this share of the variance. @sec:vred-control finds the best $\beta$ from the sample.
3. Strata work because $e^x$ varies little inside a short interval. @sec:vred-stratified chooses the sizes of the strata, and @sec:vred-cube reaches the rate $n^{-1/2 - 1/d}$ of @sec:mcin-randomized.

The methods are not free. Each one fails on some functions, and each one needs a fact that we must know in advance: a monotone $f$, a control with a known mean, or a cheap way to sample inside a stratum. @sec:vred-compare compares them on harder integrands.

::: check chk:vred-opening

1. How many values of $f$ does the crude estimator need to reach the variance $0.000985$ of four points with the control?
2. Why is $\operatorname{Var} A = \frac{1}{2}(\sigma^2 + \operatorname{Cov}(e^U, e^{1 - U}))$? Which fact about $U$ and $1 - U$ does the formula use?
3. With $\beta = 1$ in place of $12c$, what is the variance of the control estimator $C$?
:::
