---
title: Numerical methods
---

The equation $x^3 = x + 1$ has one real root $p$, and no formula with square roots gives it in a form that a person can use. The integral $\int_1^2 dx/x$ is $\ln 2$, a number that we know by name but not by its digits. In both cases a computer gives digits: $p = 1.324717957244746$ and $\ln 2 = 0.6931471805599453$. This chapter asks how a program finds such digits, and how we can know that they are right. @fig:num-digits compares three methods for $p$ by the number of correct digits after each step.

::: figure fig:num-digits {fig=n1-newton-error-log width=0.8}
Correct digits $-\log_{10} \lvert x_n - p \rvert$ of three methods for the root $p$ of $x^3 = x + 1$, in `float64`. Bisection on $[1, 2]$ gains about $0.3$ digits in each step, and not in a regular way. The fixed point iteration $x_{n+1} = \sqrt[3]{x_n + 1}$ gains about $0.72$ digits in each step. Newton's method from $1.5$ doubles the number of correct digits in each step and reaches the 16 digits of `float64` after 5 steps.
:::

After a section on the numbers that a computer uses, the chapter proves the three speeds of the figure. Bisection gains one binary digit in each step, a fixed point iteration gains a fixed number of digits, and Newton's method doubles the number of correct digits near a simple root. The second half turns to integrals: the trapezoidal rule and Simpson's rule, and Richardson extrapolation, which combines two poor results into a much better one. Each method comes with a proved bound, a short Go program and its output.

## Goals

After this chapter you can:

- explain how `float64` stores a number and what the bound $\lvert \operatorname{fl}(x) - x \rvert \le u \lvert x \rvert$ says;
- tell linear from quadratic convergence, and count the steps that a method needs for a given accuracy;
- prove the contraction mapping theorem on an interval, with its error bounds;
- prove that Newton's method converges quadratically near a simple root, and recognize the cases where it fails;
- prove the error bounds of the trapezoidal rule and Simpson's rule, and choose the number of panels;
- improve a result with Richardson extrapolation, and build a Romberg table.

## Prerequisites

You need bisection (@alg:bisection) with its step count (@eq:int-bisection-steps), the intermediate value theorem (@thm:intermediate-value) and fixed points (@def:int-fixed-point), all from Chapter 6, and Heron's iteration (@alg:cpl-heron) and the geometric bound (@prop:cpl-geometric-steps) from Chapter 3. From Chapters 7 to 9 you need the derivative (@def:derivative), the mean value theorem (@thm:mean-value) and Taylor's theorem with the Lagrange remainder (@thm:taylor-lagrange). From Chapters 10 and 11 you need the Riemann integral (@def:riemann-integral), its properties (@thm:integral-properties), the fundamental theorem of calculus (@thm:ftc-first, @thm:ftc-second) and integration by parts (@thm:integration-by-parts). The function $\ln$ appears only in the exact values of test integrals; Chapter 16 defines it.
