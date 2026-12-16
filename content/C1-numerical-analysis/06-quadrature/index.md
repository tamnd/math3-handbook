---
title: Numerical differentiation and quadrature
---

A derivative is a limit and an integral is a limit, and a computer can only evaluate a function at finitely many points. This chapter turns the two limits into finite formulas and asks how accurate they are. @fig:qdr-opening shows the first surprise. The forward difference $(f(x + h) - f(x))/h$ approaches $f'(x)$ as $h$ falls, but only down to $h \approx 10^{-8}$. Below that the error grows again, because two close values of $f$ are subtracted and the rounding errors of Chapter 1 are divided by $h$.

::: figure fig:qdr-opening {fig=c1-qdr-opening width=0.95}
The error of three approximations of the derivative of $e^{x}$ at $x = 1$, against the step $h$, in double precision. The forward difference (black) is best near $h = 10^{-8}$, with an error near $10^{-8}$. The central difference (dashed) is best near $h = 10^{-5}$, with an error near $10^{-10}$. For smaller $h$ both errors grow like $u/h$. The complex step (accent) has no subtraction: its error falls like $h^{2}$ until it reaches the rounding level, and it stays there. Errors that are exactly 0 are drawn at $10^{-16}$.
:::

Integration is better behaved: a weighted sum of values has no subtraction of close numbers when the weights are positive. Here the questions are how to place the points and choose the weights. Equally spaced points give the Newton-Cotes formulas, which fail for high orders like the equispaced interpolants of Chapter 3. Free points give Gaussian quadrature, and Chebyshev points give Clenshaw-Curtis quadrature. Adaptive methods spend the values where the integrand needs them.

The programs are in `examples/C1/quad/`, and each figure is drawn by a program in `figs/C1/` that checks its numbers.

## Goals

After this chapter you can:

- derive finite difference formulas, choose the step, and use the complex step;
- find the weights and the degree of exactness of an interpolatory rule, and explain why high order Newton-Cotes rules are unstable;
- write the error of a rule with its Peano kernel, and get the exact constants of the trapezoidal and Simpson rules;
- prove the Euler-Maclaurin formula and use it to explain Romberg's method and the trapezoidal rule for periodic functions;
- construct Gauss rules, prove their exactness, positivity, error formula and convergence, and compute them from the Jacobi matrix;
- compute Clenshaw-Curtis rules with the FFT and compare them with Gauss rules;
- write an adaptive Simpson program, and recognize the integrals that defeat it.

## Prerequisites

From N1 you need the [[trapezoidal-rule|trapezoidal rule]] and [[simpson-rule|Simpson's rule]] with their errors (@thm:trapezoidal-error, @thm:simpson-error), [[richardson-extrapolation|Richardson extrapolation]] and [[romberg-method|Romberg's method]] (@alg:romberg), and Taylor's theorem with the [[taylor-remainder|remainder]] (@thm:taylor-lagrange). Chapter 1 gives the [[unit-roundoff|unit roundoff]] $u$ (@def:flp-unit-roundoff) and [[catastrophic-cancellation|cancellation]]. Chapter 3 gives the error of interpolation (@thm:itp-error) and [[hermite-interpolation|Hermite interpolation]] (@thm:itp-hermite). Chapter 4 gives [[orthogonal-polynomial|orthogonal polynomials]] (@def:bap-orthogonal-polynomials), their [[three-term-recurrence|three-term recurrence]] (@thm:bap-three-term) and the Chebyshev coefficients (@eq:bap-coeff-sum). Chapter 5 gives the [[discrete-cosine-transform|discrete cosine transform]] (@def:tgi-dct) and the trapezoidal rule for periodic functions (@prop:tgi-trapezoid-periodic).
