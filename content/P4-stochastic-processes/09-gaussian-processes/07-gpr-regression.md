---
title: Conditioning and regression
---

Let $X = (X_t)_{t \in T}$ be a Gaussian process with the mean $m$ and the covariance function $K$. We observe it at the times $t_1, \ldots, t_n \in T$ with noise:
$$ Y_i = X_{t_i} + \varepsilon_i , \qquad i = 1, \ldots, n , $$ {#eq:gpr-observations}
where the $\varepsilon_i$ are independent, normal with the mean $0$ and the variance $\sigma^2 \ge 0$, and independent of $X$. Write $Y = (Y_1, \ldots, Y_n)$, $m_n = (m(t_i))_i$, $k(s) = (K(s, t_i))_i$ and
$$ A = \big( K(t_i, t_j) \big)_{i, j} + \sigma^2 I . $$

::: theorem thm:gpr-posterior (Gaussian process given noisy values) {lean="none: the conditional law and the formula for the Gaussian density are long and are not in Lean yet"}
Let $A$ be invertible. This holds if $\sigma^2 > 0$. For $y \in \mathbb{R}^n$ and $s, t \in T$ let
$$ \hat m_y(s) = m(s) + \langle k(s), A^{-1} (y - m_n) \rangle , \qquad \hat K(s, t) = K(s, t) - \langle k(s), A^{-1} k(t) \rangle . $$ {#eq:gpr-posterior}

1. $X_s = \hat m_Y(s) + R_s$ for all $s$, where $R$ is a centered Gaussian process with the covariance $\hat K$, independent of $Y$.
2. The laws of the paths $\hat m_y + R$ are a regular conditional law of $X$ given $Y = y$. So given $Y = y$, the process is Gaussian with the mean $\hat m_y$ and the covariance $\hat K$.
3. $Y$ has a density on $\mathbb{R}^n$, and its logarithm at $y$ is
$$ -\tfrac12 \langle y - m_n, A^{-1} (y - m_n) \rangle - \tfrac12 \ln \det A - \tfrac{n}{2} \ln(2\pi) . $$ {#eq:gpr-marginal}
:::

::: proof
If $\sigma^2 > 0$, then $\langle a, Aa \rangle \ge \sigma^2 |a|^2 > 0$ for $a \ne 0$, by @eq:gpr-psd. So $A$ is invertible.

1. Let $R_s = X_s - \hat m_Y(s)$. Finitely many of the $R_s$ together with $Y$ are an affine image of a vector with the coordinates $X_{s_i}$, $X_{t_j}$, $\varepsilon_j$. That vector is Gaussian, because $X$ and the noise are independent. So the $R_s$ and $Y$ are jointly Gaussian, and $\mathbb{E}[R_s] = 0$. The covariance matrix of $Y$ is $A$, and $\operatorname{Cov}(X_s, Y_j) = K(s, t_j)$. Hence the row of the covariances of $R_s$ with $Y$ is $k(s)^{\mathsf T} - k(s)^{\mathsf T} A^{-1} A = 0$. By @prop:lind-uncorrelated-independent and @thm:indep-pi-system, $R$ is independent of $Y$. Since $\hat m_Y(t)$ is an affine function of $Y$,
$$ \operatorname{Cov}(R_s, R_t) = \operatorname{Cov}(R_s, X_t) = K(s, t) - \langle k(s), A^{-1} k(t) \rangle . $$

2. The map $(x, y) \mapsto \hat m_y + x$ is measurable from $\mathbb{R}^T \times \mathbb{R}^n$ to $\mathbb{R}^T$. The claim follows from part 1 by Fubini's theorem, as in the proof of @prop:gpr-bridge.

3. $A$ is symmetric and positive definite, so $A = LL^{\mathsf T}$ with an invertible $L$ (@thm:cholesky). Then $Y$ has the law of $m_n + LZ$ with a standard normal vector $Z$. The substitution $y = m_n + Lz$ with the determinant $\det L = \sqrt{\det A}$ gives the density.
:::

For one time $s$ this is @prop:cexp-gaussian. Predictions with $\hat m_y$ and $\hat K$ are called **Gaussian process regression**. Three remarks:

- $\hat K$ does not depend on the values $y$. The band is known before the data come, if $K$ and $\sigma^2$ are.
- For $\sigma^2 = 0$ we have $\hat m_y(t_i) = y_i$ and $\hat K(t_i, t_i) = 0$: the prediction passes through the data.
- A new noisy value $X_s + \varepsilon$ with an independent $\varepsilon$ of the variance $\sigma^2$ has the variance $\hat K(s, s) + \sigma^2$ given the data. A band for future measurements must use this number.

::: algorithm alg:gpr-posterior (Mean and variance given noisy values)
One Cholesky factorization of $A$ costs about $n^3/6$ multiplications. Then each mean costs $n$ and each variance about $n^2/2$. The code is for $m = 0$.

```go file=examples/P4/gaussproc/gaussproc.go region=posterior
// At returns the mean and the variance of X_s given the values y at the times
// p.t. Here p.L is the Cholesky factor of A, and p.alpha solves A alpha = y.
func (p *Posterior) At(s float64) (mean, variance float64) {
    c := make([]float64, len(p.t))
    for i, u := range p.t {
        c[i] = p.k(s, u)
        mean += c[i] * p.alpha[i]
    }
    variance = p.k(s, s)
    for _, w := range forward(p.L, c) {
        variance -= w * w
    }
    return mean, variance
}
```
:::

::: lean alg:gpr-posterior
:::

::: example ex:gpr-toy (Five observations)
Take $m = 0$, $K(s, t) = e^{-(s - t)^2/2}$ and $\sigma = 0.1$. The invented data are the values $0.6$, $1.1$, $0.2$, $-0.7$, $-0.5$ at the times $0.5$, $1.2$, $2.5$, $3.2$, $4$ (@fig:gpr-posterior). At the data point $1.2$ the mean is $1.09$ and the standard deviation $0.10$. Between two points, at $1.85$, they are $1.00$ and $0.17$. At the time $6$, far from the data, they are $0.08$ and $0.98$, almost the values $0$ and $1$ of the process without data.
:::

::: figure fig:gpr-posterior {fig=p4-gpr-posterior width=1.0}
The mean $\hat m_y$ of @ex:gpr-toy (solid) with the band of $1.96$ standard deviations $\sqrt{\hat K(s, s)}$, the five data points, and three simulated paths of the conditional law (thin), from numpy seed $3$. The band is narrow near the data and opens where there are none.
:::

## Choosing the covariance

The covariance has parameters $\theta$, such as a variance and a length. The usual choice maximizes the logarithm of the density, @eq:gpr-marginal with $A = A_\theta$, at the data $y$. We call it the log likelihood of $\theta$. The first term rewards a covariance that explains the data. The term $-\frac12 \ln \det A$ punishes one that could explain anything. In @ex:gpr-toy the log likelihood is $-4.23$ for the length $1$, $-5.78$ for $0.1$ and $-34.54$ for $10$.

::: algorithm alg:gpr-fit (Fit the parameters by the likelihood)
The log likelihood can have several local maxima, so the function searches from many starts. `Minimize` is a quasi-Newton descent for $-l$, where $l$ is the log likelihood. The best maximum found need not be the global one.

```go file=examples/P4/gaussproc/gaussproc.go region=fit
    for r := 0; r < restarts; r++ { // the first start is the given one
        u := make([]float64, len(start))
        for i := range u {
            u[i] = math.Log(start[i])
            if r > 0 {
                u[i] += 2*rng.Float64() - 1
            }
        }
        if u, v := Minimize(f, u); v < best { // f(u) = -l(exp u)
            best, bestU = v, u
        }
    }
```
:::

::: lean alg:gpr-fit
:::

## The record of Mauna Loa

We use the $694$ months to December 2015, with their mean $351.23$ ppm subtracted, and hold out the $120$ months from 2016 to 2025. The covariance is that of Carl Rasmussen and Christopher Williams [@rasmussenwilliams2006, Section 5.4.3]. For the difference $d$ of two times in years it is
$$ \theta_1^2 e^{-\frac{d^2}{2 \theta_2^2}} + \theta_3^2 \exp\Big( -\frac{d^2}{2 \theta_4^2} - \frac{2 \sin^2(\pi d)}{\theta_5^2} \Big) + \theta_6^2 \Big( 1 + \frac{d^2}{2 \theta_8 \theta_7^2} \Big)^{-\theta_8} + \theta_9^2 e^{-\frac{d^2}{2 \theta_{10}^2}} , $$ {#eq:gpr-mauna-loa}
with independent noise of the variance $\theta_{11}^2$. The terms stand for the slow trend, the season, irregularities over a few years, and errors that last some weeks. The first two and the last are covariance functions by @prop:gpr-closure and @ex:gpr-four-covariances. We fix $\theta_8 = 1$. Then the third is $\theta_6^2$ times the characteristic function of a Laplace law (@ex:chf-laplace-cauchy), so @thm:gpr-spectral applies. With $\theta_8$ free the log likelihood rises slowly, by about $2$, while $\theta_8$ runs to $0$.

`Fit` with $30$ starts from seed $1$ ends at three different local maxima. The log likelihood is $-162.09$ at the best of them, reached from $5$ starts, $-162.27$ at the second, reached from $23$, and $-180.17$ at the third. The first two differ mainly in the trend.

| | best maximum | second maximum |
| --- | --- | --- |
| trend, size $\theta_1$ and length $\theta_2$ | $195$ ppm, $127$ years | $60$ ppm, $36$ years |
| season, size $\theta_3$ and length $\theta_4$ | $2.8$ ppm, $146$ years | $2.8$ ppm, $144$ years |
| noise $\theta_{11}$ | $0.20$ ppm | $0.20$ ppm |
| 2016 to 2025 from 2015: mean error | $2.30$ ppm | $0.98$ ppm |
| months inside the band of $95$ percent | $50$ of $120$ | $117$ of $120$ |
| December 2025: error, half width of the band | $3.98$, $3.01$ ppm | $1.86$, $5.72$ ppm |
| one month ahead: mean absolute error | $0.29$ ppm | $0.28$ ppm |

An error is the measured value minus the prediction, and the bands are for noisy values. The rule was to take the best likelihood. So our forecast made at the end of 2015 is the first column, and it fails (@fig:gpr-mauna-loa). Its mean error is above the $2.03$ ppm of the formula of Section 9.1.

::: figure fig:gpr-mauna-loa {fig=p4-gpr-mauna-loa width=1.0 panels=2}
The prediction for 2016 to 2025 from the months to December 2015 with its band of $95$ percent, and the held-out months (dots). (a) At the best maximum the measured values leave the band at the top. (b) At the second maximum the band is wider and holds $117$ of the $120$ months.
:::

Why do two parameter sets that explain the past equally well disagree about the future? In the first the trend has the length $127$ years. It is nearly fixed over ten years, so the band stays narrow. In the second it can bend within some decades. The $58$ years of data contain less than two such lengths, and a difference of $0.18$ in the log likelihood is no evidence for either.

The band treats the parameters and the subtracted mean as known, so it is too narrow for an honest doubt. Nor do the $120$ months give $120$ independent tests. The errors of one forecast share the error of one trend, so the count $117$ of $120$ is close to one lucky trial.

The prediction for the next month is a better test. With the parameters of 2015 we condition, for each held-out month, on all months before it. The half width of the band is $0.58$ ppm, and both columns do nearly the same: $107$ and $109$ of $120$ months are inside, where $114$ would be expected. For ten years the answer depends on what one believes about the trend.

::: check chk:gpr-regression
1. Two observations at the same time $t_1 = t_2$ and $\sigma^2 = 0$. What goes wrong, and what does it mean?
2. In @ex:gpr-toy, what does the prediction do at the time $100$?
3. Why does the variance of a prediction not show that a value $y_i$ is an outlier?
:::
