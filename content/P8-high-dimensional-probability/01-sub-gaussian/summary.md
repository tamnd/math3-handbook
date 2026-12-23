---
title: Summary
---

- The sub-Gaussian norm $\lVert X \rVert_{\psi_2}$ is the least $s$ with $\mathbb{E}\exp(X^2/s^2) \le 2$ (@def:sgv-psi2). It is equivalent to a tail $2e^{-t^2/K^2}$, to moments $\lVert X \rVert_{L^p} \le K\sqrt{p}$ and, for mean 0, to $\mathbb{E}[e^{\lambda X}] \le e^{K^2\lambda^2}$ (@thm:sgv-equivalence).
- It is $\sqrt{8/3}$ for a standard Gaussian variable, $1/\sqrt{\log 2}$ for a random sign, and at most $M/\sqrt{\log 2}$ if $|X| \le M$ (@ex:sgv-norms). Centring costs at most the factor 2 (@prop:sgv-norm).
- For independent terms with mean 0 the squares of the norms add up to a factor $\frac{16}{3}$ (@prop:sgv-sum). The tail of the sum is at most $2\exp(-t^2/(4\sum_i K_i^2))$ (@thm:sgv-hoeffding), and all $L^p$ norms of the sum are comparable to $|a|$ (@thm:sgv-khinchin).
- The sub-exponential norm belongs to tails $e^{-t/K}$ (@def:sgv-psi1). There $\mathbb{E}[e^{\lambda X}] \le e^{K^2\lambda^2}$ holds for $|\lambda| \le \frac{1}{K}$ only (@prop:sgv-psi1). Squares and products of sub-Gaussian variables are sub-exponential (@lem:sgv-product).
- Bernstein's inequality has two regimes: $e^{-t^2/(4V)}$ up to $t = 2V/M$, and $e^{-t/(2M)}$ beyond (@thm:sgv-bernstein). For bounded terms it uses the variance (@thm:sgv-bernstein-bounded).
- Bennett's inequality has the function $h$ (@thm:sgv-bennett). It gives the right exponent for the Poisson law (@prop:sgv-poisson). The degrees of $G(n, p)$ are nearly equal if the mean degree is large against $\log n$ (@prop:sgv-degrees).
- The mean of the largest of $N$ variables is at most $\sigma\sqrt{2\log N}$ without independence (@prop:sgv-maximum), and at most $K\,\psi^{-1}(N)$ for an Orlicz norm (@prop:sgv-orlicz-maximum).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\lVert X \rVert_{\psi_2}$ | the sub-Gaussian norm of $X$ | @sec:sgv-psi2 |
| $C$, $c$ | a large and a small universal constant, which can change from line to line | @sec:sgv-psi2 |
| $\varepsilon$, $\varepsilon_i$ | random signs | @sec:sgv-examples |
| $g$, $g_i$ | standard Gaussian variables | @sec:sgv-examples |
| $\lVert X \rVert_{\psi_1}$ | the sub-exponential norm of $X$ | @sec:sgv-psi1 |
| $h(u)$ | $(1 + u)\log(1 + u) - u$ | @sec:sgv-bennett |
| $G(n, p)$ | the random graph on $n$ vertices with edge probability $p$ | @sec:sgv-bennett |
| $\lVert X \rVert_\psi$ | the Orlicz norm of $X$ for the function $\psi$ | @sec:sgv-maxima |
