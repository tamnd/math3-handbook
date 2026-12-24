---
title: Summary
---

- *Problems.* An initial value problem $y' = f(t, y)$, $y(t_0) = y_0$ in $\mathbb{R}^{n}$ with a Lipschitz $f$ has one solution, and differences grow at most like $e^{L t}$ (@eq:osm-growth). An equation of higher order becomes a first order system.
- *One-step methods.* A one-step method is $y_{n + 1} = y_n + h \Phi(t_n, y_n; h)$ (@def:osm-one-step). Its local truncation error is the error of one step from the solution (@def:osm-local-error), and it has order $p$ if this error is $O(h^{p + 1})$ (@def:osm-order). Consistency, $\Phi(t, y; 0) = f(t, y)$, gives order at least 1 (@prop:osm-consistent-order-one).
- *Convergence.* By the discrete Gronwall lemma (@lem:osm-discrete-gronwall), a method of order $p$ with a Lipschitz $\Phi$ has a global error at most $(C h^{p}/\Lambda)(e^{\Lambda (t_n - t_0)} - 1)$ (@thm:osm-convergence). The bound is often pessimistic. Rounding adds a term of size $u/h$, which matters only for tiny steps or low precision.
- *Taylor methods.* The Taylor method of order $p$ uses the derivatives $f^{[k]}$ of $f$ along solutions and has order $p$ (@prop:osm-taylor-order). Automatic differentiation makes it practical.
- *Runge-Kutta methods.* A Runge-Kutta method is given by its Butcher tableau (@def:osm-runge-kutta). It has order 1, 2, 3 or 4 when 1, 2, 4 or 8 polynomial conditions hold (@thm:osm-order-conditions), one for each rooted tree. The classical method has order 4 with 4 stages (@thm:osm-rk4-order). An explicit method has order at most its number of stages, and order 5 needs 6 stages (@prop:osm-butcher-barrier).
- *Step size control.* An embedded pair estimates the local error of its lower order result for free (@thm:osm-embedded-estimate). The Dormand-Prince pair 5(4) with the step formula @eq:osm-step-formula follows the Arenstorf orbit with steps that vary by a factor of more than 200. The tolerance bounds the local error, not the global error.
- *Implicit methods.* The implicit Euler method and the trapezoidal method have the orders 1 and 2 (@thm:osm-trapezoid-order). Their equations are solvable by fixed point iteration when $hL < 1$ (@prop:osm-implicit-solvable), and by Newton's method without this limit. On a stiff problem they allow steps far beyond the stability limit of explicit methods.
- *Long times.* On the oscillator, Euler's method gains energy exponentially and RK4 loses it linearly in time. The trapezoidal method keeps it exactly, and the symplectic Euler method keeps a nearby energy, so its energy error stays bounded.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $h$ | the step size of a one-step method | @sec:osm-one-step |
| $\Phi(t, y; h)$ | the increment function of a one-step method | @sec:osm-one-step |
| $\tau_{n + 1}$ | the local truncation error of a one-step method at step $n + 1$ | @sec:osm-one-step |
