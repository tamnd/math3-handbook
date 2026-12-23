---
title: Summary
---

- For a sub-Gaussian vector a sample of the order of the dimension is enough to find the covariance matrix with a fixed relative accuracy (@thm:aps-covariance). For Gaussian vectors a smaller order is not enough (@prop:aps-covariance-lower).
- For a bounded vector the order is $n \log n$ in the worst case (@thm:aps-covariance-general), and the scaled basis needs the logarithm (@ex:aps-basis).
- The first principal component is found up to the error of $\Sigma_N$ divided by the gap (@prop:aps-components).
- The effective rank replaces the dimension if the spread is in few directions (@thm:aps-effective-rank).
- A vector is recovered exactly when the kernel of $A$ meets its descent cone only in $0$ (@prop:aps-kernel). For a Gaussian $A$ a little more than $w(T)^2$ measurements are enough (@thm:aps-escape-recovery).
- For $s$-sparse vectors $w(T)^2$ is at most about $2s \log(n/s)$ (@lem:aps-descent-width), and for matrices of rank $r$ it is at most $3r(n_1 + n_2 - r)$ (@prop:aps-low-rank).
- A random matrix with about $s \log(en/s)$ rows, up to a constant, almost keeps the length of all $s$-sparse vectors (@thm:aps-isometry). Then one matrix recovers all of them (@thm:aps-isometry-recovery).
- A random section of codimension $m$ of a bounded set has a mean diameter of the order $w(T)/\sqrt m$ at most (@thm:aps-section), and this bounds the error with noise (@cor:aps-noise).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\Sigma$ | the matrix of the second moments | @sec:aps-opening |
| $\Sigma_N$ | the estimate of $\Sigma$ from a sample of $N$ points | @sec:aps-opening |
| $K$ | a bound for the tails of the projections, or for the length, of $X$ | @sec:aps-covariance |
| $r(\Sigma)$ | the effective rank, $\operatorname{tr} \Sigma / \lVert \Sigma \rVert$ | @sec:aps-general |
| $\gamma$ | the gap between the first two eigenvalues | @sec:aps-components |
| $D_x$ | the descent cone of a norm at $x$ | @sec:aps-recovery |
| $\Delta_A(T)$ | the largest distance of two points of $T$ with the same measurements | @sec:aps-noise |
| $\lVert X \rVert_*$ | the nuclear norm, the sum of the singular values | @sec:aps-low-rank |
| $\operatorname{sd}(D)$ | the statistical dimension of a cone | @sec:aps-low-rank |
