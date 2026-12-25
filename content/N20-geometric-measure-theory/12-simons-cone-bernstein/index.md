---
title: The Simons cone and the Bernstein problem
---

A surface of least area in $\mathbb{R}^3$ has no corners and no tips. In $\mathbb{R}^8$ this is false, and the first example is a cone over a product of two spheres of dimension three. @fig:scon-opening shows the question for three such cones. Each surface with the symmetry of the cone is a curve in a quarter plane, and the cone is the diagonal. Can another curve from the same point to an axis be cheaper?

::: figure fig:scon-opening {fig=n20-scon-opening width=0.95}
Curves in the quarter plane with the weight $(uv)^k$. The straight line from $(1, 1)$ to $0$ is the cone. The other curve is a surface in balance that ends on the axis. (a) $k = 1$: it is cheaper than the diagonal. (b) $k = 2$: it is cheaper by $0.00003$. (c) $k = 3$: in the computation the curve in balance that starts on the axis does not meet the diagonal. By @prop:scon-curves the diagonal is the cheapest.
:::

This chapter proves the main theorem of the volume: a set of least perimeter in $\mathbb{R}^n$ has a smooth boundary for $n \le 7$, and its singular set has dimension at most $n - 8$ for larger $n$. It also proves that the number $8$ is right. A second question gets the same answer: a function on all of $\mathbb{R}^m$ whose graph is a minimal surface is affine for $m \le 7$.

## Goals

After this chapter you can:

- compute the area of a surface with symmetry as a weighted length;
- compute the second variation of area, and test a minimal hypersurface for stability;
- derive the identity of Simons, and check it on examples;
- show that a stable minimal cone in $\mathbb{R}^n$ is a hyperplane for $3 \le n \le 7$;
- prove the regularity theorem for perimeter minimizers from the theorems of Chapter 11;
- prove that a set has least perimeter with a vector field whose divergence has a sign;
- prove Bernstein's theorem up to dimension $7$, and Moser's theorem in all dimensions;
- say which newer results are published and which are claims;
- compute curves of least weighted length and the first eigenvalue of the second variation.

## Prerequisites

From G4: flows of vector fields and the theorem of Stokes on manifolds (@thm:stk-stokes). From N11: the minimal surface equation (@def:eql-minimal-surface) and the theorem of Liouville for equations with bounded measurable coefficients (@cor:edg-liouville).

From Chapter 3: the area formula (@thm:arco-area). From Chapter 6: perimeter (@def:fper-perimeter), the formula of Gauss and Green (@eq:fper-normal), and the perimeter of a set with a smooth boundary (@prop:fper-lipschitz).

From Chapter 11: perimeter minimizers and their singular sets (@def:mnsr-minimizer, @cor:mnsr-reduced-regular), cones as limits (@thm:mnsr-cones, @cor:mnsr-regular-cone), products with lines (@lem:mnsr-product), dimension reduction (@thm:mnsr-dimension-reduction), cones in low dimensions (@prop:mnsr-cones-low), and graphs (@thm:mnsr-graph-minimizes). Section 12.5 also names @thm:mnsr-epsilon, and two exercises use @prop:mnsr-density and @thm:mnsr-lipschitz-smooth.

"Section 12.3" and the like refer to this chapter. Always $n$ is the dimension of the space, so a hypersurface has the dimension $n - 1$. The mean curvature $H$ is the *sum* of the principal curvatures. The volume of the unit ball of $\mathbb{R}^n$ is $\omega_n$, and $S^k$ is the unit sphere of $\mathbb{R}^{k+1}$. The perimeter of $E$ in an open set $W$ is $P(E; W)$.
