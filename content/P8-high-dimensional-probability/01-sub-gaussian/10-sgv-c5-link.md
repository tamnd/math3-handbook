---
title: The variance proxy of C5
---

## One class with two parameters {#sec:sgv-c5-link link=C5}

C5 Chapter 10 uses [[sub-gaussian-random-variable|sub-Gaussian variables]] for random projections. Its definition is statement (4) with another letter for the constant (@def:jll-subgaussian): $X \in \operatorname{subG}(\sigma^2)$ if $\mathbb{E}[e^{\lambda X}] \le e^{\sigma^2\lambda^2/2}$ for all $\lambda \in \mathbb{R}$. The number $\sigma^2$ is the [[variance-proxy|variance proxy]]. Such a variable has the mean 0. The two parameters translate as follows, by @thm:sgv-equivalence with $K^2 = \frac{\sigma^2}{2}$:

| from | to |
| --- | --- |
| $X \in \operatorname{subG}(\sigma^2)$ | $\lVert X \rVert_{\psi_2} \le \sqrt{8/3}\,\sigma$ |
| $\mathbb{E}[X] = 0$ and $\lVert X \rVert_{\psi_2} \le K$ | $X \in \operatorname{subG}(2K^2)$ |

Both rows are used in practice. The proxy is better for sums, since the proxies of independent variables add without a factor (@thm:jll-subgaussian-sum). This is @eq:sgv-sum-mgf. The norm is better for operations that change the mean, such as products and absolute values, and it is a norm, so the triangle inequality holds without independence. For a Gaussian variable the first row is an equality. A round trip through both rows multiplies $\sigma$ by $\frac{4}{\sqrt{3}} \approx 2.3$, so do not go back and forth.

The next chapters use the norm and never the proxy. A reader who has not read C5 loses nothing.
