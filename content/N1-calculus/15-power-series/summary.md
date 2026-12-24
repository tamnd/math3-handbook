---
title: Summary
---

- A power series $\sum c_n (x - a)^n$ converges absolutely inside a radius $R$ and diverges outside it (@def:radius-of-convergence, @prop:ps-radius). Each end point needs its own test.
- The radius is $R = 1/\limsup \sqrt[n]{|c_n|}$ (@thm:cauchy-hadamard), and $R = \lim |c_n/c_{n+1}|$ when this limit exists (@prop:ps-ratio-radius).
- On each closed interval $[a - r, a + r]$ with $r < R$ the series converges uniformly, so its sum is continuous on the open interval of convergence (@thm:ps-uniform).
- A power series can be differentiated and integrated term by term inside its radius, and the new series have the same radius (@thm:power-series-differentiable, @prop:ps-integrate). The sum is smooth, and $c_n = f^{(n)}(a)/n!$ (@cor:ps-smooth), so the coefficients are unique.
- The Taylor series of a smooth $f$ at $a$ is $\sum f^{(n)}(a)(x - a)^n/n!$ (@def:taylor-series). It converges to $f$ when the derivatives grow at most like $M K^n$ (@thm:taylor-series-converges). A smooth function need not be analytic: $e^{-1/x^2}$ has the Taylor series 0 at 0 (@ex:ps-flat).
- For a rational $\alpha$ and $|x| < 1$, $(1 + x)^\alpha = \sum \binom{\alpha}{n} x^n$ (@thm:binomial-series). It computes roots fast, as $\sqrt 2 = \frac75 \sqrt{1 + 1/49}$.
- If $\sum c_n$ converges, then $\sum c_n x^n \to \sum c_n$ as $x \to 1^-$ (@thm:abel). So $1 - \frac12 + \frac13 - \cdots = \ln 2$ and $1 - \frac13 + \frac15 - \cdots = \frac{\pi}{4}$. The converse is false.
- Machin's formula and integer arithmetic with a proved error bound give 1000 digits of $\pi$ with 934 terms (@alg:machin, @prop:ps-machin-correct).
- Inside the smaller radius, the product of two power series is the power series with the Cauchy product coefficients (@prop:ps-product), and the coefficients of $1/g$ follow from @eq:ps-reciprocal.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\binom{\alpha}{n}$ | the binomial coefficient of a real number $\alpha$ and an integer $n \ge 0$ | @sec:ps-binomial |
