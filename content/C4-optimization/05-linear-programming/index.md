---
title: Linear programming and the simplex method
---

The diet problem of Chapter 1 asks for the cheapest mix of two foods that gives at least $4$, $3$ and $6$ units of three nutrients. With $x$ kilograms of the first food at the price $3$ and $y$ kilograms of the second at the price $2$, it is
$$ \text{minimize } 3x + 2y \quad \text{subject to} \quad 2x + y \ge 4 , \quad x + y \ge 3 , \quad x + 3y \ge 6 , \quad x, y \ge 0 . $$ {#eq:lpsx-diet}
In the plane we can solve it by drawing. The lines $3x + 2y = c$ of equal cost are parallel, and as $c$ falls they slide toward the origin. The last line that still meets the region of diets touches it at the corner $(1, 2)$, with the cost $7$. @fig:lpsx-opening shows the lines.

::: figure fig:lpsx-opening {fig=c4-lpsx-opening width=0.75}
The diet problem @eq:lpsx-diet. The tinted region holds the diets that meet the three demands. Its corners are $(0, 4)$, $(1, 2)$, $(\frac32, \frac32)$ and $(6, 0)$, with the costs $8$, $7$, $\frac{15}2$ and $18$. The lines of the costs $5$, $7$, $10$, $13$ and $16$ are drawn. The line of cost $5$ misses the region, and the accent line of cost $7$ touches it at $(1, 2)$ only.
:::

A real diet has hundreds of foods and dozens of nutrients, and a plan of transport has thousands of routes. Then there is no picture, but two facts of the picture remain. The best point is a corner of the region, and a corner can be found by solving a system of linear equations. The number of corners can be enormous, so it is not practical to try them all. The simplex method of G. Dantzig starts at one corner and moves along an edge to a neighbour with a lower cost, until no neighbour is cheaper. On the diet problem it goes from $(6, 0)$ to $(\frac32, \frac32)$ and then to $(1, 2)$, in two steps. Each step is one elimination step on a table of numbers.

The proof that $(1, 2)$ is optimal is the same as in Chapter 1: the sum of the first two demands is $3x + 2y \ge 7$. The multipliers $(1, 1, 0)$ of this sum solve a second linear program, the dual, and the simplex method computes them in its last table. They are the prices of the nutrients. This chapter proves that the dual always gives such a certificate when the problem has a solution, without Slater's condition.

@sec:lpsx-programs gives examples of linear programs and writes all of them in one standard form. @sec:lpsx-geometry relates the corners to the solutions of linear systems and proves that a corner is optimal. @sec:lpsx-simplex builds the simplex method and its table. @sec:lpsx-degeneracy treats the corners where the method can stall or cycle, and proves that the rule of R. Bland prevents cycling. @sec:lpsx-start finds a first corner. @sec:lpsx-duality proves the duality theorem of linear programming twice and reads the dual solution as prices. @sec:lpsx-applications solves matrix games and transportation problems, and asks how many steps the method takes. @sec:lpsx-link-c3 shows how codes do the linear algebra of a step with an LU factorization.

The programs are in `examples/C4/simplex/`. Each figure is drawn by a program in `figs/C4/` that checks its numbers.

## Goals

After this chapter you can:

- write a problem with linear constraints in standard form with slack variables and split variables;
- find the basic feasible solutions of a system $Ax = b$, $x \ge 0$, and relate them to the corners of the feasible set;
- run the simplex method by hand on a tableau, with the test of optimality, the ratio test and the pivot;
- recognize degenerate pivots and cycling, and prevent cycling with Bland's rule;
- find a first basic feasible solution by phase one, or a certificate that there is none;
- write the dual of a linear program, prove the duality theorem, and use complementary slackness to test a solution;
- read the shadow prices of the constraints from the final tableau;
- solve a matrix game and a transportation problem by linear programming.

## Prerequisites

You need Chapter 1: polyhedra and their extreme points (@prop:cvxs-extreme-active, @prop:cvxs-pointed), Minkowski's theorem for bounded polyhedra (@prop:cvxs-minkowski-weyl-bounded) and Farkas's lemma (@thm:cvxs-farkas). You need weak duality and the dual of a linear program from Chapter 4 (@eq:ldual-lp-dual), and the matrix games of @sec:ldual-saddle. From A1 you need Gauss-Jordan elimination and the rank of a matrix.
