---
title: EM for Gaussian mixtures
---

For a Gaussian mixture the E step is Bayes' formula @eq:gmm-responsibility, and the M step also has a closed form.

## The M step

The M step maximizes @eq:gmm-q-mixture for fixed responsibilities $\gamma_{ij}$, with $\gamma_{ij} \ge 0$ and $\sum_j \gamma_{ij} = 1$, and $N_j = \sum_i \gamma_{ij}$, so that $N_1 + \dots + N_k = n$.

::: theorem thm:gmm-m-step (The M step of a Gaussian mixture)
Let $N_j > 0$ for all $j$, and put
$$ \hat\pi_j = \frac{N_j}{n} , \qquad \hat\mu_j = \frac{1}{N_j} \sum_{i=1}^{n} \gamma_{ij} x_i , \qquad \hat\Sigma_j = \frac{1}{N_j} \sum_{i=1}^{n} \gamma_{ij} (x_i - \hat\mu_j)(x_i - \hat\mu_j)^{\mathsf T} . $$ {#eq:gmm-m-step}
If every $\hat\Sigma_j$ is positive definite, then $\hat\theta$ is the unique maximizer of @eq:gmm-q-mixture.
:::

::: proof
The function @eq:gmm-q-mixture is a sum of $\sum_j N_j \log \pi_j$, which depends only on the weights, and of one term $Q_j(\mu_j, \Sigma_j) = \sum_i \gamma_{ij} \log f(x_i; \mu_j, \Sigma_j)$ for each component. All three parts use the inequality $\log u \le u - 1$ for $u > 0$, with equality only at $u = 1$.

Weights. Let $\pi_1, \dots, \pi_k > 0$ add to 1. Then
$$ \sum_j N_j \log \pi_j - \sum_j N_j \log \hat\pi_j = \sum_j N_j \log \frac{\pi_j}{\hat\pi_j} \le \sum_j N_j \Big( \frac{\pi_j}{\hat\pi_j} - 1 \Big) = n \sum_j \pi_j - n = 0 , $$
since $N_j / \hat\pi_j = n$. Equality needs $\pi_j = \hat\pi_j$ for all $j$.

Means. Fix $j$ and a positive definite $\Sigma$, and put $A = \Sigma^{-1}$. Since $\sum_i \gamma_{ij} (x_i - \hat\mu_j) = 0$, expanding $x_i - \mu = (x_i - \hat\mu_j) + (\hat\mu_j - \mu)$ gives
$$ \sum_i \gamma_{ij} (x_i - \mu)^{\mathsf T} A (x_i - \mu) = \sum_i \gamma_{ij} (x_i - \hat\mu_j)^{\mathsf T} A (x_i - \hat\mu_j) + N_j (\hat\mu_j - \mu)^{\mathsf T} A (\hat\mu_j - \mu) . $$
The last term is positive unless $\mu = \hat\mu_j$. So for every $\Sigma$, $Q_j(\mu, \Sigma)$ is largest at $\mu = \hat\mu_j$.

Covariances. At $\mu = \hat\mu_j$, write $S = \hat\Sigma_j$. The quadratic form is a [[trace|trace]], $\sum_i \gamma_{ij} (x_i - \hat\mu_j)^{\mathsf T} \Sigma^{-1} (x_i - \hat\mu_j) = N_j \operatorname{tr}(\Sigma^{-1} S)$, so
$$ Q_j(\hat\mu_j, \Sigma) = -\frac{N_j}{2} \big( g(\Sigma) + p \log(2\pi) \big) , \qquad g(\Sigma) = \log\det\Sigma + \operatorname{tr}(\Sigma^{-1} S) . $$
We show that $g(\Sigma) > g(S)$ for $\Sigma \ne S$. Let $B = S^{1/2} \Sigma^{-1} S^{1/2}$, a symmetric positive definite matrix with eigenvalues $\lambda_1, \dots, \lambda_p > 0$. Then $\operatorname{tr} B = \operatorname{tr}(\Sigma^{-1} S)$ and $\det B = \det S / \det \Sigma$, so
$$ g(\Sigma) - g(S) = \operatorname{tr} B - \log\det B - p = \sum_{l=1}^{p} (\lambda_l - \log \lambda_l - 1) \ge 0 . $$
Equality needs $\lambda_l = 1$ for all $l$, that is $B = I$, that is $\Sigma = S$.
:::

The M step is the maximum likelihood fit of one normal law to each component, with point $i$ counted $\gamma_{ij}$ times. When each $\gamma_{ij}$ is 0 or 1 it gives the sample mean and the [[sample-covariance|sample covariance]] of each cluster, with the divisor $N_j$.

A component on fewer than $p + 1$ distinct points has a singular $\hat\Sigma_j$. The floor handles this: after the M step we write $\hat\Sigma_j = U \Lambda U^{\mathsf T}$ and raise each eigenvalue below $\varepsilon$ to $\varepsilon$. @exr:gmm-m-step-calculus also shows that this matrix maximizes $Q_j$ over the covariances with all eigenvalues at least $\varepsilon$, so @thm:gmm-em-ascent still holds.

## The algorithm

The densities can be smaller than the least positive floating-point number, so the E step works with logarithms. It computes $a_{ij} = \log \pi_j + \log f(x_i; \mu_j, \Sigma_j)$ from the [[cholesky-factorization|Cholesky factor]] of $\Sigma_j$, and the [[log-sum-exp|log-sum-exp]] $\ell_i = \log \sum_j e^{a_{ij}}$ with the largest $a_{ij}$ taken out first. Then $\gamma_{ij} = e^{a_{ij} - \ell_i}$ and $\ell(\theta) = \sum_i \ell_i$.

::: algorithm alg:gmm-em (EM for a Gaussian mixture)
1. input: the points $x_1, \dots, x_n$, a start $\theta_0$, the floor $\varepsilon$, a tolerance $\tau$ and a bound $T$ on the steps
2. E step: compute $\gamma_{ij}$ and $\ell_0 = \ell(\theta_0)$ from $\theta_0$ by log-sum-exp
3. for $t = 1, \dots, T$:
4. | M step: compute $\hat\pi_j$, $\hat\mu_j$ and $\hat\Sigma_j$ by @eq:gmm-m-step, and raise each eigenvalue of each $\hat\Sigma_j$ below $\varepsilon$ to $\varepsilon$
5. | E step: compute $\gamma_{ij}$ and $\ell_t = \ell(\hat\theta)$ from the new parameters $\hat\theta$ by log-sum-exp
6. | if $\ell_t - \ell_{t-1} < \tau$: return $\hat\theta$ and $\gamma$
7. return $\hat\theta$ and $\gamma$
:::

The loop of the Go program:

```go file=examples/C5/mixture/mixture.go region=gmm-em
m := m0
gamma, ll := EStep(X, m)
trace := []float64{ll}
for t := 1; t <= iters; t++ {
    m = MStep(X, gamma, floor) // the M step
    gamma, ll = EStep(X, m)    // the E step, which also gives the log-likelihood
    trace = append(trace, ll)
    if ll-trace[t-1] < tol {
        return m, trace, t
    }
}
```

Each step costs $O(nkp^2 + kp^3)$ operations. The package starts with the means from k-means++ seeding (@alg:kmc-plusplus), each covariance equal to the covariance of all the data, and equal weights.

## Old Faithful in two dimensions

The 221 eruptions with a measured duration give points $x_i \in \mathbb{R}^2$: the wait before the eruption and its duration, in minutes, with the mean $(72.16, 3.49)$ as in Chapter 1.

@fig:gmm-steps follows one run of $k = 2$ from the means $(50, 5.45)$ and $(70, 3.70)$, with $\ell_0 = -1262.39$. After 3 steps the means are $(59.79, 4.49)$ and $(80.16, 2.84)$. The run stops after 21 steps.

::: figure fig:gmm-steps {fig=c5-gmm-steps width=0.95}
EM with $k = 2$ on the 221 measured eruptions of Old Faithful, wait against duration in minutes. The four panels show the start and the fit after 3, 10 and 21 steps, with $\ell = -1262.39$, $-1108.49$, $-1054.88$ and $-1046.39$. Each ellipse is the set of points at Mahalanobis distance 2 from the mean of a component, for its covariance. The two marks show the hard clusters of the fit in each panel.
:::

The fitted components are
$$ \pi_1 = 0.3706 , \quad \mu_1 = (83.98, 1.97) , \qquad \pi_2 = 0.6294 , \quad \mu_2 = (65.20, 4.38) , $$
with the standard deviations 6.79 and 0.31 minutes in the first component and 13.29 and 0.39 in the second. The first component holds the short eruptions, after long waits. The second holds the long eruptions, after waits of any length, and in it the wait and the duration have the correlation $-0.46$.

In @fig:gmm-responsibilities no point has a responsibility between 0.1 and 0.9, and the hard clusters hold 82 and 139 eruptions. For the waits on the line, 19 of 299 points were uncertain: the duration separates the kinds.

::: figure fig:gmm-responsibilities {fig=c5-gmm-responsibilities width=0.95}
Two fits of $k = 2$ components to the 221 measured eruptions, with the ellipses of Mahalanobis distance 2. Each point is shaded by its responsibility for the first component, the one with the longer mean wait. Left: the best of 20 runs, with $\ell = -1046.39$. Right: a local maximum with $\ell = -1094.62$, which 7 of the 20 runs reach. It splits the eruptions by the wait, with the means $(82.01, 2.85)$ and $(55.63, 4.55)$.
:::

The right panel is a warning: which local maximum EM finds depends on the start. Its first component, with the weight 0.63, holds the long waits of both kinds of eruption, with a standard deviation of 1.11 minutes in the duration.

::: check chk:gmm-gaussian
1. Three points on the line have the responsibilities 1, 0.5 and 0 for component 1 and the values 0, 2 and 4. What are $N_1$ and $\hat\mu_1$?
2. Why does the E step compute $\log \sum_j e^{a_{ij}}$ with the largest $a_{ij}$ taken out first?
3. In the proof of @thm:gmm-m-step, which matrix has all eigenvalues equal to 1 at the maximum?
:::
