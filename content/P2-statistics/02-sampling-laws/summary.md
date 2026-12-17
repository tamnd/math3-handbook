---
title: Summary
---

- A statistic is a function of the sample without unknown parameters; its law is its sampling distribution (@def:sdist-statistic, @def:sdist-sampling-distribution). For any i.i.d. sample, $\mathbb{E}[\overline{X}_n] = \mu$, $\operatorname{Var}(\overline{X}_n) = \frac{\sigma^2}{n}$ and $\mathbb{E}[S_n^2] = \sigma^2$ (@prop:sdist-mean-of-mean, @prop:sdist-unbiased-s2).
- A normal vector is $\boldsymbol\mu + A\mathbf{Z}$; its law $\mathcal{N}_p(\boldsymbol\mu, \Sigma)$ depends only on $\boldsymbol\mu$ and $\Sigma = AA^{\mathsf T}$ (@def:sdist-mvn). Affine images of normal vectors are normal, and uncorrelated blocks are independent (@thm:sdist-mvn-affine, @thm:sdist-mvn-independence).
- Orthogonal maps keep the standard normal law, so projections onto orthogonal subspaces are independent (@prop:sdist-orthogonal-invariance, @cor:sdist-independent-projections).
- $\chi^2(k)$ is the law of $\lVert \mathbf{Z} \rVert^2$ in $\mathbb{R}^k$, with the mean $k$ and the variance $2k$, and $\mathbf{Z}^{\mathsf T}P\mathbf{Z} \sim \chi^2(r)$ for a projection $P$ of rank $r$ (@prop:sdist-chi-squared-mgf, @thm:sdist-projection-chi-squared). Its distribution function is $P(\frac k2, \frac x2)$ (@alg:sdist-incomplete-gamma).
- For a normal sample, $\overline{X}_n$ and $S_n^2$ are independent, $\overline{X}_n \sim \mathcal{N}(\mu, \frac{\sigma^2}{n})$ and $\frac{(n - 1)S_n^2}{\sigma^2} \sim \chi^2(n - 1)$ (@thm:sdist-normal-sample).
- $\frac{Z}{\sqrt{V/k}} \sim t(k)$, and the studentized mean of a normal sample has the law $t(n - 1)$ (@def:sdist-t, @cor:sdist-t-normal-sample). $\frac{U/m}{V/n} \sim F(m, n)$, and $T^2 \sim F(1, k)$ (@def:sdist-f, @prop:sdist-t-squared-f). Their distribution functions are values of $I_x(a, b)$ (@alg:sdist-incomplete-beta), and their points come from @alg:sdist-quantile.
- Slutsky's theorem makes the studentized mean of any sample with a finite variance approximately normal (@thm:sdist-slutsky, @cor:sdist-studentized-mean). If $\sqrt n(Y_n - \theta) \xrightarrow{d} \mathcal{N}(0, \tau^2)$, the delta method gives $\sqrt n(g(Y_n) - g(\theta)) \xrightarrow{d} \mathcal{N}(0, g'(\theta)^2\tau^2)$ (@prop:sdist-delta-method).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{N}_p(\boldsymbol\mu, \Sigma)$ | the normal law on $\mathbb{R}^p$ | @sec:sdist-mvn |
| $\Sigma$ | the covariance matrix of a random vector | @sec:sdist-mvn |
| $H$ | the Helmert matrix | @sec:sdist-orthogonal |
| $z_\alpha$ | the upper $\alpha$ point of $\mathcal{N}(0, 1)$ | @sec:sdist-chi-squared |
| $\chi^2_{k,\alpha}$ | the upper $\alpha$ point of $\chi^2(k)$ | @sec:sdist-chi-squared |
| $P(a, x)$, $Q(a, x)$ | the regularized incomplete gamma functions | @sec:sdist-chi-squared |
| $t(k)$ | the $t$ law with $k$ degrees of freedom | @sec:sdist-t |
| $t_{k,\alpha}$ | the upper $\alpha$ point of $t(k)$ | @sec:sdist-t |
| $F(m, n)$ | the $F$ law with $m$ and $n$ degrees of freedom | @sec:sdist-f |
| $F_{m,n,\alpha}$ | the upper $\alpha$ point of $F(m, n)$ | @sec:sdist-f |
| $I_x(a, b)$ | the regularized incomplete beta function | @sec:sdist-f |
