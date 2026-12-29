---
title: "How far apart can two corners be?"
---

Take the cube $[0, 1]^d$. It is given by the $2d$ inequalities $x_i \ge 0$ and $x_i \le 1$, and each of them gives a facet. Its vertices are the $2^d$ vectors of zeros and ones. Two vertices are joined by an edge exactly when they differ in one coordinate. How many edges does a walk from $0$ to $\mathbf{1} = (1, \dots, 1)$ need?

Each edge changes one coordinate, and all $d$ coordinates must change. So each walk from $0$ to $\mathbf{1}$ has at least $d$ edges. The walk $0, e_1, e_1 + e_2, \dots, \mathbf{1}$ has exactly $d$ edges (@fig:lpcx-cube). For two vertices $u$ and $w$ that differ in $k$ coordinates, the same argument gives the distance $k$. So the largest distance between two vertices of the cube is $d$.

## Why the distance matters

The simplex method moves from a vertex to an adjacent vertex in each pivot. If the start vertex and the optimal vertex are $k$ edges apart, then each pivot rule needs at least $k$ pivots. So the largest distance between two vertices is a lower bound for the number of pivots of the best rule from the worst start. For the cube, $n = 2d$ facets in dimension $d$ give the distance $n - d$.

The **Hirsch conjecture** states that each two vertices of a [[polytope]] of dimension $d$ with $n$ facets are joined by a walk of at most $n - d$ edges. Santos writes that Hirsch communicated it to Dantzig in 1957, that Hirsch had verified it for $n - d \le 4$, and that Dantzig put it in his book of 1963 [@santos2012, Section 1; @dantzig1963, p. 160].

The original question did not separate bounded and unbounded [[polyhedron-convex|polyhedra]]. Klee and Walkup found an unbounded polyhedron of dimension $4$ with $8$ facets and two vertices at distance $5$ (@exr:lpcx-klee-walkup). Santos found a polytope that breaks the bound (@sec:lpcx-spindles). The bound $n - d$ holds in dimension $2$ (@thm:lpcx-diameter) and for the polytopes with vertices in $\{0, 1\}^d$ (@prop:lpcx-zero-one).

A walk on the edges is not the same as a short path in space. In the cube the segment from $0$ to $\mathbf{1}$ lies in the polytope, but it is not an edge: the point $\frac12 \mathbf{1}$ satisfies all $2d$ inequalities strictly. The distance counts edges only.

## The plan of the chapter

@sec:lpcx-faces describes faces by tight inequalities and proves the affine lemma of Farkas. @sec:lpcx-hoffman bounds the distance to a polyhedron, and @sec:lpcx-bits bounds the numbers in its vertices. With these bounds, @sec:lpcx-ellipsoid proves that the ellipsoid method solves linear programs in polynomial time. @sec:lpcx-diameter proves the upper bound for the distances, and @sec:lpcx-spindles builds the counterexample of Santos. @sec:lpcx-strongly-polynomial lists what is known about methods whose number of steps depends only on $m$ and $n$.

::: check chk:lpcx-opening
1. In $[0, 1]^4$, what is the distance from $(1, 0, 0, 1)$ to $(0, 1, 0, 1)$?
2. How many vertices of $[0, 1]^d$ are at distance exactly $k$ from $0$?
3. For the square $[0, 1]^2$, compare the distance $n - d$ with the number of edges of the longest walk that never visits a vertex twice.
:::
