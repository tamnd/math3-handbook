---
title: Summary
---

- An integral is a mean $\theta = \pi(f)$. The crude estimator $\hat{\theta}_n$ converges almost surely when $\pi(\lvert f \rvert) < \infty$, and its mean square error is $\sigma^2/n$ when $\pi(f^2) < \infty$ (@prop:mcin-consistency). With a finite mean and an infinite variance the error can fall like $n^{-1/4}$, and the usual interval fails.
- The interval $\hat{\theta}_n \pm z s_n/\sqrt{n}$ has a coverage that tends to $1 - a$ (@thm:mcin-clt-interval). With a known $\sigma$ and a finite third moment, the coverage error is at most $6\rho/(\sigma^3 \sqrt{n})$ (@prop:mcin-berry-esseen).
- For a fixed $n$, Chebyshev's bound asks for $n$ of order $1/\delta$ and Hoeffding's bound for $n$ of order $\ln(1/\delta)$, but it needs a bounded $f$. The median of $k$ group means misses by more than $2\sigma/\sqrt{m}$ with probability at most $e^{-k/8}$, with only a variance (@prop:mcin-median-of-means).
- Compare estimators by the work-normalized variance $c\sigma_V^2$ (@prop:mcin-efficiency). A probability $p$ needs about $1/(p\varepsilon^2)$ samples for the relative error $\varepsilon$.
- Every deterministic rule with $n$ nodes has the error at least $c_d n^{-1/d}$ on the class $F_d$ (@thm:mcin-bakhvalov-lower). The midpoint rule reaches this order.
- Every linear random rule has the error at least $1/\sqrt{n}$ on the class $G_d$, and Monte Carlo reaches it (@prop:mcin-randomized-error).
- The rule of Chow and Robbins stops after about $z^2\sigma^2/\varepsilon^2$ samples with the right coverage in the limit (@thm:mcin-chow-robbins). The plain rule with $n_0 = 2$ fails.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\theta = \pi(f)$ | the integral of $f$ under the law $\pi$ | @sec:mcin-crude |
| $\hat{\theta}_n$ | the crude estimator from $n$ samples | @sec:mcin-crude |
| $\sigma$ | the standard deviation of $f$ under $\pi$, the square root of its variance | @sec:mcin-crude |
| $s_n^2$ | the sample variance of $f(X_1), \dots, f(X_n)$ | @sec:mcin-clt |
| $z$ | the normal quantile $\Phi^{-1}(1 - a/2)$ | @sec:mcin-clt |
| $\rho$ | the third absolute central moment of $f$ | @sec:mcin-clt |
| $c \sigma_V^2$ | the work-normalized variance | @sec:mcin-cost |
| $F_d$ | the functions on $[0, 1]^d$ with the Lipschitz constant 1 for the sup norm | @sec:mcin-dimension |
| $e(Q, F)$ | the worst-case error of a rule on a class | @sec:mcin-dimension |
| $c_d$ | the constant $2^{-3-1/d}/(d + 1)$ of Bakhvalov's bound | @sec:mcin-dimension |
| $C_\varepsilon$ | the sample size $z^2\sigma^2/\varepsilon^2$ for a known $\sigma$ | @sec:mcin-sequential |
| $e_{\mathrm{ran}}(Q, F)$ | the worst-case root mean square error of a random rule | @sec:mcin-randomized |
| $G_d$ | the functions on $[0, 1]^d$ with variance at most 1 | @sec:mcin-randomized |
