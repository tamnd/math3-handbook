---
title: "Linear multistep methods and Dahlquist's equivalence theorem"
---

The explicit 2-step method
$$ y_{n + 2} + 4 y_{n + 1} - 5 y_n = h (4 f_{n + 1} + 2 f_n) $$
has order 3, one more than the Adams-Bashforth method of order 2, and it costs the same, one evaluation of $f$ per step. Run both on $y' = y$, $y(0) = 1$ up to $t = 1$, with the starting value $y_1$ from one Runge-Kutta step. @fig:lmm-opening shows the errors. With $h = 0.025$ the second order method has the error $6.8 \cdot 10^{-4}$ at $t = 1$. The third order method has the errors $2.8$, $1.6 \cdot 10^{6}$ and $9.3 \cdot 10^{18}$ for $h = 0.1$, $0.05$ and $0.025$. Its error grows when the step shrinks.

::: figure fig:lmm-opening {fig=c1-lmm-opening width=0.8}
The error on $[0, 1]$ for $y' = y$, $y(0) = 1$ of the explicit 2-step method of order 3 above with $h = 0.1$, $0.05$ and $0.025$ (accent), and of the Adams-Bashforth method of order 2 with $h = 0.025$ (black). The scale is logarithmic. Each halving of the step makes the order 3 method worse; at $t = 1$ its error reaches $9.3 \cdot 10^{18}$.
:::

A multistep method computes the next value from several earlier values. This saves evaluations of $f$, but the method is now a recursion of order $k$, and a recursion can have solutions that grow. The order 3 method above has such a solution, the powers of $-5$, and every rounding error and every local error starts a copy of it. So a small local error is not enough. The method must also be zero-stable: the roots of a polynomial built from its coefficients must lie in the closed unit disc. Dahlquist proved in 1956 that consistency and zero-stability together are equivalent to convergence, and that zero-stability limits the order. These two theorems are the centre of the chapter.

We first build the Adams methods from interpolation and pair them as predictor and corrector. Then we study the general linear multistep method: its order from its coefficients, the backward differentiation formulas, consistency, the solutions of linear difference equations and zero-stability. We prove the equivalence theorem in full and the order barrier for small $k$. The chapter ends with the Kepler problem, where Adams methods compete with the Runge-Kutta pair of Chapter 10.

The programs are in `examples/C1/multistep/`, and the figure programs in `figs/C1/`. Chapter 12 continues with stiff problems, where the backward differentiation formulas of this chapter are the methods of choice.

## Goals

After this chapter you can:

- derive the coefficients of the Adams-Bashforth, Adams-Moulton and backward differentiation formulas from an interpolating polynomial;
- run a predictor-corrector pair and estimate its local error by Milne's device;
- compute the order and the error constant of a linear multistep method from its coefficients;
- check consistency and the root condition from the two characteristic polynomials;
- solve a linear difference equation with constant coefficients, also with repeated roots;
- prove that a linear multistep method converges if and only if it is consistent and zero-stable, and that its global error has the size $h^{p}$;
- state the first Dahlquist barrier and prove it for $k \le 2$;
- judge when a multistep code beats a Runge-Kutta code.

## Prerequisites

From Chapter 10 you need [[initial-value-problem|initial value problems]] in the form @eq:osm-ivp with the [[lipschitz-condition|Lipschitz condition]], the [[local-truncation-error|local truncation error]], [[order-of-a-method|order]] and [[consistent-method|consistency]] of one-step methods (@sec:osm-one-step), the [[discrete-gronwall-lemma|discrete Gronwall lemma]] (@lem:osm-discrete-gronwall), the [[classical-runge-kutta-method|classical Runge-Kutta method]] and the Dormand-Prince pair (@sec:osm-step-control). You also need the [[implicit-euler-method|implicit Euler]] and [[trapezoidal-method|trapezoidal methods]] with their solution by fixed point iteration and Newton's method (@sec:osm-implicit). From Chapter 3 you need polynomial interpolation in the [[lagrange-basis|Lagrange form]] (@eq:itp-lagrange) and its error (@thm:itp-error). From A2 you need the [[companion-matrix|companion matrix]] (@def:rcf-companion) and the [[jordan-form|Jordan form]] (@thm:jor-existence). From N1 you need Taylor's theorem and [[uniform-continuity|uniform continuity]].
