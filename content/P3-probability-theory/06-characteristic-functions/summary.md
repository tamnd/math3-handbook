---
title: Summary
---

- The characteristic function $\varphi_X(t) = \mathbb{E}[e^{itX}]$ exists for each law (@def:chf-characteristic). It has $\varphi(0) = 1$ and $\lvert \varphi \rvert \le 1$, it is uniformly continuous, and $\varphi_{aX + b}(t) = e^{itb} \varphi_X(at)$ (@prop:chf-basic). Independent sums multiply characteristic functions (@prop:chf-sum).
- The table of @prop:chf-table gives the Bernoulli, binomial, Poisson, uniform, exponential, normal and Cauchy laws. Empirical characteristic functions of samples agree with it to about $1/\sqrt{n}$ (@alg:chf-empirical).
- The inversion formula (@thm:chf-inversion) recovers $\mu((a, b)) + \frac12 \mu(\{a\}) + \frac12 \mu(\{b\})$ from $\varphi$, so the characteristic function fixes the law (@thm:chf-uniqueness). An integrable $\varphi$ gives a continuous density (@prop:chf-density), and the atoms are means of $e^{-ita} \varphi(t)$ (@prop:chf-atoms).
- The Taylor bound $\lvert e^{ix} - \sum_{k \le n} (ix)^k/k! \rvert \le \min(\lvert x \rvert^{n+1}/(n + 1)!, 2 \lvert x \rvert^n/n!)$ (@prop:chf-taylor-bound) gives $\varphi^{(k)}(0) = i^k \mathbb{E} X^k$ and an expansion with a controlled error when $\mathbb{E} \lvert X \rvert^n < \infty$ (@thm:chf-moments). With the mean $0$ and the variance $\sigma^2$, $\varphi(t) = 1 - \sigma^2 t^2/2 + o(t^2)$ (@cor:chf-second-order).
- The tail bound $\mathbb{P}(\lvert X \rvert > 2/u) \le \frac1u \int_{-u}^{u} (1 - \varphi)$ (@prop:chf-tail-bound) turns continuity at $0$ into tightness. Lévy's continuity theorem (@thm:chf-levy-continuity): if $\varphi_n \to g$ at each point and $g$ is continuous at $0$, then $g$ is a characteristic function and the laws converge weakly. The laws $N(0, n)$ show that continuity at $0$ is needed.
- A finite mgf near $0$ makes $\varphi$ the sum of its Taylor series near each point, so the mgf fixes the law (@prop:chf-mgf-uniqueness), and convergence of mgfs gives convergence in law (@prop:chf-mgf-continuity). The lognormal law and its twin have the same moments and different laws.
- The central limit theorem holds for each law with a finite positive variance (@thm:chf-clt), by @lem:chf-power-gap and the second-order expansion. Binomial laws with $np_n \to \lambda$ tend to the Poisson law (@prop:chf-poisson-limit).
- For random vectors, $\varphi_X(t) = \mathbb{E} e^{i \langle t, X \rangle}$ fixes the law and detects independence (@prop:chf-vector-uniqueness). The Cramér-Wold device (@thm:chf-cramer-wold): vectors converge in law if and only if all their projections do. Characteristic functions are the continuous positive definite functions with $\varphi(0) = 1$ (@prop:chf-bochner), and mixtures of triangles are characteristic functions (@prop:chf-polya), which includes $e^{-\lvert t \rvert}$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\varphi_X$, $\varphi_\mu$ | the characteristic function of $X$ or of the law $\mu$ | @sec:chf-definition |
| $\overline{z}$ | the complex conjugate of $z$ | @sec:chf-why |
| $\operatorname{sgn}(\theta)$ | the sign of $\theta$: $1$, $0$ or $-1$ | @sec:chf-inversion |
| $S(T)$ | the sine integral $\int_0^T \frac{\sin x}{x} \, dx$ | @sec:chf-inversion |
| $R_n(x)$ | the error $e^{ix} - \sum_{k \le n} (ix)^k / k!$ | @sec:chf-moments |
| $(x)_+$ | $\max(x, 0)$ | @sec:chf-vectors |
| $\langle t, X \rangle$ | the projection $t_1 X_1 + \cdots + t_d X_d$ | @sec:chf-vectors |
