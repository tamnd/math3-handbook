---
title: Summary
---

- A differential equation of first order is $y' = f(x, y)$ (@def:ode-first-order). An initial value problem adds the condition $y(x_0) = y_0$ (@def:solution-ivp). The direction field draws the slope $f(x, y)$ at each point, and the solutions are the curves that follow it.
- The solutions of $y' = ky$ are exactly $Ce^{kx}$ (@thm:exp-ode-unique). This gives exponential growth with the doubling time $(\ln 2)/k$, and decay with the half-life $(\ln 2)/|k|$.
- A separable equation $y' = g(x)h(y)$ with $h(y_0) \ne 0$ is solved by $\int_{y_0}^y dt/h(t) = \int_{x_0}^x g(t)\,dt$ (@prop:ode-separable). Constant solutions at the zeros of $h$ can be lost. The logistic equation $y' = ry(1 - y/K)$ has the S-shaped solutions @eq:ode-logistic-solution, which tend to $K$.
- A linear equation $y' + p(x)y = q(x)$ with continuous $p$ and $q$ has the integrating factor $e^{P}$, $P' = p$, and exactly one solution on the whole interval for each initial value (@thm:linear-first-order).
- The solutions of $y'' + y = 0$ are exactly $a \cos x + b \sin x$ with $a = y(0)$ and $b = y'(0)$ (@thm:sin-cos-ode). The energy $y^2 + (y')^2$ is constant, and uniqueness proves the addition formulas again.
- An initial value problem is equivalent to an integral equation (@lem:ode-integral-equation). If $f$ is continuous and satisfies a Lipschitz condition in $y$ (@def:lipschitz), the Picard iterates converge to the only solution on a short interval (@thm:picard-lindelof, @thm:gronwall). Without the Lipschitz condition, uniqueness can fail.
- Euler's method follows the direction field in steps of size $h$ (@def:euler-method, @alg:euler-method). Its error at a fixed point is at most $\frac{Kh}{2L}(e^{L(x - x_0)} - 1)$ (@prop:euler-method-error), so it has order 1. Heun's method (@alg:heun-method) averages two slopes and has order 2.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $y'$ | the derivative of the unknown function $y$ in an equation $y' = f(x, y)$ | @sec:ode-intro |
| $L$ | a Lipschitz constant of $f$ in $y$ | @sec:ode-picard |
| $\varphi_n$ | the Picard iterate number $n$ | @sec:ode-picard |
| $h$ | the step of Euler's and Heun's methods | @sec:ode-euler |
| $y_k$ | the approximation to $y(x_k)$ at $x_k = x_0 + kh$ | @sec:ode-euler |
