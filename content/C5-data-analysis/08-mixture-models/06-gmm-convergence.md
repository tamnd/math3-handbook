---
title: Convergence and the number of components
---

## Where EM converges

C. F. J. Wu found conditions under which the limits of EM are critical points of $\ell$ [@wu1983].

::: theorem thm:gmm-wu (Wu's convergence theorem) {lean="none: Mathlib has no EM algorithm and no theory of the limit points of the iterates of a point-to-set map, the Zangwill theorem of the proof"}
Let the parameters range over an open set $\Theta \subseteq \mathbb{R}^d$, let $f(x, z; \theta)$ be differentiable in $\theta$ for every $z$, and let $Q(\theta \mid \theta')$ be continuous in both arguments. Assume that for every $\theta' \in \Theta$ the M step has a maximizer of $Q(\cdot \mid \theta')$ in $\Theta$, and that the set $\{\theta \in \Theta : \ell(\theta) \ge \ell(\theta_0)\}$ is compact. Then every limit point $\theta^*$ of an EM sequence $\theta_0, \theta_1, \dots$ is a [[critical-point|critical point]] of $\ell$, and $\ell(\theta_t)$ increases to $\ell(\theta^*)$.
:::

@exr:gmm-wu gives the proof. A critical point can be a [[local-maximum|local maximum]] or a saddle, or even a local minimum if the run lands on it exactly. The theorem does not say that the sequence $\theta_t$ converges. Wu also showed that it converges when the critical points with the limit value of $\ell$ form one point, or form a discrete set and $\lVert \theta_{t+1} - \theta_t \rVert \to 0$.

For a Gaussian mixture the compact set fails to exist, by part 1 of @thm:gmm-unbounded: a sequence can approach a spike, where $\Sigma_j$ becomes singular. The floor bounds $\ell$, but the set of the theorem can still fail to be compact, for example when a weight tends to 0. With the floor the parameter set is also not open, so a limit that the floor holds need not be a critical point of $\ell$. So we check each fit, and @alg:gmm-bic discards the fits that the floor holds.

## How fast EM converges

Near a limit $\theta^*$, the EM map $\theta_t \mapsto \theta_{t+1}$ behaves like its linear part:
$$ \theta_{t+1} - \theta^* \approx J (\theta_t - \theta^*) , $$
where $J$ is the derivative of the map at $\theta^*$. Dempster, Laird and Rubin showed that when the observed information $-\nabla^2 \ell(\theta^*)$ is positive definite, the eigenvalues of $J$ lie in $[0, 1)$ and measure the share of the information that the latent variables hide [@dempster1977]. The error shrinks by about the largest eigenvalue at each step. So EM has the [[order-of-convergence|order of convergence]] 1, and its rate is poor when the components overlap (@fig:gmm-convergence).

::: figure fig:gmm-convergence {fig=c5-gmm-convergence width=0.85}
Simulated data: 200 points from $\mathcal{N}(0, 1)$ and 200 from $\mathcal{N}(\Delta, 1)$, seed 20261221. The gap $\ell^* - \ell(\theta_t)$ on a log scale against the step $t$ of EM with $k = 2$, started from the weights $\frac12$, the means $\bar x \pm s$ and both variances $s^2$. For $\Delta = 4$ the gap shrinks by about 0.55 a step and is below $10^{-6}$ after 26 steps. For $\Delta = 1.5$ it shrinks by about 0.9986 a step and needs 2288 steps.
:::

With $\Delta = 4$ the fit is close to the truth. With $\Delta = 1.5$ the humps merge, and the fit is far from the truth. A slow EM is often a sign of a flat likelihood.

## Restarts

@thm:gmm-wu allows any critical point, so we run EM from 20 starts of k-means++ and keep the largest $\ell$. All 20 runs reach $-1157.54$ for the waits, but for Old Faithful in two dimensions 7 runs stop at a local maximum (@fig:gmm-responsibilities). The best run is the best local maximum that we found, not a proved global one.

## Choosing the number of components

A larger $k$ never lowers the largest likelihood, so the likelihood cannot choose $k$. Chapter 6 studies criteria that charge for parameters, such as the Bayesian information criterion of Schwarz [@schwarz1978],
$$ \mathrm{BIC} = -2 \ell(\hat\theta) + d \log n , $$ {#eq:gmm-bic}
where $\hat\theta$ is the fit, $d$ is the number of free parameters @eq:gmm-params and $n$ is the number of points. A smaller value is better. Each extra parameter must raise $\ell$ by more than $\frac12 \log n$ to pay for itself.

::: algorithm alg:gmm-bic (Choosing $k$ by BIC)
1. input: the points, the largest $k_{\max}$, the number $R$ of runs
2. for $k = 1, \dots, k_{\max}$:
3. | run @alg:gmm-em from $R$ starts of k-means++
4. | discard each run held by the floor: an eigenvalue of some $\Sigma_j$ at $\varepsilon$, or some $\pi_j < (p + 1)/n$
5. | let $\ell_k$ be the largest final log-likelihood of the other runs
6. | $\mathrm{BIC}_k \leftarrow -2 \ell_k + d_k \log n$, with $d_k$ from @eq:gmm-params
7. return the $k$ with the least $\mathrm{BIC}_k$
:::

Step 4 removes the spikes of @thm:gmm-unbounded, the components on fewer than $p + 1$ points. The function `Fit` applies it:

```go file=examples/C5/mixture/mixture.go region=gmm-fit
var best Model
bl := math.Inf(-1)
for range runs {
    m, trace, _ := EM(X, Start(r, X, k), iters, floor, tol)
    if Held(m, len(X), floor) {
        continue // a spike: discard the run
    }
    if ll := trace[len(trace)-1]; ll > bl {
        best, bl = m, ll
    }
}
```

| $k$ | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| Old Faithful, $\ell_k$ | $-1191.28$ | $-1046.39$ | $-1015.68$ | $-993.76$ | $-984.45$ |
| Old Faithful, BIC | 2409.56 | 2152.16 | 2123.12 | 2111.68 | 2125.44 |
| penguins, $\ell_k$ | $-1516.15$ | $-1206.79$ | $-1146.43$ | $-1121.63$ | $-1102.37$ |
| penguins, BIC | 3113.99 | 2582.79 | 2549.60 | 2587.50 | 2636.51 |

In @fig:gmm-bic, BIC picks $k = 3$ for the penguins, the number of species. At $k = 5$, 4 of the 20 runs end at a spike, with $\ell$ up to $-1081.30$, and step 4 discards them. BIC means nothing for a fit that the floor holds. Each time $\varepsilon$ falls by a factor of 10, its $\ell$ grows by about $\frac{N_j}{2} \log 10$ for each eigenvalue of $\Sigma_j$ at the floor, where $N_j$ is the soft count of the spike. So a small enough floor makes such a fit win.

::: figure fig:gmm-bic {fig=c5-gmm-bic width=0.95}
BIC against the number $k$ of components, each fit the best of 20 runs that the floor does not hold. Left: the 221 measured eruptions of Old Faithful, with the least value 2111.68 at $k = 4$. Right: the 342 standardized penguins, with the least value 2549.60 at $k = 3$.
:::

For Old Faithful BIC picks $k = 4$, with $k = 3$ close, and these components describe the density without being physical types of eruption.

::: check chk:gmm-convergence
1. Why does the largest likelihood never fall when $k$ grows?
2. With $n = 221$, by how much must one extra parameter raise $\ell$ to lower BIC?
3. EM needs 2000 steps on a data set. What does this suggest about the components?
:::
