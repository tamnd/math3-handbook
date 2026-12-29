---
title: Polytopes and the Minkowski-Weyl theorem
---

A polytope is the convex hull of finitely many points, as in Chapter 2. A cube is a polytope, and it is also the set of solutions of six linear inequalities. This chapter proves that each polytope has both forms. The list of points makes projections and sums easy, and the list of inequalities makes intersections and sections easy. The Minkowski-Weyl theorem lets us use the better form at each step. @fig:pltp-shadow shows a cube and its shadow, and Section 3.1 finds the shadow from each of the two forms.

::: figure fig:pltp-shadow {fig=g26-pltp-shadow width=0.85}
Left: the cube $[-1, 1]^3$ seen along the diagonal $(1, 1, 1)$. Its outline is a regular hexagon, and the two corners $\pm(1, 1, 1)$ lie on the line of sight through the center. Right: the image of the cube under $\pi(x) = (x_1 - x_3, x_2 - x_3)$. It is the hexagon with the edges $|y_1| = 2$, $|y_2| = 2$ and $|y_1 - y_2| = 2$.
:::

The proof rests on one algorithm. Fourier-Motzkin elimination removes one variable from a system of linear inequalities, and the new system describes the shadow of the old set of solutions. Elimination and the polarity of cones give the whole theorem, and Farkas' lemma follows.

Then we study the faces. A polytope has finitely many faces, each face is the hull of some vertices, and the facets give the shortest list of inequalities. The polar of a polytope turns the order of its faces upside down. The normal fan sorts the directions by the face on which a linear function is greatest, and the fan of a sum is the common refinement of the two fans.

Section 3.7 proves a tool for later chapters. Finitely many polytopes $P_i$ have a common simple polytope $Q$ such that all the sums $P_i + \varepsilon Q$ with $\varepsilon > 0$ are simple and have one normal fan. The chapter ends with zonotopes, the permutahedron and the Birkhoff polytope of doubly stochastic matrices.

## Goals

After this chapter you can:

- eliminate a variable from a system of linear inequalities, and so compute a projection of a polyhedron;
- pass from the vertices of a polytope to its facet inequalities and back, with proofs;
- state and use Farkas' lemma;
- find the faces of a polytope from a system of inequalities, and prove that a face of a face is a face;
- compute the polar of a polytope and match its faces with the faces of the polytope;
- find the normal fan of a polygon and of a sum of polygons;
- move the facets of finitely many polytopes to get simple polytopes with one normal fan;
- count the faces of a zonotope, a permutahedron and a Birkhoff polytope.

## Prerequisites

From Chapter 1 of this book you need convex combinations (@prop:cvxh-combinations), affine hulls and dimension (@def:cvxh-affine-hull), the relative interior (@def:cvxh-relative-interior, @prop:cvxh-relative-interior) and the cone $\operatorname{pos} A$ (@cor:cvxh-caratheodory-cone). You also need separation (@thm:cvxh-separation), closed convex sets as intersections of half-spaces (@cor:cvxh-halfspaces) and Minkowski's theorem on extreme points (@thm:cvxh-minkowski).

From Chapter 2 you need the support function and the faces $F(K, u)$ (@def:cbod-support-function), the rules for support functions (@prop:cbod-support-rules), the Hausdorff distance (@prop:cbod-metric). You also need the faces of a sum (@cor:cbod-face-sum), normal cones (@def:cbod-normal-cone) and exposed faces (@def:cbod-exposed).

From A1 you need the rank of a matrix (@def:rank, @thm:row-rank-column-rank), the rank-nullity theorem (@thm:rank-nullity), Cramer's rule (@cor:cramer) and permutation matrices (@def:permutation-matrix).
