---
title: Interior point methods
---

The simplex method of Chapter 5 solves the diet problem @eq:lpsx-diet by a walk along the edges of the feasible region, from corner to corner. Each pivot is cheap, but with Dantzig's rule the number of pivots can grow exponentially with the size of the problem (@prop:lpsx-klee-minty). This chapter solves the same problem from the inside. A method of this chapter starts at $x = (1, 1)$, which is not even feasible, and after $6$ Newton steps its duality gap is below $10^{-8}$ (`TestDiet`). @fig:ipm-opening shows the two roads.

::: figure fig:ipm-opening {fig=c4-ipm-opening width=1}
Two roads to the optimal corner $(1, 2)$ of the diet problem. The tinted region holds the feasible diets. The dashed arrow is a run of the simplex method from the corner $(6, 0)$ through $(\frac32, \frac32)$. The accent curve is the central path of @sec:ipm-path-following, which comes down from infinity to $(1, 2)$. The black points are the iterates of the primal-dual method of @sec:ipm-primal-dual from $x_0 = (1, 1)$: the second point is $(0.963, 1.940)$, and the later points lie on top of $(1, 2)$.
:::

The idea is to replace a hard constraint by a soft one. A penalty charges a price for each violation of a constraint, and a barrier charges a price for coming near the boundary. Both turn a constrained problem into a family of smooth problems without constraints, which Newton's method of Chapter 8 solves. As a parameter grows, the solutions of the smooth problems move to the solution of the constrained one, along a curve. The art is to follow this curve with few Newton steps.

@sec:ipm-penalty adds the squared violation of the constraints to the objective. @sec:ipm-augmented adds a multiplier term, which removes the need for a large penalty. @sec:ipm-barrier replaces the inequalities by a logarithmic barrier and defines the central path, whose points carry a certificate of their own gap. @sec:ipm-self-concordance gives the class of functions for which Newton's method on a barrier has a bound on its steps that does not depend on the coordinates. @sec:ipm-path-following follows the central path of a linear program with a step count that grows like $\sqrt n$. @sec:ipm-primal-dual turns this into the practical method of Mehrotra. @sec:ipm-conic extends the methods to second-order cones and to semidefinite programs. The Link section at the end of the chapter looks at the linear system of each step, which C3 solves.

The programs are in `examples/C4/interior/` and reuse `examples/C4/newton/` from Chapter 8 and `examples/C4/simplex/` from Chapter 5. Each figure is drawn by a program in `figs/C4/` that checks its numbers.

## Goals

After this chapter you can:

- solve a problem with equality constraints by the quadratic penalty method and by the method of multipliers, and explain why the second needs no large penalty;
- write the logarithmic barrier of a set of inequalities, compute points of the central path, and bound the gap of each point by $m/t$;
- test a function for self-concordance, and use it to bound the Newton steps of each centering;
- state and prove the bound $O(\sqrt n \log(\mu_0/\varepsilon))$ of the short-step method for linear programs;
- run the predictor-corrector method of Mehrotra, also from a point that is not feasible;
- write a problem as a second-order cone program or a semidefinite program, and form its dual;
- solve the Newton system of a step by the normal equations and a Cholesky factorization.

## Prerequisites

You need Chapter 3: the KKT conditions @eq:kkt-conditions with the Lagrange function @eq:kkt-lagrange-function, and Slater's condition (@def:kkt-slater). You need Chapter 4: the dual function (@def:ldual-dual-function) and weak duality (@thm:ldual-weak). You need Chapter 5: the standard form @eq:lpsx-standard, its dual @eq:lpsx-dual and the gap @eq:lpsx-gap. You need Chapter 8: damped Newton (@alg:qnwt-damped-newton) and the Newton decrement (@def:qnwt-decrement). From A1 you need the [[cholesky-factorization|Cholesky factorization]] (@def:cholesky-factorization), and from A2 the theorem of Courant and Fischer (@thm:man-courant-fischer) and square roots of positive semidefinite matrices (@thm:spec-square-root).
