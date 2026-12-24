---
title: Floating point arithmetic and rounding error
---

A computer keeps a finite set of numbers with a fixed number of binary digits, and replaces every other real number by a near one from this set. @fig:flp-opening shows such a set for a toy format with three binary digits.

::: figure fig:flp-opening {fig=c1-flp-opening width=0.95}
The positive numbers of a toy floating point system with base 2, three binary digits and the exponents $-1, 0, 1, 2$. The gap doubles from one interval $[2^e, 2^{e + 1})$ to the next. The hollow points below $1/2$ are the subnormal numbers. The arrows show rounding to nearest: $2.7$ goes to $2.5$, and the tie $5.5$ goes to $6$, whose last binary digit is even.
:::

Every numerical method runs on such numbers, so every result carries rounding errors. One rounding changes a number by at most about one part in $10^{16}$, but some computations make the errors grow until no correct digit is left. This chapter proves one model for the error of each operation, bounds the errors of sums and polynomials, and shows how cancellation and unstable recurrences destroy accuracy. The condition number of a problem and the backward error of a method then tell which of the two is to blame.

The algorithm blocks of this volume count from 1 and the Go programs from 0. The programs are in `examples/C1/`, and each figure is drawn by a program in `figs/C1/` that checks its numbers.

## Goals

After this chapter you can:

- describe a floating point system by its base, precision and exponent range, and give the parameters of IEEE single and double precision;
- find the unit roundoff, the gap $\operatorname{ulp}(x)$ next to a number, and the range of the normal and subnormal numbers;
- prove the bound $\operatorname{fl}(x) = x(1 + \delta)$, $\lvert \delta \rvert \le u$, and use the standard model to bound the error of a chain of operations;
- bound the error of recursive, pairwise and compensated summation, and choose a method of summation;
- find cancellation in a formula and rewrite the formula to avoid it;
- compute the relative condition number of a problem, and tell a forward error from a backward error;
- evaluate a polynomial by Horner's method with a bound on its error.

## Prerequisites

From N1 you need the floating point numbers of `float64` and the rounding bound $\operatorname{fl}(x) = x(1 + \delta)$ (@def:num-float, @prop:num-rounding, @rem:num-ieee, @pit:num-equality), and Taylor's theorem. From A1 you need [[round-off-error|round-off error]] and the [[condition-number|condition number]] of a matrix. From A2 you need the [[machine-epsilon|machine epsilon]], the constant $\gamma_n$ of @lem:nla-gamma, the error of an inner product (@prop:nla-dot) and [[backward-stability|backward stability]] (@def:nla-backward-stable). This chapter proves again the few of these facts that it uses in a sharper form.
