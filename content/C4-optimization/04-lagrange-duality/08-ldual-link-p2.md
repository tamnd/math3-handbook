---
title: "Link: maximum entropy and maximum likelihood"
---

The dual problems of @sec:ldual-applications are familiar problems of statistics in another form. This section reads them with the estimators of P2. The later chapters do not depend on it.

## Two views of the exponential family {#sec:ldual-link-mle link=P2}

On a finite set of outcomes with the statistic $T(k) = f_k$, the distributions $p_\theta$ of @prop:ldual-max-entropy form an [[exponential-family|exponential family]] in natural form (@def:pest-exponential-family), with $h = 1$, the natural parameter $\theta$ and the log-normalizer $A(\theta) = \log Z(\theta)$. Take a sample $k_1, \dots, k_n$ of outcomes, and let $m = \frac1n \sum_i f_{k_i}$ be the sample mean of $T$. The log-likelihood of $\theta$ is
$$ \ell_n(\theta) = \sum_i \big( \langle \theta, f_{k_i} \rangle - \log Z(\theta) \big) = -n \big( \log Z(\theta) - \langle \theta, m \rangle \big) = -n \, \phi(\theta) . $$
So the maximum likelihood estimate in the family is the minimizer of the dual function $\phi$ of the problem of maximum entropy. Its condition, the $d$-parameter form of @prop:mle-expfam, that the mean of $T$ under $\hat\theta$ equals the sample mean, is the condition $\nabla \phi(\theta^*) = 0$ of the proof of @prop:ldual-max-entropy. The two problems are a dual pair. Maximum entropy chooses a distribution under constraints on the means. Maximum likelihood chooses a parameter in a family, with no constraints. Their optimal values agree: the largest entropy is $H(p_{\hat\theta}) = \phi(\hat\theta) = -\ell_n(\hat\theta) / n$.

The duality gap has a name in P2. For a distribution $p$ with the means $m$,
$$ \log Z(\theta) - \langle \theta, m \rangle - H(p) = \sum_k p_k \log \frac{p_k}{p_\theta(k)} = D(p \,\|\, p_\theta) , $$
the [[kullback-leibler-divergence|Kullback-Leibler divergence]]. The bound @eq:ldual-entropy-bound is Gibbs' inequality @thm:mle-gibbs, and the gap is zero exactly when $p = p_\theta$. The proof of consistency of the MLE in P2 uses the same inequality for the true law and the model.

The Fenchel duality of @sec:ldual-fenchel treats the penalized estimators of P2 in the same way. The ridge estimator of @def:ols-ridge minimizes $\frac12 \lVert Ax - b \rVert^2 + \frac\tau2 \lVert x \rVert^2$, in the notation of this chapter. Its Fenchel dual is to maximize $\langle b, y \rangle - \frac12 \lVert y \rVert^2 - \frac{1}{2\tau} \lVert A^{\mathsf T} y \rVert^2$, with the solution $y^* = \tau (A A^{\mathsf T} + \tau I)^{-1} b$, and @eq:ldual-fenchel-kkt gives
$$ x^* = \tfrac1\tau A^{\mathsf T} y^* = A^{\mathsf T} (A A^{\mathsf T} + \tau I)^{-1} b . $$
This is the same estimator as $(A^{\mathsf T} A + \tau I)^{-1} A^{\mathsf T} b$, written with an $m \times m$ matrix in place of an $n \times n$ one. It is the cheaper form when there are fewer observations than parameters, and it uses the data only through inner products, as the kernel SVM does. The lasso dual @eq:ldual-lasso-dual plays the same part for the 1-norm penalty.
