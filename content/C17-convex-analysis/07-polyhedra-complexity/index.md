---
title: "Polyhedra and the complexity of linear programming"
---

A [[linear-program|linear program]] with $m$ inequalities in $n$ unknowns has a polyhedron as its feasible set. The [[simplex-method|simplex method]] walks along its edges (@fig:lpcx-cube), and with Dantzig's rule it visits all $2^n$ vertices of the cube of Klee and Minty. This chapter asks two questions about this picture. Can a linear program be solved in time that is polynomial in the size of its data? How many edges does a walk between two vertices need? The answer to the first question is yes: the ellipsoid method of Khachiyan does it. For the second question, we prove the bound $(n - d)^{\log_2 d}$ of Kalai, Kleitman and Todd. We also construct the polytope of Santos, which breaks the bound $n - d$ that Hirsch proposed in 1957.

::: figure fig:lpcx-cube {fig=c17-lpcx-cube width=0.55}
The cube $[0, 1]^3$ with $6$ facets. The thick walk $0, e_1, e_1 + e_2, \mathbf{1}$ has $3$ edges, and no shorter walk from $0$ to $\mathbf{1}$ exists, since each edge changes one coordinate.
:::

The tools are the faces of a polyhedron, the affine lemma of Farkas, the error bound of Hoffman, and bounds for the sizes of the numbers in a vertex. The programs are in `examples/C17/polyhedra/`. They compute vertices, edges and distances with exact integers.

## Goals

After this chapter you can:

- describe the faces of a polyhedron by its tight inequalities, and find a strictly complementary pair of optimal solutions;
- bound the distance to a polyhedron by the violation of its inequalities;
- bound the sizes of the numbers in the vertices of a rational system;
- run the ellipsoid method, and prove that it decides feasibility in $O(n^2 L)$ steps;
- prove the bound $(n - d)^{\log_2 d}$ for the diameter of a polyhedron;
- build from a spindle a longer one, with one more dimension and one more facet, and use this to break Hirsch's bound.

## Prerequisites

From C4 you need polyhedra and their extreme points (@def:cvxs-polyhedron, @prop:cvxs-extreme-active, @prop:cvxs-pointed) and the lemma of Carathéodory for cones (@lem:cvxs-caratheodory-cone). You need the projection onto a closed convex set (@thm:cvxs-projection) and Farkas's lemma (@thm:cvxs-farkas, @cor:cvxs-farkas-inequalities). You also need linear programs in standard form, their duals and their basic solutions (@def:lpsx-standard-form, @def:lpsx-dual, @prop:lpsx-bfs-extreme). Last, you need the duality theorem (@thm:lpsx-duality), complementary slackness (@prop:lpsx-complementary-slackness), the four cases (@prop:lpsx-four-cases) and the cube of Klee and Minty (@prop:lpsx-klee-minty).

In this chapter $A$ is an $m \times n$ matrix with rows $a_1^{\mathsf T}, \dots, a_m^{\mathsf T}$, and $P = \{ x \in \mathbb{R}^n : A x \le b \}$. For $I \subseteq [m] = \{ 1, \dots, m \}$, the matrix $A_I$ has the rows $a_i^{\mathsf T}$ with $i \in I$. Norms are Euclidean.
