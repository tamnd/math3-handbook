---
title: Summary
---

- A Laurent series $\sum_{n \in \mathbb{Z}} c_n (z - a)^n$ converges on an annulus $A(a; r, R)$, and its sum is holomorphic there (@def:laur-laurent-series).
- Each holomorphic function on an annulus is the sum of one Laurent series, with $c_n = \frac{1}{2\pi i} \oint f(\zeta) (\zeta - a)^{-n-1} d\zeta$ (@thm:laur-laurent, @prop:laur-uniqueness). The coefficients satisfy $|c_n| \le M(\rho) \rho^{-n}$ (@prop:laur-coefficients).
- Laurent series come from known series (@ex:laur-three-annuli). The Bernoulli numbers are the coefficients of $z/(e^z - 1)$, and they give the series of $\cot z$ (@prop:laur-bernoulli). @alg:laur-coefficients computes coefficients from values on a circle.
- An isolated singularity is removable, a pole or essential, as the principal part is $0$, finite or infinite (@def:laur-removable, @def:laur-pole, @def:laur-essential). It is removable when $f$ is bounded near it (@thm:laur-riemann-removable).
- At a pole of order $m$, $f = g/(z - a)^m$ with $g(a) \ne 0$, and $|f| \to \infty$ (@thm:laur-pole-order). Poles of $f$ are zeros of $1/f$ of the same order (@prop:laur-reciprocal).
- Near an essential singularity the values are dense in $\mathbb{C}$ (@thm:laur-casorati-weierstrass), and by Picard they omit at most one value (@thm:laur-picard).
- At $\infty$ the roles of positive and negative powers change (@def:laur-infinity). An entire function with a pole at $\infty$ is a polynomial (@thm:laur-entire-polynomial), and a meromorphic function on the sphere is rational (@thm:laur-rational).
- A rational function is a polynomial plus its principal parts (@cor:laur-partial-fractions).
