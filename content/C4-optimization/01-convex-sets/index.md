---
title: Convex sets and separation
---

A farm feeds its animals with two foods. One kilogram of the first food contains 2 units of a nutrient $N_1$, 1 unit of $N_2$ and 1 unit of $N_3$. One kilogram of the second food contains 1 unit of $N_1$, 1 unit of $N_2$ and 3 units of $N_3$. Each animal needs at least 4 units of $N_1$, 3 units of $N_2$ and 6 units of $N_3$ a day. If it eats $x$ kilograms of the first food and $y$ kilograms of the second, the diet is enough when
$$ 2x + y \ge 4 , \qquad x + y \ge 3 , \qquad x + 3y \ge 6 , \qquad x \ge 0 , \quad y \ge 0 . $$ {#eq:cvxs-diet}
Each inequality keeps one side of a line, a half-plane. @fig:cvxs-opening shows the five half-planes and the region that they cut out. The region has the corners $(0, 4)$, $(1, 2)$, $(\frac32, \frac32)$ and $(6, 0)$, and it goes on without end up and to the right.

::: figure fig:cvxs-opening {fig=c4-cvxs-opening width=0.8}
The diets $(x, y)$ that satisfy @eq:cvxs-diet. Each line is the edge of one half-plane, and the tinted region is the part of the plane on the correct side of all of them. Its corners are $(0, 4)$, $(1, 2)$, $(\frac32, \frac32)$ and $(6, 0)$. The dashed line is $3x + 2y = 7$: it touches the region at $(1, 2)$ only, so $(1, 2)$ is the cheapest diet when the foods cost 3 and 2 a kilogram.
:::

Let the first food cost 3 and the second 2 a kilogram. The cheapest diet minimizes $3x + 2y$ on the region. The lines $3x + 2y = c$ are parallel, and as $c$ grows they sweep over the plane. The first line that meets the region is $3x + 2y = 7$, and it meets the region only at the corner $(1, 2)$. So the cheapest diet costs 7. Why can we be sure that no diet costs less? Add the first two demands: $(2x + y) + (x + y) \ge 4 + 3$, which is $3x + 2y \ge 7$. So every diet costs at least 7, and $(1, 2)$ costs exactly 7. The pair of multipliers $(1, 1)$, one for each of the first two demands and 0 for the third, is a proof that 7 is the minimum.

The whole book grows from this picture. The region is a convex set: with two diets it contains every mix of them. The minimum is at a corner, an extreme point of the region. The proof of optimality is a sum of the constraints with nonnegative multipliers, and the line $3x + 2y = 7$ separates the region from the points of lower cost. This chapter gives the geometry behind each of these words for sets in $\mathbb{R}^n$. It defines convex sets and their hulls, and cones and their duals. It proves that each point has a nearest point in a closed convex set, and that a point outside a closed convex set can be separated from it by a hyperplane. From separation it proves Farkas's lemma, which says when a system of linear inequalities has no solution and gives a certificate of that. The last sections study polyhedra, the sets cut out by finitely many linear inequalities, and their extreme points. Chapters 3 and 4 turn the multipliers $(1, 1, 0)$ above into the theory of optimality and duality, and Chapter 5 turns the corners into the simplex method.

The programs are in `examples/C4/convex/`, and each figure is drawn by a program in `figs/C4/` that checks its numbers.

## Goals

After this chapter you can:

- decide whether a set is convex, with the definition or with the operations that keep convexity;
- write a point of a convex hull in $\mathbb{R}^n$ as a convex combination of at most $n + 1$ points, and prove Carathéodory's theorem;
- find the dual cone of a cone, and show that the orthant, the second-order cone and the cone of positive semidefinite matrices are self-dual;
- compute the projection onto a box, a ball, a half-space and the standard simplex, and test a candidate with the obtuse angle criterion;
- separate a point from a closed convex set by a hyperplane, and find a supporting hyperplane at a boundary point;
- state and prove Farkas's lemma, and find a certificate that a system of linear inequalities has no solution;
- find the extreme points of a polyhedron from its active constraints, and count the vertices and facets of the cube, the cross-polytope and the simplex.

## Prerequisites

From N2 you need the [[euclidean-norm|Euclidean norm]] (@def:euclidean-norm) and other [[norm|norms]] (@def:rn-norm), [[hyperplane|hyperplanes]] (@def:hyperplane) and the distance to a hyperplane (@prop:rn-distance-hyperplane). You also need [[open-set|open]] and [[closed-set|closed sets]], the [[interior|interior]], the [[closure|closure]] and the [[boundary|boundary]] (@def:open-set, @def:closed-set, @def:interior, @def:closure, @def:boundary). You also need [[compact-set|compact sets]] (@def:compact-rn) with the theorems of Heine and Borel (@thm:heine-borel), Bolzano and Weierstrass (@thm:bolzano-weierstrass-rn) and the extreme value theorem (@thm:extreme-value-rn), and the [[convex-set|convex sets]] of @sec:top-connected. From N3 you need [[complete-metric-space|complete metric spaces]] (@def:cmpl-complete) and [[lipschitz-map|Lipschitz maps]] (@sec:mcont-uniform). From A1 you need the [[inner-product|inner product]] (@def:inner-product), the [[orthogonal-projection|orthogonal projection]] onto a subspace (@def:orthogonal-projection, @thm:best-approximation) and [[positive-semidefinite|positive semidefinite]] matrices (@def:positive-semidefinite). From A2 you need [[linear-functional|linear functionals]] and the [[dual-space|dual space]] (@def:dual-functional, @def:dual-space), and the hyperplanes as their level sets (@prop:dual-hyperplane).
