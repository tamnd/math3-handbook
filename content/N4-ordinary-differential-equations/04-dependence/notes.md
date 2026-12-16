---
title: Notes
---

## History

Thomas Grönwall published a short note in 1919 on the derivatives of the solutions of a system with respect to a parameter [@gronwall1919]. To prove that the derivative exists and solves the variational equation, he bounded the difference quotient with a lemma for a function $z$ with $0 \le z \le \int (Mz + A)$. This lemma is the first form of the inequality that now carries his name, and @exr:dep-gronwall-paper derives it from @cor:dep-gronwall-affine.

Joseph Liouville wrote in 1838 a note on the variation of arbitrary constants [@liouville1838]. For one equation of order $n$, solved for the highest derivative, he studied the determinant of the derivatives of $x, x', \dots, x^{(n-1)}$ with respect to the initial values. He proved that its logarithmic derivative is the partial derivative of the right side with respect to $x^{(n-1)}$. This partial derivative is the trace of the matrix of the variational equation, so his result is @thm:dep-liouville for the system that the equation gives.

Carl Runge extended the midpoint rule and the trapezoidal rule of quadrature to differential equations in 1895, with slopes taken at points inside the step [@runge1895]. Wilhelm Kutta derived in 1901 the conditions for the methods with several slopes in a step up to the order $4$, and he gave the classical method of @prop:dep-rk4-order [@kutta1901]. John Dormand and Peter Prince gave in 1980 a family of embedded pairs, with a method of order $5$ for the step and one of order $4$ for the estimate of the error [@dormand1980].

Edward Lorenz studied in 1963 a system of three equations that he obtained from a model of convection in a layer of fluid heated from below [@lorenz1963]. He integrated it numerically with $\sigma = 10$, $\rho = 28$ and $\beta = 8/3$, the values of @eq:dep-lorenz. He found that its solutions are not periodic and that small differences in the initial state grow until the two solutions are unrelated.

## Where it goes

Chapter 5 studies linear systems with variable coefficients, which include all the variational equations of this chapter. Its fundamental matrices satisfy @lem:dep-det, and for the equation of second order this gives Abel's formula of @exr:dep-abel. Chapter 9 uses @thm:dep-differentiable to compare a nonlinear system near an equilibrium with its linearization, which is the variational equation along the constant solution. Chapter 10 returns to the Hamiltonian systems of @eq:dep-hamilton-form, which keep their energy. It proves that a strict minimum of the energy is stable but not attracting, in agreement with the conservation of area of @prop:dep-volume. Chapter 11 draws phase portraits of systems in the plane, where the divergence returns in the criterion of Bendixson and Dulac that rules out periodic orbits.

The Lorenz system of @sec:dep-sensitive returns in the volume on dynamical systems. That volume studies sets that attract solutions and measures the growth of errors by Lyapunov exponents, and sensitive dependence becomes one part of a definition of chaos. The volume on numerical methods treats the methods of @sec:dep-one-step and @sec:dep-step-control in full.

## Other books

[@teschl2012, Chapter 2] proves Grönwall's inequality and the dependence on initial values and parameters, and [@teschl2012, Chapter 3] proves Liouville's formula for linear systems. [@hirsch2013, Chapter 7] proves the continuous dependence with Grönwall's inequality and the variational equation, and [@hirsch2013, Chapter 14] treats the Lorenz system. [@hairer1993, Chapter I] gives the dependence on initial values, and [@hairer1993, Chapter II] gives the theory of Runge-Kutta methods, their order conditions, the convergence proof of @thm:dep-global-error and the control of the step size.

In Mathlib the bound of Grönwall's inequality is `gronwallBound`, and `norm_le_gronwallBound_of_norm_deriv_right_le` proves it for a function with a bound on its derivative, as @exr:dep-lean uses. The theorem `dist_le_of_trajectories_ODE` bounds the distance of two solutions of the same equation, which is @eq:dep-two-starts, and `discrete_gronwall` is the discrete form [@mathlib2026].
