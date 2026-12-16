---
title: Summary
---

- A power series $\sum a_n (z - c)^n$ converges absolutely on its disc of convergence $|z - c| < R$, with $1/R = \limsup |a_n|^{1/n}$ (@thm:cps-cauchy-hadamard). On the circle anything can happen (@ex:cps-boundary).
- The sum of a power series is holomorphic in its disc, and $a_n = f^{(n)}(c)/n!$ (@thm:cps-holomorphic, @prop:cps-coefficients).
- The exponential satisfies $e^{z + w} = e^z e^w$ and $e^{x + iy} = e^x(\cos y + i \sin y)$. Its periods are $2\pi i \mathbb{Z}$ (@thm:cps-exp-add, @prop:cps-euler-formula, @thm:cps-exp-periodic). @alg:cps-exp computes it for large $|z|$.
- The complex sine and cosine have only real zeros (@prop:cps-trig-zeros).
- Two branches of the logarithm on a region differ by $2\pi i k$, and $L'(z) = 1/z$ (@thm:cps-branches). The principal logarithm lives on the slit plane, and no branch exists on $\mathbb{C} \setminus \{0\}$ (@prop:cps-no-global-log).
- Powers are $z^a = e^{a L(z)}$ for a branch $L$, and $(1 + z)^a = \sum \binom{a}{n} z^n$ for $|z| < 1$ (@def:cps-power, @prop:cps-binomial).
- A power series is analytic in its disc (@thm:cps-recentering), and analytic functions are holomorphic (@cor:cps-analytic-holomorphic).
