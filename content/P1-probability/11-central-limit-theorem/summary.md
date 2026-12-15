---
title: Summary
---

- For i.i.d. variables with the mean $\mu$ and the variance $\sigma^2 \in (0, \infty)$, the standardized sum $Z_n = \frac{S_n - n\mu}{\sigma\sqrt n}$ has the mean 0 and the variance 1 (@def:standardized-sum).
- The central limit theorem: $Z_n$ converges in distribution to a standard normal variable, so $\mathbb{P}(Z_n \le x) \to \Phi(x)$ for each $x$, uniformly in $x$ (@thm:clt). Only $\mu$ and $\sigma$ of the law of one summand matter.
- Convergence in distribution asks for $F_n(x) \to F(x)$ only where $F$ is continuous. With a continuous limit it is uniform (@prop:clt-polya), and affine changes $a_n Z_n + b_n$ with $a_n \to a > 0$ and $b_n \to b$ keep it (@prop:clt-affine).
- The theorem of de Moivre and Laplace: for the binomial law, $\mathbb{P}(S_n = k) \approx \frac{1}{\sqrt{npq}} \varphi(x_k)$ uniformly for $|x_k| \le A$. The proof is Stirling's formula, and the linear terms of the expansion cancel (@thm:de-moivre-laplace). A Galton board shows it (@alg:galton-board).
- If $M_{Z_n}(t) \to M_Z(t)$ near 0, then $Z_n \xrightarrow{d} Z$ (@thm:mgf-continuity). With $M_Y(s) = 1 + \frac{s^2}{2} + o(s^2)$ and $(1 + \frac{c_n}{n})^n \to e^c$, this proves the theorem for laws with an mgf (@thm:clt-mgf, @lem:clt-exp-limit). The general proof uses characteristic functions.
- Lindeberg's condition extends the theorem to independent summands with different laws, when no single summand is a large part of the variance. With an infinite variance, as for the Cauchy law, the theorem fails.
- In practice: $\mathbb{P}(a \le S \le b)$ for an integer variable is best approximated with the continuity correction, at $a - \frac12$ and $b + \frac12$ (@prop:normal-approximation-binomial). The interval $\overline{X}_n \pm 1.96 \frac{s_n}{\sqrt n}$ is a confidence interval with the asymptotic level $0.95$ (@def:confidence-interval).
- The Berry-Esseen bound: $\sup_x |\mathbb{P}(Z_n \le x) - \Phi(x)| \le \frac{0.4748 \rho}{\sigma^3\sqrt n}$, with $\rho = \mathbb{E}|X_1 - \mu|^3$ (@prop:berry-esseen). The rate $\frac{1}{\sqrt n}$ is sharp for laws on a lattice. Skewed laws need a large $n$, especially in the tails.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $Z_n$ | the standardized sum $\frac{S_n - n\mu}{\sigma\sqrt n}$ of the first $n$ variables | @sec:clt-statement |
