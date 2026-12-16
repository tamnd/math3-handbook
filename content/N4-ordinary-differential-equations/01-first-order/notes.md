---
title: Notes
---

## History

Isaac Newton published a scale of temperatures in 1701, without his name. In it he used the rule that a hot body loses heat at a rate in proportion to the difference between its heat and that of the air around it [@newton1701]. This is the law of cooling of @sec:foe-models, although Newton stated it in words and in a table, not as a differential equation.

In December 1695 Jacob Bernoulli asked the readers of the Acta Eruditorum to solve the equation $a \, dy = yp \, dx + by^n q \, dx$, at the end of a long paper on the elastic curve and other problems [@bernoulli1695]. Gottfried Wilhelm Leibniz answered in 1696 that he could reduce it to a linear equation, but he did not show the substitution. Jacob gave the reduction by the power $y^{1 - n}$ himself, and his brother Johann published another solution in 1697. Adam Parker follows the three answers and their methods [@parker2013]. The substitution of @prop:foe-bernoulli is Jacob's.

Jacopo Riccati studied in 1724 how to lower the order of a differential equation of second order, and arrived at an equation of first order with the square of the unknown [@riccati1724]. The general equation @eq:foe-riccati now carries his name, and @thm:foe-riccati-linear connects it with the linear equations of second order.

Leonhard Euler collected the methods of his time for equations of first order in the first volume of his Institutiones calculi integralis of 1768. One chapter of it integrates equations by multipliers [@euler1768], the integrating factors of @sec:foe-exact.

Carl Runge took the midpoint and trapezoidal rules of quadrature over to differential equations in 1895 [@runge1895]. Wilhelm Kutta found the conditions for the methods with four slopes in a step, among them the classical method of @alg:foe-rk4 [@kutta1901]. Ernst Hairer, Syvert Nørsett and Gerhard Wanner tell this story and the later theory of these methods [@hairer1993, Chapter II].

The fences, funnels and antifunnels of @sec:foe-isoclines come from the book of John Hubbard and Beverly West, which treats equations of first order by pictures and by programs from the start [@hubbard1991]. The phase line and the bifurcations of @sec:foe-phase-line and @sec:foe-bifurcations follow the account of Steven Strogatz, with models from physics and biology [@strogatz2018, Chapters 2 and 3].

## Where it goes

Chapter 2 writes equations of higher order as systems of first order and solves the linear systems with constant coefficients. Chapter 3 proves existence, uniqueness and the maximal solution for systems, and gives the flow, which generalizes the phase line to $\mathbb{R}^n$. Chapter 4 proves that the solutions depend smoothly on their data, and uses this to bound the errors of the methods of @sec:foe-numerics. Chapters 5 and 6 study the linear equations of second order, among them the Airy equation of @ex:foe-airy. Chapters 9 to 12 return to equilibria and their stability, in the plane, where the phase line becomes the phase portrait. The saddle-node and pitchfork bifurcations reappear there, together with the Hopf bifurcation that needs two dimensions. N10 takes bifurcation theory and dynamics further. C1 treats the numerical methods in depth, with the control of the step and the stiff problems.

## Other books

[@hubbard1991, Chapter 1] draws the direction field first and uses fences and funnels to prove the qualitative facts, with many computed pictures. [@strogatz2018, Chapters 2 and 3] give flows on the line and their bifurcations, with applications. [@teschl2012, Chapter 1] lists the classical methods of solution, among them the exact, Bernoulli and Riccati equations. [@hirsch2013, Chapter 1] treats the logistic equation with harvesting and its bifurcation. [@hairer1993, Chapter II] proves the order conditions of the Runge-Kutta methods. Mathlib states that a function has a derivative at a point with `HasDerivAt`, and the rules used in the chapter are `HasDerivAt.mul`, `HasDerivAt.const_mul`, `HasDerivAt.exp` and `Real.hasDerivAt_exp`. A solution of an autonomous equation on a manifold is `IsIntegralCurve`, and the uniqueness of solutions under a Lipschitz condition is `ODE_solution_unique` [@mathlib2026].
