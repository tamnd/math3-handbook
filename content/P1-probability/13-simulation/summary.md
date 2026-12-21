---
title: Summary
---

- A pseudorandom generator is a finite state machine whose outputs imitate independent uniform numbers (@def:pseudorandom-generator). Its period is at most the number of its states (@prop:sim-period). Go uses PCG and ChaCha8, and a fixed seed makes a run reproducible.
- The inverse transform: if $U$ is uniform on $(0, 1)$, then $F^{-1}(U)$ has the distribution function $F$. If $F$ is continuous and $X$ has the law $F$, then $F(X)$ is uniform (@thm:inverse-transform).
- A finite law can be sampled by a search in the table of its partial sums. An alias table of $n$ columns, each with at most two values, samples it in constant time (@def:alias-table, @prop:alias-correct, @alg:alias-method).
- Rejection sampling: if $f \le M g$, propose $Y \sim g$ and accept it with the probability $f(Y)/(M g(Y))$. The output has the density $f$, and the number of rounds is geometric with the mean $M$ (@thm:rejection-correct). The method needs $f$ only up to a constant.
- The Box-Muller transform makes two independent standard normal numbers from two uniform numbers (@thm:box-muller). The polar method avoids the sine and the cosine by rejection from the square into the disk.
- The Monte Carlo estimator is unbiased, converges by the strong law, and has the standard error $\sigma/\sqrt n$, estimated by $s/\sqrt n$ (@def:monte-carlo-estimator, @thm:monte-carlo-error). Antithetic pairs reduce the variance for a monotone $h$ (@prop:sim-antithetic), and a control variate with a known mean removes the fraction $\rho_{hc}^2$ of it (@eq:sim-control).
- The Metropolis algorithm proposes a symmetric step and accepts it with the probability $\min(1, \pi(j)/\pi(i))$. The target $\pi$ satisfies detailed balance and is stationary (@thm:metropolis-stationary), so the ergodic theorem makes long run averages converge. The states are dependent, and batch means give honest error bars.
- The chi-squared statistic has the mean $k - 1$ (@prop:sim-chi-squared-mean) and tends to the law $\chi^2(k - 1)$. The Kolmogorov-Smirnov distance $D_n$ has the same law for every continuous $F$ (@prop:sim-ks-free), and the test rejects at the level $0.05$ when $D_n > 1.36/\sqrt n$. RANDU puts its triples on 15 planes (@eq:sim-randu-planes). Passing tests is evidence and not a proof.
