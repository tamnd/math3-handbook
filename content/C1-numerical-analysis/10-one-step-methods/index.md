---
title: "One-step methods for ODEs: Euler and Runge-Kutta"
---

Solve $y' = y$, $y(0) = 1$ up to $t = 1$ with three methods and many step sizes, and compare with $e$. @fig:osm-opening shows the errors. Euler's method gains one digit when the step shrinks by a factor of 10. Heun's method gains two, and the classical Runge-Kutta method gains four. With 1,024 steps, Euler's method has an error of $1.3 \cdot 10^{-3}$, and the Runge-Kutta method has an error of $2 \cdot 10^{-14}$, close to the rounding level. Each Runge-Kutta step costs four evaluations of the right side and an Euler step costs one, so the difference is not in the cost. It is in the order of the method, the subject of this chapter.

::: figure fig:osm-opening {fig=c1-osm-opening width=0.8}
The error at $t = 1$ for $y' = y$, $y(0) = 1$ against the step $h = 2^{-1}, \dots, 2^{-12}$, on logarithmic scales: Euler's method, Heun's method and the classical Runge-Kutta method (RK4). The lines have the slopes 1, 2 and 4. With $h = 2^{-10}$ the errors are $1.3 \cdot 10^{-3}$, $4.3 \cdot 10^{-7}$ and $2.0 \cdot 10^{-14}$.
:::

N1 introduced Euler's and Heun's methods and proved that the error of Euler's method is at most a constant times $h$. Here we put these methods into one frame. A one-step method computes the next value from the current value only. We define its local error and its order, and we prove once for all methods that a method of order $p$ has a global error of size $h^{p}$. Then we build methods of high order: Taylor methods, which differentiate $f$, and Runge-Kutta methods, which evaluate $f$ at several points of each step. A pair of Runge-Kutta methods estimates its own error, and this lets a program choose the step. Implicit methods solve an equation at each step; they are the start of the study of stiff problems in Chapter 12. The chapter ends with the behaviour over long times, where the order is not the whole story.

The programs are in `examples/C1/ode/`, and the figure programs in `figs/C1/`. Chapter 11 continues with multistep methods, which use several earlier values.

## Goals

After this chapter you can:

- write an initial value problem of any order as a first order system in $\mathbb{R}^{n}$;
- compute the local truncation error of a one-step method, and prove that a method of order $p$ with a Lipschitz increment function has a global error $O(h^{p})$;
- estimate the step at which rounding errors start to dominate;
- write down Taylor methods, and read and use a Butcher tableau;
- derive the order conditions of Runge-Kutta methods up to order 3, and check that the classical method has order 4;
- estimate the local error with an embedded pair and control the step size;
- make a step of the implicit Euler or the trapezoidal method with Newton's method, and explain why it helps on a stiff problem;
- compare the energy behaviour of Euler, Runge-Kutta, trapezoidal and symplectic Euler methods over long times.

## Prerequisites

From N1 you need [[initial-value-problem|initial value problems]] (@eq:ode-ivp), the [[lipschitz-condition|Lipschitz condition]] (@def:lipschitz), the theorem of Picard and Lindelöf (@thm:picard-lindelof) and Grönwall's inequality (@thm:gronwall). You also need [[euler-method|Euler's method]] with its error bound (@prop:euler-method-error) and Heun's method (@alg:heun-method), Taylor's theorem (@thm:taylor-lagrange), the [[trapezoidal-rule|trapezoidal rule]] and [[contraction|contractions]]. From N2 you need a [[norm]] on $\mathbb{R}^{n}$ and the [[jacobian-matrix|Jacobian matrix]]. From this volume you need the [[unit-roundoff|unit roundoff]] of Chapter 1, [[newton-method-systems|Newton's method for systems]] (@def:nle-newton-system) and contractions in $\mathbb{R}^{n}$ (@prop:nle-contraction-rn) from Chapter 2, and Gaussian elimination from Chapter 7.
