---
title: Exercises
---

::: exercise exr:stf-three-r {level=1}
Find the stability function $R(z)$ of explicit Euler, implicit Euler and the trapezoidal method, from the methods themselves and from their tableaux with @eq:stf-stability-function.
:::

::: exercise exr:stf-euler-step {level=1}
Explicit Euler is applied to $y' = -100 \, y$. Find the largest step $h$ for which the computed solution does not grow, and the largest step for which it does not change sign.
:::

::: exercise exr:stf-ab2-poly {level=1}
Write the stability polynomial $\rho(\zeta) - z \sigma(\zeta)$ of AB2, and find its roots for $z = -1$. Is $z = -1$ in the region of AB2?
:::

::: exercise exr:stf-midpoint {level=1}
Is the explicit midpoint method $y_1 = y_0 + h f(t_0 + \frac{1}{2} h, y_0 + \frac{1}{2} h f(t_0, y_0))$ A-stable? Is the implicit midpoint rule of @sec:stf-implicit-rk A-stable?
:::

::: exercise exr:stf-rk4-r {level=2}
Compute $R(z)$ for RK4 from its tableau with @eq:stf-stability-function. Then find the left end of its stability interval on the real axis to three digits.
:::

::: exercise exr:stf-trapezoid-l {level=2}
Show that the trapezoidal method is A-stable but not L-stable. Apply it to $y' = -10^{4} (y - \cos t) - \sin t$ with $y(0) = 2$ and $h = 0.1$, and describe the error in the first five steps.
:::

::: exercise exr:stf-am1-locus {level=2}
Find the boundary locus of AM1, which is implicit Euler as a one-step multistep method. Which side of the curve is the region of absolute stability?
:::

::: exercise exr:stf-bdf2-a-stable {level=2}
Show that the boundary locus of BDF2 satisfies $\operatorname{Re} z(\theta) = (1 - \cos \theta)^{2}$. Use @prop:stf-boundary-locus to conclude that BDF2 is A-stable.
:::

::: exercise exr:stf-gauss-one {level=2}
Find the Gauss method with one stage from @def:stf-collocation, and show that it is the implicit midpoint rule. What is its order?
:::

::: exercise exr:stf-rk4-robertson {level=2}
At $t = 40$ the solution of @eq:stf-robertson is $y \approx (0.7158, \, 9.186 \cdot 10^{-6}, \, 0.2842)$. Write the Jacobian there and find its eigenvalues. Estimate the largest stable step of RK4, and the number of RK4 steps on $[0, 40]$ if this step held on the whole interval.
:::

::: exercise exr:stf-robertson-compute {level=2 compute=true}
Use `Radau`, `BDF2`, `Robertson`, `RobertsonJac` from `examples/C1/stiff/` and `DoPri` from `examples/C1/ode/`.

1. Solve @eq:stf-robertson on $[0, 40]$ with Radau IIA and BDF2 at the relative tolerances $10^{-6}$ and $10^{-8}$, and with Dormand-Prince at $10^{-6}$. Record the steps, the evaluations and the rejected steps.
2. Explain how the number of steps of each implicit method changes with the tolerance by its order.
:::

::: exercise exr:stf-explicit-bound {level=3}
@thm:stf-explicit-not-a-stable says that the region of an explicit Runge-Kutta method is bounded. Make this quantitative: if an explicit method with $s$ stages and order at least 1 is stable on the real interval $[-\beta, 0]$, then $\beta \le 2 s^{2}$. Show that $R(z) = T_s(1 + z/s^{2})$ reaches the bound, where $T_s$ is the Chebyshev polynomial.
:::

::: exercise exr:stf-pade {level=3}
Show that the stability function of a collocation method with $s$ stages is a rational function with degrees at most $s$ over $s$. Show that for the Gauss method it is the Padé approximation of $e^{z}$ with the degrees $s$ and $s$, and for Radau IIA the one with the degrees $s - 1$ and $s$.
:::

::: exercise exr:stf-barrier-two {level=3}
Prove @thm:stf-second-barrier for $k = 2$ by hand. Show that the implicit 2-step methods of order at least 3 are $\rho(\zeta) = (\zeta - 1)(\zeta - a)$, $\sigma(\zeta) = \frac{1}{12} ((5 + a) \zeta^{2} + 8 (1 - a) \zeta - (1 + 5 a))$, and that none of the zero-stable ones is A-stable.
:::

::: exercise exr:stf-bdf3-angle {level=3}
Compute the angle $\alpha$ of BDF3 from its boundary locus. Find the value of $\theta$ where $\lvert \arg(-z(\theta)) \rvert$ is smallest, and the point $z$ there.
:::

::: exercise exr:stf-dahlquist {level=4 source=dahlquist1963}
Read Dahlquist's paper of 1963. Compare his proof of the second barrier with the six steps of @sec:stf-second-barrier, and find the place where he uses a property of functions with a positive real part.
:::

::: exercise exr:stf-order-stars {level=4 source=wanner1978}
Read how Wanner, Hairer and Nørsett use order stars to decide which Padé approximations of $e^{z}$ are A-stable. Explain their argument for the approximation with the numerator degree 0 and the denominator degree 3, and draw its order star.
:::

## Talk about it

- @fig:stf-opening shows the explicit pair taking 30217 steps on a smooth solution. How would you explain to a colleague why a smaller tolerance does not fix this?
- The second barrier holds for multistep methods but not for implicit Runge-Kutta methods. What do the Runge-Kutta methods pay for A-stability of high order?
- Is the trapezoidal method a good choice for a stiff problem? When does its lack of L-stability matter?
- Small project: add step size control and a change of order from BDF1 to BDF5 to the BDF code. Compare it with Radau IIA on Robertson's problem and on the heat equation @eq:stf-heat with $N = 100$.
