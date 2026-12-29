---
title: Summary
---

- For a linear form, $\mathbb{E}[\ell^4] = 3 \, \mathbb{E}[\ell^2]^2 - 2 \sum_i a_i^4$ (@eq:hypc-linear). The lemma of Bonami: every real $f$ of degree at most $k$ has $\mathbb{E}[f^4] \le 9^k \, \mathbb{E}[f^2]^2$ (@lem:hypc-bonami). So a nonzero $f$ of degree $k$ has $\lvert f \rvert > \frac{1}{2} \lVert f \rVert_2$ with probability at least $\frac{9}{16} \cdot 9^{-k}$ (@cor:hypc-anticoncentration).
- For $\rho = 1/\sqrt{3}$ the noise operator maps $L^2$ into $L^4$ and $L^{4/3}$ into $L^2$ without growth of the norm (@thm:hypc-two-four).
- The two-point inequality: on one bit, $\lVert a + \rho b x \rVert_q \le \lVert a + b x \rVert_p$ for $1 < p < q$ and $0 \le \rho \le \rho^* = \sqrt{(p - 1)/(q - 1)}$, and no larger $\rho$ works (@thm:hypc-two-point).
- Bounds of the form $\lVert T u \rVert_q \le \lVert u \rVert_p$ with $p \le q$ pass to tensor products, by Minkowski's inequality with the exponent $q/p \ge 1$ (@prop:hypc-tensor). This gives the hypercontractive inequality $\lVert T_\rho f \rVert_q \le \lVert f \rVert_p$ for all real $f$ on $n$ bits and $1 < p \le q < \infty$, and its form with two functions (@thm:hypc-main).
- A real $f$ of degree at most $k$ has $\lVert f \rVert_q \le (q - 1)^{k/2} \lVert f \rVert_2$ for $q \ge 2$, $\lVert f \rVert_2 \le (p - 1)^{-k/2} \lVert f \rVert_p$ for $1 < p \le 2$ and $\lVert f \rVert_2 \le e^k \lVert f \rVert_1$ (@prop:hypc-norms). Its tails beyond $t \lVert f \rVert_2$ are at most $\exp(-\frac{k}{2e} t^{2/k})$ for $t \ge (2e)^{k/2}$ (@prop:hypc-tail).
- A set of measure $\alpha$ has $\Pr[x \in A, \ y \in A] \le \alpha^{2/(1 + \rho)}$ for a $\rho$-correlated pair (@prop:hypc-small-set). For $\alpha \le e^{-k/2}$ its weight up to level $k$ is at most $(\frac{2e}{k} \ln \frac{1}{\alpha})^k \alpha^2$ (@prop:hypc-level-k).
- The theorem of Friedgut, Kalai and Naor: a Boolean $f$ with $W^1[f] \ge 1 - \varepsilon$ agrees with some $\pm x_i$ except with probability at most $14 \varepsilon$ (@thm:hypc-fkn). With @prop:nstb-robust, a rule for three candidates that is rational with probability $1 - \varepsilon$ is $63 \varepsilon$-close to $\pm x_i$ (@cor:hypc-robust-arrow).
- For independent variables with mean $0$, variance $1$ and least probability $\lambda$ of a value, the lemma of Bonami holds with $9/\lambda$ in place of $9$. It holds with $9$ itself if $\mathbb{E}[X_i^3] = 0$ and $\mathbb{E}[X_i^4] \le 9$ (@prop:hypc-biased). The noise $\rho = \lambda^{1/4}/2$ maps $L^2$ into $L^4$ and $L^{4/3}$ into $L^2$ without growth of the norm (@prop:hypc-biased-noise).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\lVert f \rVert_p$ | the $p$-norm $(\mathbb{E} \lvert f(x) \rvert^p)^{1/p}$ for the uniform measure on the cube | @sec:hypc-opening |
| $\rho^*$ | the largest correlation $\sqrt{(p - 1)/(q - 1)}$ for which $T_\rho$ maps $L^p$ into $L^q$ on the cube | @sec:hypc-two-point |
| $p'$ | the conjugate exponent $p/(p - 1)$ | @sec:hypc-two-point |
| $W^{\le k}[f]$ | the Fourier weight of $f$ at the levels $0$ to $k$ | @sec:hypc-consequences |
| $\lambda$ | the smallest probability of a value of a random variable | @sec:hypc-biased |
| $X^S$ | the product $\prod_{i \in S} X_i$ of independent variables | @sec:hypc-biased |
