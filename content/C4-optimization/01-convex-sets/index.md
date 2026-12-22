---
title: Convex sets and separation
---

A farm feeds its animals with two foods. A kilogram of the first food contains 2, 1 and 1 units of the nutrients $N_1$, $N_2$ and $N_3$, and a kilogram of the second contains 1, 1 and 3 units. Each animal needs at least 4, 3 and 6 units a day. With $x$ kilograms of the first food and $y$ of the second, the diet is enough when
$$ 2x + y \ge 4 , \qquad x + y \ge 3 , \qquad x + 3y \ge 6 , \qquad x \ge 0 , \quad y \ge 0 . $$ {#eq:cvxs-diet}
Each inequality defines a half-plane, and @fig:cvxs-opening shows the region that the five half-planes cut out. It has four corners and goes on without end up and to the right.

::: figure fig:cvxs-opening {fig=c4-cvxs-opening width=0.8}
The diets that satisfy @eq:cvxs-diet: the tinted region, on the correct side of each line, with the corners $(0, 4)$, $(1, 2)$, $(\frac32, \frac32)$ and $(6, 0)$. The dashed line $3x + 2y = 7$ touches it only at $(1, 2)$, the cheapest diet when the foods cost 3 and 2 a kilogram.
:::

Let the foods cost 3 and 2 a kilogram. The cheapest diet minimizes $3x + 2y$ on the region. As $c$ grows, the parallel lines $3x + 2y = c$ sweep over the plane, and the first one to meet the region is $3x + 2y = 7$, only at the corner $(1, 2)$. Why can no diet cost less than 7? The sum of the first two demands is $3x + 2y \ge 7$. So the multipliers $(1, 1, 0)$, one for each demand, prove that 7 is the minimum.

The whole book grows from this picture. The region is a convex set: with two diets it contains every mix of them. The minimum is at a corner, an extreme point. The proof of optimality is a sum of the constraints with nonnegative multipliers, and the line $3x + 2y = 7$ separates the region from the points of lower cost. This chapter gives the geometry behind these words in $\mathbb{R}^n$. It covers convex sets, hulls, cones and dual cones, the nearest point in a closed convex set, separation by hyperplanes, Farkas's lemma on linear inequalities with no solution, and the extreme points of polyhedra. Chapters 3 and 4 turn the multipliers into the theory of optimality and duality, and Chapter 5 turns the corners into the simplex method.

The programs are in `examples/C4/convex/`. Each figure is drawn by a program in `figs/C4/` that checks its numbers.

## Goals

After this chapter you can:

- decide whether a set is convex;
- write a point of a convex hull in $\mathbb{R}^n$ as a convex combination of at most $n + 1$ points (Carathéodory's theorem);
- find the dual cone of a cone, and show that the orthant, the second-order cone and the cone of positive semidefinite matrices are self-dual;
- compute the projection onto a box, a ball, a half-space and the standard simplex, and test a candidate with the obtuse angle criterion;
- separate a point from a closed convex set, and find a supporting hyperplane at a boundary point;
- prove Farkas's lemma, and find a certificate that a linear system has no solution;
- find the extreme points of a polyhedron from its active constraints, and count the vertices and facets of the cube, the cross-polytope and the simplex.

## Prerequisites

From N2 you need the [[euclidean-norm|Euclidean norm]] (@def:euclidean-norm) and other [[norm|norms]] (@def:rn-norm), [[hyperplane|hyperplanes]] (@def:hyperplane) and the distance to a hyperplane (@prop:rn-distance-hyperplane). You also need [[open-set|open]] and [[closed-set|closed sets]], the [[interior|interior]], the [[closure|closure]] and the [[boundary|boundary]] (@def:open-set, @def:closed-set, @def:interior, @def:closure, @def:boundary). Last, you need [[compact-set|compact sets]] (@def:compact-rn) with the theorems of Heine and Borel (@thm:heine-borel), Bolzano and Weierstrass (@thm:bolzano-weierstrass-rn) and the extreme value theorem (@thm:extreme-value-rn), and the [[convex-set|convex sets]] of @sec:top-connected. From N3 you need [[complete-metric-space|complete metric spaces]] (@def:cmpl-complete) and [[lipschitz-map|Lipschitz maps]] (@def:mcont-lipschitz). From A1 you need the [[inner-product|inner product]] (@def:inner-product), the [[orthogonal-projection|orthogonal projection]] onto a subspace (@def:orthogonal-projection, @thm:best-approximation), [[positive-semidefinite|positive semidefinite]] matrices (@def:positive-semidefinite) and the spectral theorem (@thm:spectral-real). From A2 you need [[linear-functional|linear functionals]] and the [[dual-space|dual space]] (@def:dual-functional, @def:dual-space), and the hyperplanes through 0 as their kernels (@prop:dual-hyperplane).
