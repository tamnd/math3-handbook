---
title: Summary
---

- $A \preceq B$ means that $B - A$ is positive semidefinite. The logarithm and $-A^{-1}$ keep this order (@thm:mci-log-monotone), and the square and the exponential function do not. The trace of $f(A)$ keeps it for each increasing $f$ (@prop:mci-trace-monotone).
- $\operatorname{tr} e^{A+B} \le \operatorname{tr}(e^A e^B)$ for symmetric matrices (@thm:mci-golden-thompson), but not for three factors.
- $\operatorname{tr} e^{H + \log A}$ is concave in $A$ (@thm:mci-lieb). So the means of the $e^{X_i}$ go inside the trace, for all summands at once (@thm:mci-master).
- The inequalities of Bernstein (@thm:mci-bernstein), Khinchin (@thm:mci-khinchin) and Chernoff (@thm:mci-chernoff) hold for matrices, with the dimension as a factor. The variance is the norm of $\sum_i \mathbb{E} X_i^2$.
- The mean of the norm is at most $\sigma \sqrt{2 \log(2n)} + \frac M3 \log(2n)$ (@cor:mci-expectation). Diagonal matrices can need the logarithm, and the full Gaussian matrix does not. The effective rank can replace $n$ in the tail (@thm:mci-intrinsic).
- Uses: the adjacency matrix of a random graph (@prop:mci-graph), a product from a sample of its terms (@prop:mci-product), and a matrix of low rank from some of its entries (@prop:mci-completion).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $f(A)$ | the matrix with the eigenvectors of $A$ and the eigenvalues $f(\lambda_i)$ | @sec:mci-opening |
| $A \preceq B$ | $B - A$ is positive semidefinite | @sec:mci-order |
| $D(A \Vert B)$ | the relative entropy of matrices | @sec:mci-lieb |
| $\sigma$ | the square root of the norm of $\sum_i \mathbb{E} X_i^2$, or of $\sum_i A_i^2$ for signs | @sec:mci-bernstein |
| $M$ | a bound for all norms $\lVert X_i \rVert$ | @sec:mci-bernstein |
| $\mu_+$, $\mu_-$ | the largest and the smallest eigenvalue of $\mathbb{E} S$ | @sec:mci-bernstein |
| $r(V)$ | the effective rank $\operatorname{tr} V/\lVert V \rVert$ | @sec:mci-logarithm |
