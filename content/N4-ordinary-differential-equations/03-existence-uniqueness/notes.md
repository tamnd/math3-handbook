---
title: Notes
---

## History

Ernst Hairer, Syvert Nørsett and Gerhard Wanner tell the early history of the existence theorems [@hairer1993, Chapter I]. Augustin-Louis Cauchy proved in his lectures that the Euler polygons converge to a solution, and the later proofs of existence came from his.

Émile Picard introduced the method of successive approximations in a long memoir of 1890 on partial differential equations [@picard1890]. Each approximation is the integral of the right side along the one before, as in @thm:exu-picard-lindelof. Picard proved the convergence on an interval whose length was also limited by the inverse of the Lipschitz constant. Ernst Lindelöf showed in a short note of 1894 that this limit is not needed, and a footnote of the note says that Ivar Bendixson had found the same result in 1893 [@lindelof1894]. @exr:exu-lindelof-paper follows his argument.

Giuseppe Peano proved in 1890 that a system with a continuous right side has a solution, without a Lipschitz condition, and he showed that the solution need not be unique [@peano1890]. William Osgood proved the existence for one equation with a continuous right side in 1898, by another method, and in the same paper he gave the weaker condition for uniqueness that @thm:exu-osgood states [@osgood1898].

## Where it goes

Chapter 4 proves that the flow of @def:exu-flow is continuous, and of class $C^1$ when the field is, with Grönwall's inequality, and it proves Liouville's formula for the areas of @fig:exu-flow-map. It also bounds the error of the numerical methods, whose output @pit:exu-numerics-nonunique warned about. Chapter 5 uses @prop:exu-linear-growth to show that the solutions of linear systems with variable coefficients live on the whole interval of the coefficients. Chapter 9 linearizes a system at an equilibrium, and Chapter 10 builds on @exr:exu-sublevel: a function that decreases along solutions proves stability. Chapter 11 studies the orbits in the plane, with first integrals for the pendulum and for the model of a predator and its prey, and Chapter 12 the limit sets of orbits. N10 studies flows as dynamical systems.

## Other books

[@teschl2012, Chapter 2] proves the theorem of Picard and Lindelöf, the extension to maximal solutions and Peano's theorem, and [@teschl2012, Chapter 6] defines the flow, orbits and invariant sets. [@hirsch2013, Chapter 7] gives existence, uniqueness and the flow for nonlinear systems, and [@hirsch2013, Chapter 17] the proofs. [@hairer1993, Chapter I] covers the classical existence theory with its history. In Mathlib a field that satisfies the hypotheses of the local theorem is `IsPicardLindelof`, and `IsPicardLindelof.exists_eq_forall_mem_Icc_hasDerivWithinAt` gives the solution on the interval. Uniqueness is `ODE_solution_unique`, with the variants `ODE_solution_unique_of_mem_Icc` and `ODE_solution_unique_univ`. A locally Lipschitz map on a set is stated with `LipschitzOnWith`. A flow is the structure `Flow`, with the group law `Flow.map_add`, and `Flow.orbit` and `IsInvariant` are the orbit and the invariant set. Mathlib has no maximal solution, no theorem on leaving compact sets and no Osgood condition [@mathlib2026].
