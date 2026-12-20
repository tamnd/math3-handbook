---
title: Missing values by EM
---

In a table with holes, the missing entries are the latent variables. @sec:dmx-missing filled the 6 missing horsepowers of Auto MPG with the mean and with a regression line. This section fills them by EM.

## The model

Let $(x_i, y_i)$, $i = 1, \dots, n$, be independent pairs from a bivariate normal law with the means $\mu_x, \mu_y$ and the covariance matrix with entries $\sigma_{xx}, \sigma_{xy}, \sigma_{yy}$. Every $x_i$ is observed. The value $y_i$ is observed for $i$ in a set $O$ and missing for $i$ in the set $\mathcal{M}$ of the other $m$ indices, with $1 \le m < n$. The values are missing at random given $x$, as in @def:dmx-missing-mechanisms. Then we may maximize the likelihood of the observed values as if the pattern of holes were fixed [@rubin1976].

The [[bivariate-normal-distribution|bivariate normal law]] gives a line for $y$ given $x$. With
$$ \beta = \frac{\sigma_{xy}}{\sigma_{xx}} , \qquad \tau^2 = \sigma_{yy} - \beta^2 \sigma_{xx} , $$ {#eq:gmm-cond}
the conditional law of $y_i$ given $x_i$ is normal with the mean $\mu_y + \beta (x_i - \mu_x)$ and the variance $\tau^2$.

## The two steps

The complete-data log-likelihood is linear in the five sums of $x_i$, $y_i$, $x_i^2$, $x_i y_i$ and $y_i^2$, so the E step replaces each sum by its conditional expectation. For $i \in \mathcal{M}$,
$$ E(y_i \mid x_i) = \hat y_i = \mu_y + \beta (x_i - \mu_x) , \qquad E(y_i^2 \mid x_i) = \hat y_i^2 + \tau^2 , $$
computed with the current parameters. For $i \in O$ put $\hat y_i = y_i$. The M step is the maximum likelihood fit of a normal sample to the completed sums, with the divisor $n$:
$$ \mu_y' = \frac1n \sum_i \hat y_i , \qquad \sigma_{xy}' = \frac1n \sum_i (x_i - \mu_x')(\hat y_i - \mu_y') , \qquad \sigma_{yy}' = \frac1n \sum_i (\hat y_i - \mu_y')^2 + \frac{m}{n} \tau^2 , $$
and $\mu_x'$ and $\sigma_{xx}'$ are the mean and the variance of the $x_i$. The term $\frac{m}{n}\tau^2$ is the part that the regression fill of @sec:dmx-missing leaves out: a fill is a guess with the spread $\tau^2$.

::: algorithm alg:gmm-em-missing (EM for a normal pair with missing $y$)
1. input: the pairs, with $y_i$ missing for $i \in \mathcal{M}$, and a start, such as the mean and covariance after mean imputation
2. repeat until $\ell$ changes by less than a tolerance:
3. | E step: for $i \in \mathcal{M}$, $\hat y_i \leftarrow \mu_y + \beta (x_i - \mu_x)$; for $i \in O$, $\hat y_i \leftarrow y_i$
4. | M step: compute the five sums with $\hat y_i$, add $m \tau^2$ to the sum of the $\hat y_i^2$, and take the means and the covariance with the divisor $n$
5. return the parameters and the fills $\hat y_i$
:::

```go file=examples/C5/mixture/missing.go region=gmm-em-missing
n := float64(len(x))
fill := make([]float64, len(x))
var sx, sy, sxx, sxy, syy float64
for i := range x {
    yi, extra := y[i], 0.0
    if math.IsNaN(yi) { // the E step: E(y | x) and E(y^2 | x) = E(y | x)^2 + tau^2
        yi, extra = d.Cond(x[i]), d.Tau2()
    }
    fill[i] = yi
    sx += x[i]
    sy += yi
    sxx += x[i] * x[i]
    sxy += x[i] * yi
    syy += yi*yi + extra
}
mx, my := sx/n, sy/n // the M step: the mean and covariance of the completed sums
next := Normal2{Mx: mx, My: my, Sxx: sxx/n - mx*mx, Sxy: sxy/n - mx*my, Syy: syy/n - my*my}
```

## The limit of EM

Write $d_i = x_i - \bar x$, where $\bar x$ is the mean of all $n$ values $x_i$. Let $\hat a + \hat b \, d$ be the least squares line of $y$ on $d$ fitted to the indices in $O$ only, and let $\mathrm{RSS}_O$ be its sum of squared [[residual|residuals]].

::: theorem thm:gmm-missing-normal (EM for a normal pair with missing values)
Assume that the $x_i$ with $i \in O$ are not all equal, and start EM with $\tau^2 \ge 0$.

1. After the first step, $\mu_x = \bar x$ and $\sigma_{xx} = \frac1n \sum_i d_i^2$, and they stay fixed.
2. Let $\theta_t = (\mu_y, \beta)$ after step $t \ge 1$ and $\theta^* = (\hat a, \hat b)$. Then $\theta_{t+1} - \theta^* = J (\theta_t - \theta^*)$ for a fixed $2 \times 2$ matrix $J$ whose eigenvalues lie in $[0, 1)$. So the fills $\hat y_i$ tend to $\hat a + \hat b \, d_i$, the fills of least squares on the complete cases.
3. $\tau^2$ tends to $\tau_*^2 = \mathrm{RSS}_O / (n - m)$. Once $\theta_t = \theta^*$, $\tau^2_{t+1} - \tau_*^2 = \frac{m}{n} (\tau^2_t - \tau_*^2)$.
:::

::: proof
Part 1 holds because the $x_i$ are all observed, so the M step computes their mean and variance from the data at every step.

For part 2, take $t \ge 1$, so that $\mu_x = \bar x$ and $\hat y_i = \mu_y + \beta d_i$ for $i \in \mathcal{M}$. Since $\sum_i d_i = 0$, the M step and @eq:gmm-cond give
$$ \mu_y' = \frac1n \sum_i \hat y_i , \qquad \beta' = \frac{\sigma'_{xy}}{\sigma'_{xx}} = \frac{\sum_i d_i \hat y_i}{\sum_i d_i^2} . $$
Let $u_i = (1, d_i)^{\mathsf T}$, $A = \sum_{i} u_i u_i^{\mathsf T} = \operatorname{diag}(n, \sum_i d_i^2)$ and $C = \sum_{i \in \mathcal{M}} u_i u_i^{\mathsf T}$. Then the two equations read
$$ A \, \theta_{t+1} = \sum_i u_i \hat y_i = \sum_{i \in O} u_i y_i + C \, \theta_t . $$
The matrix $B = A - C = \sum_{i \in O} u_i u_i^{\mathsf T}$ is positive definite, because the $d_i$ with $i \in O$ are not all equal. The normal equations of least squares on $O$ say $B \theta^* = \sum_{i \in O} u_i y_i$, so $A \theta^* = \sum_{i \in O} u_i y_i + C \theta^*$. Subtracting gives $A(\theta_{t+1} - \theta^*) = C(\theta_t - \theta^*)$, so $J = A^{-1} C$. This matrix has the same eigenvalues as $A^{-1/2} C A^{-1/2}$, which is symmetric. For a unit vector $v$ and $w = A^{-1/2} v$,
$$ v^{\mathsf T} A^{-1/2} C A^{-1/2} v = \frac{w^{\mathsf T} C w}{w^{\mathsf T} A w} = \frac{w^{\mathsf T} C w}{w^{\mathsf T} C w + w^{\mathsf T} B w} \in [0, 1) , $$
so the eigenvalues lie in $[0, 1)$, and $J^t \to 0$.

For part 3, write $r_i = \hat y_i - \mu_y' - \beta' d_i$ for all $i$. The M step and @eq:gmm-cond give $\tau^{2\prime} = \sigma_{yy}' - \beta'^2 \sigma_{xx}' = \frac1n \sum_i r_i^2 + \frac{m}{n} \tau^2$, the mean squared residual of the completed data plus the term from the E step. Once $\theta_t = \theta^*$, also $\theta_{t+1} = \theta^*$, the residuals are 0 for $i \in \mathcal{M}$, and $\sum_i r_i^2 = \mathrm{RSS}_O$. So $\tau^{2\prime} = \mathrm{RSS}_O / n + \frac{m}{n} \tau^2$, whose fixed point is $\tau_*^2$, and the difference shrinks by $\frac{m}{n}$. In general $\sum_i r_i^2 \to \mathrm{RSS}_O$ as $\theta_t \to \theta^*$, and the same recursion with a converging first term gives the limit.
:::

So EM converges to the parameters with $\beta$ and $\tau^2$ of least squares on the complete cases, and with $\mu_x$, $\sigma_{xx}$ from all the $x_i$. @exr:gmm-missing-factor shows that these are the maximum likelihood estimates. The fills are those of the regression line, and the covariance adds the term $\frac{m}{n} \tau^2$ that regression imputation leaves out.

## Auto MPG

Take $x$ the weight and $y$ the horsepower of the 398 cars, with $m = 6$ holes. Start from the mean imputation of @prop:dmx-mean-imputation, where $\ell = -4964.4461$. EM reaches $\ell = -4964.3451$ after 5 steps, with the slope $\beta = 0.039177$ and $\tau^2 = 373.25$, which equal $\hat b$ and $\mathrm{RSS}_O / 392$ for the 392 complete cars. The six fills are 67.97, 100.45, 59.71, 101.63, 78.71 and 106.72, the fills of the regression line in @sec:dmx-missing.

| estimate of horsepower | mean | variance | correlation with weight |
| --- | --- | --- | --- |
| the 392 complete cars | 104.47 | 1481.57 | 0.8645 |
| mean imputation | 104.47 | 1459.18 | 0.8606 |
| EM | 104.19 | 1474.89 | 0.8639 |

The variances use the divisor $n - 1$, as in @sec:dmx-missing. The EM mean is lower, because the cars with holes are light (@fig:gmm-missing).

::: figure fig:gmm-missing {fig=c5-gmm-missing width=0.85}
Horsepower against weight for the 392 complete cars of Auto MPG, with the line $-12.18 + 0.03918 \cdot \mathrm{weight}$ of least squares. The six cars without a horsepower are shown twice: hollow at the mean fill 104.47, and filled at the EM fill on the line. The bars reach one conditional standard deviation $\tau = 19.32$ above and below each EM fill.
:::

The matrix $J$ of the theorem gives the rate. Its upper left entry is $\frac{m}{n} = 0.0151$, the share of missing values of $y$. Its largest eigenvalue is 0.0209. The error in $\beta$ is $-3.6 \cdot 10^{-4}$ at the start, and $-6.0 \cdot 10^{-6}$, $-1.2 \cdot 10^{-7}$ and $-2.5 \cdot 10^{-9}$ after the first three steps. The ratio of successive errors tends to 0.0209. With half the values of $y$ missing, the error in $\tau^2$ would shrink only by the factor $\frac12$ at each step.

::: check chk:gmm-missing
1. Why does EM for this model never change $\mu_x$ and $\sigma_{xx}$ after the first step?
2. For Auto MPG, what does EM add to the sum of the squared fills, and why?
3. A data set has 40 percent of the values of $y$ missing. About how much does the error in $\tau^2$ shrink at each step near the limit?
:::

## Link: EM and relative entropy {#sec:gmm-link-p3 link=P3}

The proofs of @sec:gmm-em used sums over a finite set of latent values. P3 builds probability on measure, and there the Kullback-Leibler divergence becomes the relative entropy of one probability measure with respect to another, defined through a density of one measure with respect to the other. With it, the identity $\ell(\theta) - F(q, \theta) = D(q \,\|\, f(\cdot \mid x; \theta))$ holds for any latent variable, discrete, continuous or mixed, and the proof of ascent is the same. Variational methods maximize $F$ over a restricted family of $q$, and the gap is then a relative entropy that need not vanish.
