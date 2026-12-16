---
title: Summary
---

- Bisection halves a bracket in each step. Regula falsi takes the zero of the chord, keeps one end fixed for a convex function, and converges linearly with the rate @eq:nle-falsi-rate (@prop:nle-regula-falsi-linear); the Illinois method removes the fixed end.
- A fixed point iteration with $g'(p) = \dots = g^{(q - 1)}(p) = 0 \ne g^{(q)}(p)$ has the order $q$ and the asymptotic error constant $\lvert g^{(q)}(p) \rvert / q!$ (@def:nle-superlinear, @thm:nle-fixed-point-order).
- Aitken's $\Delta^2$ process makes a linear sequence converge faster (@prop:nle-aitken), and Steffensen's method has order 2 without derivatives (@thm:nle-steffensen).
- Newton's method satisfies $e_{n + 1} = f''(\xi_n) e_n^2 / (2 f'(x_n))$ (@thm:nle-newton-local), converges monotonically under Fourier's sign conditions (@prop:nle-newton-convex), and is linear with the rate $(m - 1)/m$ at a root of multiplicity $m$ (@prop:nle-multiple-root).
- The secant method has the order $\phi$ (@thm:nle-secant-order) and beats Newton's method when $f'$ costs more than $0.44$ of $f$ (@eq:nle-cost).
- Brent's method keeps a bracket and chooses between bisection, the secant method and inverse quadratic interpolation (@eq:nle-iqi); it is never much slower than bisection.
- Newton's method with Horner's method finds the roots of a polynomial one at a time; forward deflation is stable when the small roots go first (@eq:nle-deflate).
- A contraction of $\mathbb{R}^n$ in some norm has one fixed point (@prop:nle-contraction-rn). Newton's method for systems solves @eq:nle-newton-system at each step and converges quadratically near a root with an invertible Jacobian (@thm:nle-newton-system).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\hat{x}_{n}$ | the Aitken value of $x_n, x_{n + 1}, x_{n + 2}$ | @sec:nle-fixed-point |
| $\phi$ | the golden ratio $(1 + \sqrt{5})/2$, the order of the secant method | @sec:nle-secant |
| $J_{\mathbf{f}}(\mathbf{x})$ | the Jacobian matrix of $\mathbf{f}$ at $\mathbf{x}$ | @sec:nle-systems |
