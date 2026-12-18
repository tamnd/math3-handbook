---
title: Optimality conditions and the KKT theorem
---

Find the point of the region
$$ x^2 + y^2 \le 5 , \qquad y \le 1 $$ {#eq:kkt-running}
where $f(x, y) = -x - 2y$ is smallest. The region is a disc of radius $\sqrt5$ with its top cut off by the line $y = 1$. The level curves $x + 2y = c$ of $f$ are parallel lines, and $f$ decreases as $c$ grows. In @fig:kkt-opening, move a level line up and to the right until it leaves the region. The last point it touches is the corner $(2, 1)$, where the circle meets the line. So the minimum is $f(2, 1) = -4$.

::: figure fig:kkt-opening {fig=c4-kkt-opening width=0.75}
The region @eq:kkt-running, tinted, with the level lines $x + 2y = c$ of the objective for $c = 0, 2, 4$ and $5$. The line $c = 4$ touches the region only at the corner $(2, 1)$. The line $c = 5$ touches the full disc at $(1, 2)$, but this point is cut off.
:::

Without the cut, the minimum would be at $(1, 2)$, where $-\nabla f = (1, 2)$ points along the outer normal of the circle. That is the rule of Lagrange from N2, Chapter 9. At the corner, two constraints hold with equality, and the rule changes. The vector $-\nabla f(2, 1) = (1, 2)$ is not a multiple of one normal, but a combination of both normals with nonnegative weights:
$$ (1, 2) = \tfrac14 \, (4, 2) + \tfrac32 \, (0, 1) . $$
Here $(4, 2)$ is the gradient of $x^2 + y^2$ at $(2, 1)$ and $(0, 1)$ the gradient of $y$. The weights $\frac14$ and $\frac32$ are the multipliers of the two constraints. They also measure prices. If the cut moves up to $y \le 1 + \varepsilon$, the new corner is near $(2 - \frac{\varepsilon}{2}, 1 + \varepsilon)$, and the minimum drops by about $\frac32 \varepsilon$.

This chapter turns the picture into theorems. @sec:kkt-problems sets up the problems and the facts on the existence of a minimum. @sec:kkt-unconstrained recalls the tests of N2 without constraints. @sec:kkt-convex-set treats a convex feasible set by the tangent and the normal cone. @sec:kkt-theorem proves the theorem of Karush, Kuhn and Tucker, which N2, Section 9.5 stated with only a sketch of the proof, and @sec:kkt-second-order adds the conditions of the second order. @sec:kkt-convex shows that for convex problems the conditions are also sufficient, and that Slater's condition makes them necessary. @sec:kkt-worked solves four problems by the conditions.

The programs are in `examples/C4/kkt/`. Each figure is drawn by a program in `figs/C4/` that checks its numbers.

## Goals

After this chapter you can:

- write a problem in the standard form, and decide whether a minimizer exists and whether the problem is convex;
- test a point for a minimum without constraints by the gradient and the eigenvalues of the Hessian;
- write the condition of the first order over a convex set with the normal cone, and as a fixed point of the projection;
- check a constraint qualification, write the KKT conditions, and solve them by cases of the active set;
- decide by the critical cone whether a KKT point is a strict local minimizer;
- use Slater's condition and the sufficiency of the KKT conditions for convex problems;
- solve the portfolio problem of Markowitz and the water-filling problem.

## Prerequisites

From N2 you need the [[gradient|gradient]] and the [[hessian-matrix|Hessian matrix]] (@def:gradient, @def:hessian), the extreme value theorem (@thm:extreme-value-rn) and [[coercive-function|coercive functions]] (@prop:ext-coercive-min). You also need Fermat's rule and the second derivative test (@thm:fermat-rn, @thm:second-derivative-test-rn), and the [[lagrange-multiplier|Lagrange multipliers]] with the [[lagrange-function|Lagrange function]], the curves with a given velocity and the multiplier as a rate (@thm:lagrange-several-constraints, @def:lagrange-multiplier, @lem:lag-tangent-curves, @prop:lag-multiplier-rate, @rem:lag-kkt). From A1 you need [[positive-definite|positive definite]] and [[positive-semidefinite|positive semidefinite]] matrices (@def:positive-definite, @def:positive-semidefinite), the spectral theorem (@thm:spectral-real) and the [[sample-covariance|covariance matrix]]. From A2 you need Sylvester's law of inertia (@thm:form-sylvester). From Chapter 1 you need the [[convex-projection|projection]] onto a closed convex set (@thm:cvxs-projection, @eq:cvxs-obtuse), the [[dual-cone|dual cone]] (@def:cvxs-dual-cone), Farkas's lemma and Gordan's theorem (@thm:cvxs-farkas, @cor:cvxs-gordan), and the separation of disjoint convex sets (@prop:cvxs-disjoint-separation). From Chapter 2 you need the condition of the first order for convex functions (@thm:cvxf-first-order) and the normal cone as a subdifferential (@eq:cvxf-normal-cone).
