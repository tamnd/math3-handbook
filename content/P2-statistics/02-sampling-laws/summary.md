---
title: Summary
---

- A statistic is a function of the sample that does not use unknown parameters, and its law is its sampling distribution (@def:sdist-statistic, @def:sdist-sampling-distribution). For any i.i.d. sample, $\mathbb{E}[\overline{X}_n] = \mu$, $\operatorname{Var}(\overline{X}_n) = \frac{\sigma^2}{n}$ and $\mathbb{E}[S_n^2] = \sigma^2$ (@prop:sdist-mean-of-mean, @prop:sdist-unbiased-s2).
- A normal vector is $\mathbf{X} = \boldsymbol\mu + A\mathbf{Z}$ with $\mathbf{Z}$ standard normal, and its law $\mathcal{N}_p(\boldsymbol\mu, \Sigma)$ depends only on the mean vector and the covariance matrix $\Sigma = AA^{\mathsf T}$ (@def:sdist-mvn). Affine images of normal vectors are normal (@thm:sdist-mvn-affine). When $\Sigma$ is positive definite, the density is a function of $(\mathbf{x} - \boldsymbol\mu)^{\mathsf T}\Sigma^{-1}(\mathbf{x} - \boldsymbol\mu)$ (@prop:sdist-mvn-density). Uncorrelated blocks of a normal vector are independent (@thm:sdist-mvn-independence).
- An orthogonal matrix maps a standard normal vector to a standard normal vector (@prop:sdist-orthogonal-invariance), so projections onto orthogonal subspaces are independent (@cor:sdist-independent-projections). The Helmert matrix splits a sample into its mean and $n - 1$ coordinates of the deviations (@def:sdist-helmert-matrix).
- $\chi^2(k)$ is the law of a sum of $k$ squared independent standard normal variables, with the mgf $(1 - 2t)^{-k/2}$, the mean $k$ and the variance $2k$ (@prop:sdist-chi-squared-mgf). For a projection matrix $P$ of rank $r$, $\mathbf{Z}^{\mathsf T}P\mathbf{Z} \sim \chi^2(r)$ (@thm:sdist-projection-chi-squared). Its distribution function is the regularized incomplete gamma function $P(\frac k2, \frac x2)$, computed by a series or a continued fraction (@alg:sdist-incomplete-gamma).
- For a normal sample, $\overline{X}_n$ and $S_n^2$ are independent, $\overline{X}_n \sim \mathcal{N}(\mu, \frac{\sigma^2}{n})$ and $\frac{(n - 1)S_n^2}{\sigma^2} \sim \chi^2(n - 1)$ (@thm:sdist-normal-sample). The independence holds only for normal samples.
- $T = \frac{Z}{\sqrt{V/k}}$ has the $t(k)$ law (@def:sdist-t, @prop:sdist-t-density). $t(1)$ is the Cauchy law, and $t(k)$ tends to $\mathcal{N}(0, 1)$ (@cor:sdist-t-limit). For a normal sample, the studentized mean $\frac{\sqrt n(\overline{X}_n - \mu)}{S_n}$ has the law $t(n - 1)$ (@cor:sdist-t-normal-sample).
- $F = \frac{U/m}{V/n}$ has the $F(m, n)$ law, and $\frac{mF}{mF + n}$ has the law $\operatorname{Beta}(\frac m2, \frac n2)$ (@def:sdist-f, @prop:sdist-f-density). $T^2 \sim F(1, k)$ for $T \sim t(k)$, and $\frac1F \sim F(n, m)$ (@prop:sdist-t-squared-f). The $t$ and $F$ distribution functions are values of the regularized incomplete beta function (@alg:sdist-incomplete-beta), and the points come from Newton steps inside a bracket (@alg:sdist-quantile).
- Slutsky's theorem: if $X_n \xrightarrow{d} X$ and $Y_n \xrightarrow{\mathbb{P}} c$, then $X_n + Y_n \xrightarrow{d} X + c$, $Y_nX_n \xrightarrow{d} cX$ and $\frac{X_n}{Y_n} \xrightarrow{d} \frac Xc$ for $c \ne 0$ (@thm:sdist-slutsky). So the studentized mean of any i.i.d. sample with a finite variance tends to $\mathcal{N}(0, 1)$ (@cor:sdist-studentized-mean).
- The delta method: if $\sqrt n(Y_n - \theta) \xrightarrow{d} \mathcal{N}(0, \sigma^2)$, then $\sqrt n(g(Y_n) - g(\theta)) \xrightarrow{d} \mathcal{N}(0, g'(\theta)^2\sigma^2)$ (@prop:sdist-delta-method). A sample quantile is approximately normal, with the variance $\frac{p(1 - p)}{nf(\xi_p)^2}$ (@prop:sdist-quantile-asymptotic).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{N}_p(\boldsymbol\mu, \Sigma)$ | the normal law on $\mathbb{R}^p$ with the mean vector $\boldsymbol\mu$ and the covariance matrix $\Sigma$ | @sec:sdist-mvn |
| $\Sigma$ | the covariance matrix of a random vector | @sec:sdist-mvn |
| $H$ | the Helmert matrix | @sec:sdist-orthogonal |
| $z_\alpha$ | the upper $\alpha$ point of $\mathcal{N}(0, 1)$, with $1 - \Phi(z_\alpha) = \alpha$ | @sec:sdist-chi-squared |
| $\chi^2_{k,\alpha}$ | the upper $\alpha$ point of $\chi^2(k)$ | @sec:sdist-chi-squared |
| $P(a, x)$, $Q(a, x)$ | the regularized incomplete gamma functions, with $Q = 1 - P$ | @sec:sdist-chi-squared |
| $t(k)$ | the $t$ law with $k$ degrees of freedom | @sec:sdist-t |
| $t_{k,\alpha}$ | the upper $\alpha$ point of $t(k)$ | @sec:sdist-t |
| $F(m, n)$ | the $F$ law with $m$ and $n$ degrees of freedom | @sec:sdist-f |
| $F_{m,n,\alpha}$ | the upper $\alpha$ point of $F(m, n)$ | @sec:sdist-f |
| $I_x(a, b)$ | the regularized incomplete beta function | @sec:sdist-f |
