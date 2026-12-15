---
title: Summary
---

- $\operatorname{Unif}(a, b)$ has the density $1/(b - a)$ on $[a, b]$, the mean $(a + b)/2$ and the variance $(b - a)^2/12$ (@def:uniform-law, @prop:cl-uniform-facts).
- $\operatorname{Exp}(\lambda)$ has the tail $e^{-\lambda t}$, the mean $1/\lambda$ and the variance $1/\lambda^2$ (@def:exponential-law, @prop:cl-exponential-moments). It is the limit of scaled geometric laws (@prop:exponential-geometric-limit), and it is the only law on $[0, \infty)$ without memory (@thm:exponential-memoryless, @exr:cl-memoryless-characterization). The minimum of independent exponential variables is exponential, with the rates added (@prop:cl-exponential-minimum).
- $\mathcal{N}(\mu, \sigma^2)$ has the mean $\mu$ and the variance $\sigma^2$, and an affine map of a normal variable is normal (@def:normal-law, @thm:normal-density-integrates, @thm:normal-affine). So every normal probability is a value of $\Phi$ (@eq:cl-normal-standardize). Simpson's rule computes $\Phi$, and the error falls by about 16 when the number of panels doubles.
- $\operatorname{Gamma}(\alpha, \lambda)$ has the mean $\alpha/\lambda$ and the variance $\alpha/\lambda^2$. For an integer $\alpha = r$ it is the law of the wait for the $r$-th event (@def:gamma-law, @thm:gamma-mean-variance). $\operatorname{Beta}(\alpha, \beta)$ lives on $[0, 1]$ and has the mean $\alpha/(\alpha + \beta)$ (@def:beta-law, @prop:cl-beta-moments).
- The square of a standard normal variable is $\chi^2(1)$, and $\chi^2(k) = \operatorname{Gamma}(\frac k2, \frac12)$ (@def:cl-chi-squared). The Cauchy law is the law of $x_0 + \gamma \tan\Theta$ for a uniform angle $\Theta$, and it has no mean (@prop:cl-cauchy-tangent).
- To sample a law with the distribution function $F$, apply $F^{-1}$ to a uniform number (@thm:quantile-transform, @sec:cl-sampling).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{Unif}(a, b)$ | the uniform distribution on the interval from a to b | @sec:cl-uniform |
| $\operatorname{Exp}(\lambda)$ | the exponential distribution with the rate lambda | @sec:cl-exponential |
| $\mathcal{N}(\mu, \sigma^2)$ | the normal distribution with the mean mu and the variance sigma^2 | @sec:cl-normal |
| $\varphi(x)$ | the standard normal density, e^(-x^2/2) divided by the square root of 2 pi | @sec:cl-normal |
| $\Phi(x)$ | the distribution function of the standard normal distribution | @sec:cl-normal |
| $\operatorname{Gamma}(\alpha, \lambda)$ | the gamma distribution with the shape alpha and the rate lambda | @sec:cl-gamma-beta |
| $\mathrm{B}(\alpha, \beta)$ | the beta function, the integral of x^(alpha-1) (1-x)^(beta-1) over (0, 1) | @sec:cl-gamma-beta |
| $\operatorname{Beta}(\alpha, \beta)$ | the beta distribution with the parameters alpha and beta | @sec:cl-gamma-beta |
| $\chi^2(k)$ | the chi-squared distribution with k degrees of freedom | @sec:cl-normal-functions |
| $\operatorname{Cauchy}(x_0, \gamma)$ | the Cauchy distribution with the centre x_0 and the scale gamma | @sec:cl-normal-functions |
