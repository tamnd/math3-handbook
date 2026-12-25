---
title: Summary
---

- The graph of $u$ is a soap film if $\operatorname{div} \frac{\nabla u}{W} = 0$ (@def:eql-minimal-surface). Between two rings with the radii $1$ and $R$ there is exactly one radial film for each height up to $\operatorname{arcosh} R$ (@ex:eql-catenoid).
- For $Qu = - \sum a_{ij}(\nabla u) \, \partial_{ij} u$ the difference of two solutions solves a linear equation. So solutions can be compared, the Dirichlet problem has at most one solution, and $\min g \le u \le \max g$ (@thm:eql-comparison, @cor:eql-unique).
- Let $T$ be continuous and compact. If all solutions of $x = t \, T(x)$ with $0 \le t \le 1$ lie in one ball, then $T$ has a fixed point (@thm:eql-leray-schauder). For the Dirichlet problem a bound in $C^{1,\gamma}(\bar U)$ for all $tg$ is enough (@thm:eql-reduction).
- Affine functions solve every equation $Qu = 0$. If there are two planes with slope at most $K$ around the wire at each boundary point, then $|u(x) - u(x_0)| \le K |x - x_0|$ (@prop:eql-boundary-gradient). Over a uniformly convex domain with the radius $R$ this holds with $K = \sup |\nabla g| + R \sup |D^2 g|$ (@lem:eql-bounded-slope).
- A solution and its translate can be compared too. So the bound for the slope at the boundary holds inside (@prop:eql-gradient-maximum).
- If $\operatorname{div} \nabla G(\nabla u) = 0$ and $|\nabla u| \le K$, then the derivatives of $u$ solve linear equations with bounded measurable coefficients. The De Giorgi-Nash-Moser theorem bounds $[\nabla u]_\gamma$, up to the boundary (@thm:eql-gradient-holder).
- Over a smooth uniformly convex domain each smooth wire carries exactly one film. It is smooth, and it has the least area among all graphs (@thm:eql-minimal-surface). The same holds for every density $G$ with a positive definite matrix $D^2 G$ (@cor:eql-divergence-type).
- Over the ring $1 < |x| < R$ no film with the outer height $0$ gets above $\operatorname{arcosh} R$ (@prop:eql-annulus). A film cannot hold on to a single point (@cor:eql-puncture). A strong right side can also prevent a solution (@ex:eql-one-dimension).
- Frozen coefficients lower the area in each step, and the error falls by a factor of at most $\frac{M^2}{1 + M^2}$ near the end (@prop:eql-frozen, @eq:eql-frozen-rate). Newton's method squares the error. Both also find a minimum on the mesh when the equation has no solution (@ex:eql-no-film).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $W$ | the number $\sqrt{1 + s^2}$ for a graph with the slope $s$, its area over a unit of area | @sec:eql-opening |
| $\mathcal{A}(u)$ | the area of the graph of a function $u$ | @eq:eql-area |
| $c$ | the number of a film between two rings, its vertical pull divided by $2 \pi$ | @eq:eql-first-integral |
| $\operatorname{arcosh} x$ | the inverse of $\cosh$ with values at least 0, equal to $\log\bigl(x + \sqrt{x^2 - 1}\bigr)$ for $x \ge 1$ | @eq:eql-catenoid |
| $Q$ | a quasilinear elliptic operator with coefficients that depend on the gradient, as Qu | @def:eql-quasilinear |
| $T$ | the map of the Leray-Schauder theorem, for the Dirichlet problem the solution with the coefficients $a_{ij}(\nabla v)$, as $Tv$ | @eq:eql-frozen-problem |
| $l^\pm$ | the two affine functions that enclose the boundary values at a boundary point | @eq:eql-bounded-slope |
| $K$ | a bound for the slope of the boundary planes, and so for the gradient of a solution | @eq:eql-bounded-slope |
| $V_g$ | the continuous functions that are linear on each triangle of a mesh and have the given boundary values | @sec:eql-computing |
