---
title: Summary
---

- Two formulas for the variance that agree in exact arithmetic differ widely in floating point. Welford's update is stable, and the condition number $\kappa$ of the data tells how hard the problem is (@prop:bks-welford, @alg:bks-variance, @eq:bks-variance-kappa).
- Every operation obeys $\operatorname{fl}(x \operatorname{op} y) = (x \operatorname{op} y)(1 + \delta)$ with $\lvert \delta \rvert \le u$ when there is no overflow or underflow, in double, single, half precision and bfloat16, and an FMA rounds once (@eq:bks-model, @alg:bks-half, @eq:bks-fma). Products of such factors are $1 + \theta_n$ with $\lvert \theta_n \rvert \le \gamma_n$ (@eq:bks-gamma, @lem:bks-gamma-rules).
- An inner product in any order has the error at most $\gamma_n \lvert x \rvert^{\mathsf T} \lvert y \rvert$, and by pairs $\gamma_{\lceil \log_2 n \rceil + 1}$ (@prop:bks-dot-order). A matrix product satisfies $\lvert C - \hat{C} \rvert \le \gamma_n \lvert A \rvert \, \lvert B \rvert$ (@thm:bks-matmul). Strassen's method has only a normwise bound, which grows with the depth of the recursion (@prop:bks-strassen).
- Forward stable and mixed forward-backward stable are weaker than backward stable (@def:bks-mixed-stable). A backward error $\varepsilon$ gives the forward error $\kappa \varepsilon$ to first order (@thm:bks-forward-from-backward). The outer product is mixed stable but not backward stable (@prop:bks-outer-product).
- The normwise backward error of an approximate solution is $\lVert r \rVert / (\lVert E \rVert \, \lVert y \rVert + \lVert f \rVert)$ (@def:bks-normwise-backward-error, @thm:bks-rigal-gaches). The componentwise one is $\max_i \lvert r_i \rvert / (E \lvert y \rvert + f)_i$ (@def:bks-componentwise-backward-error, @thm:bks-oettli-prager). Both cost one residual (@alg:bks-backward-error).
- Substitution has the componentwise backward error $\gamma_n$, so its relative forward error is at most $\gamma_n \operatorname{cond}(T, x)/(1 - \gamma_n \operatorname{cond}(T))$ when $\gamma_n \operatorname{cond}(T) < 1$, and $\operatorname{cond}(T, x)$ can be small when $\kappa(T)$ is huge (@eq:bks-triangular-backward, @prop:bks-triangular-componentwise).
- A running error bound is computed along with the result (@def:bks-running-bound, @prop:bks-running-dot). With random rounding errors the constant $n$ becomes about $\sqrt n$ (@prop:bks-probabilistic). In low precision, sums stagnate with rounding to nearest, and stochastic rounding removes the bias (@fig:bks-stochastic).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\theta_n$ | any number with $\lvert \theta_n \rvert \le \gamma_n$ that is a product of $n$ factors $(1 + \delta_i)^{\pm 1}$ minus 1 | @sec:bks-model |
| $\eta(y)$ | the normwise backward error $\eta_{A, b}(y)$ of an approximate solution $y$ of $Ax = b$, and $\eta_{E, f}(y)$ with the tolerances $E$ and $f$ | @sec:bks-backward-error |
| $\omega(y)$ | the componentwise backward error $\omega_{\lvert A \rvert, \lvert b \rvert}(y)$ of an approximate solution $y$, and $\omega_{E, f}(y)$ with the tolerances $E$ and $f$ | @sec:bks-backward-error |
