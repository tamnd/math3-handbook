---
title: Polyhedra and LP duality
---

How many vertices can we choose in a triangle if no edge may have both ends chosen? One. A linear program for the same question says one and a half. @fig:pldy-opening shows why. The program has a corner whose coordinates are halves, and one more inequality cuts this corner off.

::: figure fig:pldy-opening {fig=c7-pldy-opening width=0.95}
A triangle graph and two polytopes in space. Left: each edge allows at most one of its ends. Middle: the points with $x \ge 0$ and $x_i + x_j \le 1$ for the three edges. This polytope has five corners. The marked one is $(1/2, 1/2, 1/2)$. Right: the inequality $x_1 + x_2 + x_3 \le 1$ cuts it off, and the four corners that stay are integer points.
:::

This picture is the plan of the volume. A combinatorial problem becomes a polytope, and its feasible sets become corners. If we know the inequalities of the polytope, then linear programming solves the problem, and duality proves the answer. Which inequalities are needed, how do we prove that none is missing, and what if there are exponentially many?

Section 2.1 repairs the triangle by hand. Section 2.2 turns every problem with a linear cost into a polytope. Section 2.3 has duality and the lemma of Farkas in the forms that this volume uses. Sections 2.4 and 2.5 study the faces of a polyhedron, from the smallest ones to the facets. Sections 2.6 and 2.7 give two tests for integer corners, one with the optimal values and one with the dual. Section 2.8 optimizes over a polytope with too many inequalities to write down. Section 2.9 does the same in practice, with a loop that adds one inequality at a time.

## Goals

After this chapter you can:

- write a combinatorial problem as a linear program over the hull of its incidence vectors;
- write the dual of a program with inequalities, equations and free unknowns, and use complementary slackness;
- find the faces of a polyhedron and their dimensions, and test if an inequality defines a facet;
- prove that a polyhedron is integral with the theorem of Edmonds and Giles or with a totally dual integral system, and say why total dual integrality belongs to the system and not to the polyhedron;
- state the separation problem of a family of inequalities, and explain how the ellipsoid method uses it;
- run a cutting loop with the dual simplex method in exact fractions.

## Prerequisites

From C4 you need polyhedra and their [[extreme-point|extreme points]] (@prop:cvxs-extreme-active), the [[farkas-lemma-cones|lemma of Farkas]] (@thm:cvxs-farkas), [[linear-program|linear programs]] in standard form, the [[simplex-method|simplex method]] (@alg:lpsx-tableau) and the duality theorem (@thm:lpsx-duality). From A1 you need the [[rank-of-matrix|rank]] of a matrix (@def:rank) and determinants. Section 2.8 uses positive definite matrices.
