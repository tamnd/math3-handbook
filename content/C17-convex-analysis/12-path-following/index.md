---
title: Path-following interior point methods
---

The simplex method walks on the edges of a polyhedron. An interior point method goes through the inside. It follows a curve, the central path, from the centre of the feasible set to a solution, and one step of Newton's method moves it along the curve. Each point of the path comes with a certificate: its value is at most $\nu/t$ from the optimum, where $\nu$ is the parameter of the barrier and $t$ the position on the path. Renegar gave the first path-following method with a polynomial bound in 1988, and Nesterov and Nemirovski extended it to every convex set with a good barrier.

::: figure fig:pfol-path {fig=c17-pfol-path width=0.75}
The program of the volume of @sec:pfol-opening. The thin lines are level lines of $3 x_1 + 2 x_2$. The thick curve is the central path $x(t)$, from the analytic centre at $t = 0$ to the solution $(3, 1)$. The marked points are $x(t)$ for $t = 0.3$, $1$ and $3$.
:::

This chapter proves that $O(\sqrt{\nu} \log(\nu/\varepsilon))$ Newton steps reduce the gap by the factor $\varepsilon$. It then follows the primal and the dual program together, and it proves that the path of a linear or semidefinite program ends at a solution of largest rank. For the three main cones a single scaling matrix treats the primal and the dual point alike, and this gives the Nesterov-Todd method. For linear programs with rational data the method gives an exact solution in polynomial time. The chapter ends with two theorems, stated without proof, which show that, in a precise sense, no interior point method based on a self-concordant barrier is strongly polynomial.

The programs are in `examples/C17/pathfollowing/`.

## Goals

After this chapter you can:

- define the central path of a self-concordant barrier, and bound the gap on the path and near it;
- prove that short steps keep the Newton decrement small, and count the steps;
- start the method from any interior point, and state the cost of a Newton step for the main barriers;
- write the primal-dual central path of a conic program, and prove the properties of its limit for linear and semidefinite programs;
- compute the scaling point of two positive definite matrices, and analyse short steps along the Nesterov-Todd direction;
- round a point of the path to an exact solution of a linear program, and compare the count with the ellipsoid method;
- state the theorems which show that interior point methods based on self-concordant barriers are not strongly polynomial.

## Prerequisites

From Chapter 7: the bit size and the vertices of a polyhedron (@def:lpcx-bit-size, @lem:lpcx-vertex-bits), the theorem of Goldman and Tucker (@thm:lpcx-goldman-tucker) and the ellipsoid method (@thm:lpcx-khachiyan). From Chapters 8 and 9: conic programs and their duality (@def:cprg-conic-program, @thm:cdfr-conic-duality). From Chapter 11: self-concordant barriers and their parameter, the Newton step, the Dikin ellipsoid, the analytic centre and the homogeneous barriers of cones (@def:scbr-barrier, @thm:scbr-newton, @thm:scbr-dikin, @thm:scbr-centre, @prop:scbr-homogeneous). From C4: self-concordant functions (@def:ipm-self-concordant), the Newton decrement (@def:qnwt-decrement) and segments into the interior (@lem:cvxs-segment). From A2: square roots of positive definite matrices (@thm:spec-square-root).
