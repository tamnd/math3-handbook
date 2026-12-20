---
title: Convergence and the number of components
---

Where does EM go, how fast, and how many components should the model have?

## Where EM converges

C. F. J. Wu found conditions under which the limits of EM are critical points of $\ell$ [@wu1983].

::: theorem thm:gmm-wu (Wu's convergence theorem)
Let the parameters range over an open set $\Theta \subseteq \mathbb{R}^d$, let $\ell$ be differentiable on $\Theta$, and let $Q(\theta \mid \theta')$ be continuous in both arguments. Assume that the set $\{\theta \in \Theta : \ell(\theta) \ge \ell(\theta_0)\}$ is compact. Then every limit point $\theta^*$ of an EM sequence $\theta_0, \theta_1, \dots$ is a [[critical-point|critical point]] of $\ell$, and $\ell(\theta_t)$ increases to $\ell(\theta^*)$.
:::

@exr:gmm-wu gives the proof. A critical point can be a saddle or a [[local-maximum|local maximum]], and the theorem does not say that the sequence $\theta_t$ converges. Wu also showed that it does converge when the critical points with a given value of $\ell$ are isolated.

For a Gaussian mixture the compact set fails to exist, by part 1 of @thm:gmm-unbounded: a sequence can approach a spike, where $\Sigma_j$ becomes singular. The floor and a start away from the spikes keep the runs inside a compact set.

## How fast EM converges

Near a limit $\theta^*$, the EM map $\theta_t \mapsto \theta_{t+1}$ behaves like its linear part:
$$ \theta_{t+1} - \theta^* \approx J (\theta_t - \theta^*) , $$
where $J$ is the derivative of the map at $\theta^*$. Dempster, Laird and Rubin showed that the eigenvalues of $J$ lie in $[0, 1)$ and measure the share of the information that the latent variables hide [@dempster1977]. The error shrinks by about the largest eigenvalue at each step. So EM has the [[order-of-convergence|order of convergence]] 1, and its rate is poor when the components overlap (@fig:gmm-convergence). @sec:gmm-missing computes $J$ exactly in one case.

::: figure fig:gmm-convergence {fig=c5-gmm-convergence width=0.85}
Simulated data: 200 points from $\mathcal{N}(0, 1)$ and 200 from $\mathcal{N}(\Delta, 1)$, seed 20261221. The gap $\ell^* - \ell(\theta_t)$ on a log scale against the step $t$ of EM with $k = 2$, started from the weights $\frac12$, the means $\bar x \pm s$ and both variances $s^2$. For $\Delta = 4$ the gap shrinks by about 0.55 a step and is below $10^{-6}$ after 26 steps. For $\Delta = 1.5$ it shrinks by about 0.9986 a step and needs 2288 steps.
:::

With the means 4 standard deviations apart, the fit has the weights 0.485 and 0.515 and the means 0.05 and 4.07, close to the truth. With the means 1.5 apart, the humps merge. The fit has the weights 0.769 and 0.231 and the means 0.45 and 2.28, far from the truth, and EM needs thousands of steps to find it. The likelihood is flat along a ridge, and a slow EM is often a sign of such a flat likelihood.

## Restarts

@thm:gmm-wu allows any critical point, so we run EM from 20 starts of k-means++ and keep the largest $\ell$. All 20 runs reach $-1157.54$ for the waits. For Old Faithful in two dimensions 13 runs reach $-1046.39$ and 7 the local maximum $-1094.62$, and for the penguins 13 runs reach $-1146.43$. The best run is the best local maximum that we found, not a proved global one.

## Choosing the number of components

A larger $k$ never lowers the largest likelihood, so the likelihood cannot choose $k$. Chapter 6 studies criteria that charge for parameters, such as the Bayesian information criterion of Schwarz [@schwarz1978],
$$ \mathrm{BIC} = -2 \ell(\hat\theta) + d \log n , $$ {#eq:gmm-bic}
where $\hat\theta$ is the fit, $d$ is the number of free parameters @eq:gmm-params and $n$ is the number of points. A smaller value is better. Each extra parameter must raise $\ell$ by more than $\frac12 \log n$ to pay for itself.

::: algorithm alg:gmm-bic (Choosing $k$ by BIC)
1. input: the points, the largest $k_{\max}$, the number $R$ of runs
2. for $k = 1, \dots, k_{\max}$:
3. | run @alg:gmm-em from $R$ starts of k-means++, and let $\ell_k$ be the largest final log-likelihood
4. | $\mathrm{BIC}_k \leftarrow -2 \ell_k + d_k \log n$, with $d_k$ from @eq:gmm-params
5. return the $k$ with the least $\mathrm{BIC}_k$
:::

```go file=examples/C5/mixture/mixture.go region=gmm-bic
n, p := len(X), len(X[0])
for k := 1; k <= kmax; k++ {
    _, l := Fit(r, X, k, runs, iters, floor, tol)
    ll = append(ll, l)
    bic = append(bic, BIC(l, Params(k, p), n))
    if bic[k-1] < bic[best] {
        best = k - 1
    }
}
```

| $k$ | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| Old Faithful, $\ell_k$ | $-1191.28$ | $-1046.39$ | $-1015.68$ | $-993.76$ | $-984.45$ |
| Old Faithful, BIC | 2409.56 | 2152.16 | 2123.12 | 2111.68 | 2125.44 |
| penguins, $\ell_k$ | $-1516.15$ | $-1206.79$ | $-1146.43$ | $-1121.63$ | $-1081.30$ |
| penguins, BIC | 3113.99 | 2582.79 | 2549.60 | 2587.50 | 2594.38 |

::: figure fig:gmm-bic {fig=c5-gmm-bic width=0.95}
BIC against the number $k$ of components, each fit the best of 20 runs. Left: the 221 measured eruptions of Old Faithful, with the least value 2111.68 at $k = 4$. Right: the 342 standardized penguins, with the least value 2549.60 at $k = 3$.
:::

In @fig:gmm-bic, BIC picks $k = 3$ for the penguins, the number of species. At $k = 5$ the floor is active: one component has the weight 0.0058, two birds, and a flat covariance.

For Old Faithful BIC picks $k = 4$, and $k = 3$ is close. With $k = 3$ the short eruptions keep their component near $(84.49, 1.89)$, and the long eruptions split by the wait before them, with means near $(55.18, 4.56)$ and $(79.19, 3.84)$. With $k = 4$ a fourth component of weight 0.13 sits among the eruptions of middle duration, near $(79.5, 2.98)$. These components describe the density well, and none of them needs to be a physical kind of eruption.

::: check chk:gmm-convergence
1. Why does the largest likelihood never fall when $k$ grows?
2. With $n = 221$, by how much must one extra parameter raise $\ell$ to lower BIC?
3. EM needs 2000 steps on a data set. What does this suggest about the components?
:::
