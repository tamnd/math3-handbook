---
title: "Link: kernels in C5"
---

This section reads the formulas of this chapter in the language of C5. Nothing later depends on it.

## Kernel ridge regression {#sec:gpr-ridge-link link=C5}

C5 Chapter 11 starts from a [[positive-definite-kernel|positive definite kernel]] on a set $\mathcal{X}$, which is a symmetric function with nonnegative quadratic forms (@def:krn-kernel). This is @def:gpr-covariance-function with $\mathcal{X} = T$. So by @thm:gpr-existence the positive definite kernels are exactly the covariance functions of Gaussian processes. C5 proves the rules for sums, products and limits with matrices (@prop:krn-closure). @prop:gpr-closure proves them with random variables. C5 says definite also for forms that can be $0$, which are semidefinite here.

[[kernel-ridge-regression|Kernel ridge regression]] looks for a function $f$ in a space of functions attached to $K$. It minimizes $\sum_i (y_i - f(t_i))^2 + \lambda \|f\|^2$ with $\lambda > 0$. By @prop:krn-ridge the solution is
$$ f(s) = \sum_{i=1}^{n} \alpha_i K(s, t_i) , \qquad (K_n + \lambda I) \alpha = y , \qquad K_n = (K(t_i, t_j))_{i, j} . $$
For $m = 0$ and $\sigma^2 = \lambda$ this is $\hat m_y(s)$ in @eq:gpr-posterior. So the two methods predict the same values with the same linear system.

| | C5 | this chapter |
| --- | --- | --- |
| $K$ | measures the likeness of two inputs | is a covariance |
| $\lambda$ | the price of a large norm | the variance of the noise |
| answer | a function | a law on functions, with the mean $\hat m_y$ |
| choice of the parameters | a test on held-out points | often the likelihood |

The process adds the variance $\hat K$ and the likelihood, and it pays with a stronger assumption. If the model is wrong, $\hat m_y$ is still the ridge solution, but the band means nothing.
