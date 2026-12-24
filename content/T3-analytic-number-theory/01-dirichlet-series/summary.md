---
title: Summary
---

- Partial summation changes a sum $\sum a_n f(n)$ into an integral with $A(x) = \sum_{n \le x} a_n$ (@thm:ands-partial-summation).
- A Dirichlet series converges in a half-plane $\sigma > \sigma_c$, uniformly in each angle with its vertex at a point of convergence (@thm:ands-convergence). It converges absolutely for $\sigma > \sigma_a$, and $\sigma_c \le \sigma_a \le \sigma_c + 1$ (@prop:ands-abscissas).
- For $\sigma > \max(0, \sigma_c)$ the function is $s \int_1^\infty A(x) x^{-s-1}\, dx$ (@prop:ands-integral-formula).
- A function has at most one Dirichlet series (@thm:ands-uniqueness). A product of functions belongs to the convolution (@thm:ands-product), and a multiplicative function has an Euler product (@thm:ands-euler-product).
- The series of $\mu$ is $\frac{1}{\zeta(s)}$, and the series of $\Lambda$ is $-\frac{\zeta'(s)}{\zeta(s)}$ (@prop:ands-first-series).
- With coefficients $\ge 0$ there is a singularity at the real point $\sigma_c$ (@thm:ands-landau), and the same holds for integrals (@cor:ands-landau-integral).
- If $f = \mathbf{1} * g$ and $\sum \frac{\lvert g(n) \rvert}{n}$ converges, then $f$ has the mean value $\sum \frac{g(n)}{n}$ (@thm:ands-mean-value).
- The hyperbola method (@lem:ands-hyperbola) gives $D(x) = x \log x + (2\gamma - 1)x + O(\sqrt x)$ (@thm:ands-divisor).
- By Mertens $\sum_{p \le x} \frac1p = \log \log x + B + O(\frac{1}{\log x})$, and $\prod_{p \le x} (1 - \frac1p) \sim \frac{e^{-\gamma}}{\log x}$ (@thm:ands-mertens).
- The lower limit of $\frac{\varphi(n) \log \log n}{n}$ is $e^{-\gamma}$ (@prop:ands-phi-minimal).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $f \sim g$ | $f$ is asymptotic to $g$, the quotient $f(x)/g(x)$ tends to 1 as $x$ tends to infinity | @sec:ands-partial-summation |
| $\sigma_c$ | the abscissa of convergence of a Dirichlet series | @sec:ands-convergence |
| $\sigma_a$ | the abscissa of absolute convergence of a Dirichlet series | @sec:ands-convergence |
| $B$ | the constant of Mertens, the limit of the sum of $1/p$ over $p$ at most $x$ minus $\log \log x$ | @sec:ands-mertens |
| $M(x)$ | the sum of the Möbius function $\mu(n)$ over $n$ at most $x$ | @sec:ands-computing |
