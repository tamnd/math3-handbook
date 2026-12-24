---
title: Summary
---

- Each entry of the table of antiderivatives has a reason, a derivative from Chapter 7 or Chapter 16 (@prop:tech-table). The linear rule, the rule for $g'/g$ and the rule for $g^r g'$ extend the table. The same integral can have antiderivatives that look different but differ by a constant.
- Each rational function is a polynomial plus a sum of simple parts $\frac{A}{(x - a)^k}$ and $\frac{Bx + C}{(x^2 + px + q)^k}$ (@thm:partial-fractions). So it has an antiderivative built from rational functions, $\ln$ and $\arctan$ (@cor:tech-rational-antiderivative). Divide first when the degree of the numerator is not smaller.
- The half-angle formulas integrate powers of $\sin$ and $\cos$. The substitution $x = \sin \theta$ removes $\sqrt{1 - x^2}$, and $x = \tan \theta$ removes $1 + x^2$. Check the sign of the square root.
- An improper integral is a limit of integrals over $[a, b]$ as $b \to \infty$, or as an end tends to a point where $f$ is unbounded (@def:improper-integral). With two improper ends, split and take two independent limits. $\int_1^\infty x^{-p}$ converges for $p > 1$, and $\int_0^1 x^{-p}$ converges for $p < 1$.
- For $0 \le f \le g$, convergence of $\int g$ gives convergence of $\int f$ (@prop:improper-comparison). Absolute convergence implies convergence (@prop:tech-absolute-convergence), but not conversely.
- Integral test: for $f \ge 0$ decreasing, $\sum f(k)$ and $\int_1^\infty f$ converge together, and the tail of the sum lies between two integrals (@thm:integral-test). It gives $H_n = \ln n + \gamma + \varepsilon_n$ with $\varepsilon_n \approx \frac{1}{2n}$ and Euler's constant $\gamma \approx 0.5772$ (@cor:euler-constant).
- $\int_{-\infty}^{\infty} e^{-x^2} \, dx = \sqrt \pi$ (@thm:gaussian-integral). The proof differentiates under the integral sign (@lem:tech-differentiate-under).
- The gamma function $\Gamma(x) = \int_0^\infty t^{x-1} e^{-t} \, dt$ satisfies $\Gamma(n + 1) = n!$ and $\Gamma(\tfrac12) = \sqrt \pi$ (@def:gamma-function, @prop:gamma-factorial).
- Wallis's product $\frac21 \cdot \frac23 \cdot \frac43 \cdot \frac45 \cdots = \frac\pi2$ comes from the integrals of $\sin^n$ (@thm:wallis-product). Stirling's formula $n! \sim \sqrt{2\pi n} \, (n/e)^n$ comes from trapezoids under $\ln$, with the constant from Wallis's product (@thm:stirling).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\int_{a}^{\infty} f$ | the improper integral of $f$ over $[a, \infty)$, the limit of the integrals over $[a, b]$ as $b \to \infty$ | @sec:tech-improper |
| $\gamma$ | Euler's constant, the limit of $H_n - \ln n$, about 0.5772 | @sec:tech-integral-test |
| $\Gamma(x)$ | the gamma function, the integral of $t^{x - 1} e^{-t}$ over $(0, \infty)$, with $\Gamma(n + 1) = n!$ | @sec:tech-gamma-stirling |
