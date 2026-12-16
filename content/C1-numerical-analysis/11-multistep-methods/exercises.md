---
title: Exercises
---

::: exercise exr:lmm-ab2 {level=1}
Derive the coefficients of AB2 from @eq:lmm-ab: interpolate $f$ at $t_n$ and $t_{n + 1}$ and integrate over $[t_{n + 1}, t_{n + 2}]$. Then compute $\gamma_2$ of @prop:lmm-adams-coefficients.
:::

::: exercise exr:lmm-am-polys {level=1}
Write $\rho$ and $\sigma$ for AM2 and AM3, and check that both methods are consistent.
:::

::: exercise exr:lmm-consistency-three {level=1}
Which of these methods are consistent, and which are zero-stable?

1. $y_{n + 2} - y_n = 2h f_{n + 2}$.
2. $y_{n + 3} - y_n = 3h f_{n + 1}$.
3. $y_{n + 2} - 2 y_{n + 1} + y_n = h (f_{n + 1} - f_n)$.
:::

::: exercise exr:lmm-bdf2-roots {level=1}
Find the roots of $\rho$ for BDF2. Solve the recursion of BDF2 for $y' = 0$ with $y_0 = 1$ and $y_1 = 1 + \varepsilon$, and find the limit of $y_n$.
:::

::: exercise exr:lmm-leapfrog-order {level=2}
Compute $C_0, \dots, C_3$ for the explicit midpoint rule $y_{n + 2} - y_n = 2h f_{n + 1}$. Give its order and error constant, and decide whether it is zero-stable.
:::

::: exercise exr:lmm-error-constants {level=2}
Compute the error constants of AB2 and AM2 from @eq:lmm-constants, and use them to explain the factor 5 between the two lines of order 2 in @fig:lmm-adams-errors.
:::

::: exercise exr:lmm-double-root {level=2}
Find the general solution of $x_{n + 2} - 2 x_{n + 1} + x_n = 0$, and the solution with $x_0 = 1$, $x_1 = 1.1$. Then explain why the method with $\rho(\zeta) = (\zeta - 1)^{2}$ cannot converge.
:::

::: exercise exr:lmm-milne-stable {level=2}
Show that the Milne-Simpson method is zero-stable. Then find the two roots of $\rho(\zeta) - h \lambda \sigma(\zeta)$ to first order in $h \lambda$.
:::

::: exercise exr:lmm-pece2 {level=2}
Make one PECE step with AB2 and AM2 for $y' = -y$, $h = 0.1$, $y_0 = 1$, $y_1 = e^{-0.1}$. Compare Milne's estimate @eq:lmm-milne with the true error of $y_2$.
:::

::: exercise exr:lmm-bdf3 {level=2}
Derive BDF3 from @eq:lmm-bdf, and check with @eq:lmm-constants that it has order 3 and the error constant $-\frac{1}{4}$.
:::

::: exercise exr:lmm-barrier-compute {level=2 compute=true}
Use `New`, `Order`, `ErrorConstant`, `RootCondition`, `AdamsMoulton` and `BDF` from `examples/C1/multistep/`.

1. Find the order and the error constant of $y_{n + 3} - y_n = \frac{3h}{8} (f_{n + 3} + 3 f_{n + 2} + 3 f_{n + 1} + f_n)$.
2. Solve the order conditions for the implicit 3-step method of order 6 and the explicit 4-step method of order 7 with exact fractions, and check that neither is zero-stable.
3. Find the orders of AM5 (4 steps) and BDF4, and check that both satisfy the barrier.
:::

::: exercise exr:lmm-repeated-root {level=3}
Prove @thm:lmm-difference-equation without the Jordan form. Show that $n^{l} \zeta^{n}$ solves @eq:lmm-difference when $\zeta$ is a root of multiplicity $m > l$, and that the $k$ sequences are linearly independent.
:::

::: exercise exr:lmm-explicit-two {level=3}
Show that among the explicit 2-step methods there is exactly one of order 3, the method of @prop:lmm-unstable-example, and that every zero-stable explicit 2-step method has order at most 2.
:::

::: exercise exr:lmm-wrong-equation {level=3}
Let $\rho(1) = 0$, let $\rho$ satisfy the root condition and let $\sigma(1) \ne 0$. Show that the method $(\rho, \sigma)$ converges to the solution of $y' = K f(t, y)$ with $K = \sigma(1)/\rho'(1)$, and apply this to $y_{n + 2} - y_n = h f_{n + 1}$.
:::

::: exercise exr:lmm-leapfrog {level=3}
Apply the explicit midpoint rule to $y' = -y$, $y(0) = 1$. Find the roots $\zeta_1, \zeta_2$ of $\zeta^{2} + 2h \zeta - 1$, show that $\zeta_2 \approx -e^{h}$, and explain why the computed solution oscillates with an amplitude that grows like $e^{t}$. Check this with the Go code for $h = 0.01$ up to $t = 20$.
:::

::: exercise exr:lmm-dahlquist {level=4 source=dahlquist1956}
Read the proof of the order barrier in Dahlquist's paper. Carry out the general proof sketched in @sec:lmm-first-barrier, including the signs of the coefficients of $z / \log \frac{1 + z}{1 - z}$.
:::

::: exercise exr:lmm-adams-history {level=4 source=bashforth1883}
Adams explained his method in a book of 1883 by Bashforth on drops of fluid. Find which order he used and how he started it, and compare his formulas with the backward difference form of the Adams methods in [@hairer1993, Chapter III].
:::

## Talk about it

- The method of @fig:lmm-opening has a smaller local error than AB2, yet it fails. How would you explain this to someone who trusts the order of a method?
- Zero-stability depends only on $\rho$, and the order depends on $\rho$ and $\sigma$. Why does the barrier still involve both?
- A colleague runs the Milne-Simpson method on a problem with decaying solutions and sees wild oscillations late in the run. What would you suggest?
- Small project: write an Adams PECE code with step size control by Milne's device and a change of step by interpolation, and compare it with Dormand-Prince on the Kepler problem with $e = 0.5$ and $e = 0.9$.
