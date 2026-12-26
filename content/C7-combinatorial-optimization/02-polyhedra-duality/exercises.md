---
title: Exercises
---

::: exercise exr:pldy-path {level=1}
The path graph with three vertices has the edges 12 and 23. List its independent sets. Then give a system of inequalities for the polytope of these sets, and check it by a computation of all corners.
:::

::: exercise exr:pldy-route-dual {level=1}
The map of Section 1.1 has the roads AB 5, AC 6, AH 5, BC 5, BE 4, BH 4, CD 5, CF 5, DE 4, DG 4, EH 4, FG 6. The dual of the shortest route from A to G has a free number $\pi_v$ for each town. It is to maximize $\pi_G - \pi_A$ subject to $\lvert \pi_u - \pi_v \rvert \le \ell_{uv}$ for each road $uv$ with the length $\ell_{uv}$. Prove weak duality for this pair directly. Then find numbers $\pi$ and a route that prove each other optimal.
:::

::: exercise exr:pldy-prism {level=1}
Find all faces of the prism $\{x \in \mathbb{R}^3 : x_1 \ge 0, \ x_2 \ge 0, \ x_1 + x_2 \le 1, \ 0 \le x_3 \le 1\}$, and count them by dimension.
:::

::: exercise exr:pldy-triangle-facet {level=1}
Let $P = \{x \in \mathbb{R}^3 : x \ge 0, \ x_1 + x_2 + x_3 \le 1\}$. For each of the valid inequalities $x_1 + x_2 + x_3 \le 1$, $x_1 + x_2 \le 1$, $x_1 \le 1$, $-x_3 \le 0$ and $x_1 + 2x_2 \le 3$, find the face that it defines and the dimension of this face. Which ones are facets?
:::

::: exercise exr:pldy-intersection {level=2}
Prove that the intersection of two faces of a polyhedron $P$ is a face of $P$. Give an inequality that defines it.
:::

::: exercise exr:pldy-integral-faces {level=2}
Prove that each face of an integral polyhedron is an integral polyhedron. Is each facet of a polyhedron that is not integral also not integral?
:::

::: exercise exr:pldy-no-corner {level=2}
1. Let $P$ be the set of the $x \in \mathbb{R}^3$ with $x_1 - x_2 \le 1$, $x_2 - x_3 \le 1$ and $x_3 - x_1 \le 1$. Show that $P$ has no corner, and find its minimal faces. Is $P$ integral?
2. Prove that a nonempty polyhedron has no corner if and only if it contains a line.
:::

::: exercise exr:pldy-sum {level=2}
Let $P$ and $Q$ be nonempty polytopes in $\mathbb{R}^n$ and $P + Q = \{p + q : p \in P, \ q \in Q\}$.

1. Prove that $P + Q$ is a polytope, and that each corner of $P + Q$ can be written as $p + q$ in only one way, with corners $p$ and $q$.
2. Find the corners of $P + Q$ for the square $P = [0, 1]^2$ and the triangle $Q$ with the corners $(0, 0)$, $(1, 0)$, $(0, 1)$.
:::

::: exercise exr:pldy-tdi-equation {level=2}
Let $Ax \le b$ be totally dual integral. Prove that the system stays totally dual integral if its first row $a_1 x \le b_1$ is replaced by the equation $a_1 x = b_1$. Hint: for a given $c$ look at $c + N a_1$ with a large integer $N$.
:::

::: exercise exr:pldy-not-tdi {level=2}
Show that the system $-x_1 \le 0$, $-x_2 \le 0$, $x_1 + 3x_2 \le 3$ describes an integral polyhedron and is not totally dual integral. Add one row so that the polyhedron stays the same and the system becomes totally dual integral.
:::

::: exercise exr:pldy-hilbert {level=2}
Let $d_1, \dots, d_k$ be integer vectors in $\mathbb{R}^n$, and let $H$ be the set of the integer points of $\{\sum_i \lambda_i d_i : 0 \le \lambda_i \le 1\}$.

1. Prove that $H$ is finite and that each integer point of $\operatorname{cone}\{d_1, \dots, d_k\}$ is a sum of elements of $H$ with nonnegative integer multipliers.
2. Find $H$ for $(1, 0)$ and $(1, 3)$. Which elements of $H$ are needed?
:::

::: exercise exr:pldy-ellipsoid-volume {level=2}
For $0 \le t < 1/2$ let $E_t$ be the ellipsoid with the center $t e_1$, the half axis $1 - t$ in the direction $e_1$ and the half axes $s = (1 - t)/\sqrt{1 - 2t}$ in the other directions of $\mathbb{R}^n$, $n \ge 2$. Show that $E_t$ contains the half ball $|u| \le 1$, $u_1 \ge 0$. For which $t$ is its volume smallest?
:::

::: exercise exr:pldy-hermite {level=3}
Let $A$ be an integer matrix with $m$ independent rows and $n$ columns. Prove that there is an integer matrix $U$ with an integer inverse such that $AU = (B \mid 0)$, where $B$ is a lower triangular $m \times m$ matrix with $B_{ii} > 0$ and $0 \le B_{ij} < B_{ii}$ for $j < i$. Give an algorithm. Apply it to the matrix with the rows $(4, 6, 10)$ and $(3, 5, 9)$, and find all integer solutions of $4x_1 + 6x_2 + 10x_3 = 2$, $3x_1 + 5x_2 + 9x_3 = 4$.
:::

::: exercise exr:pldy-tdi-system {level=3}
Prove that each rational polyhedron $P$ is the solution set of a totally dual integral system $Ax \le \beta$ with an integer matrix $A$. Show that for a nonempty $P$ your $\beta$ is integer if and only if $P$ is integral. Use @exr:pldy-hilbert and @prop:pldy-tdi-cones.
:::

::: exercise exr:pldy-feasibility {level=3}
An algorithm says for each system of rational linear inequalities if it has a solution, and nothing more. Use it to find an optimal solution of $\max \{cx : Ax \le b\}$ for rational data, or to say that the program is infeasible or unbounded. How many calls do you need for $m$ rows and $n$ unknowns?
:::

::: exercise exr:pldy-polar {level=4 source="M. Grötschel, L. Lovász and A. Schrijver, Geometric Algorithms and Combinatorial Optimization, 1988, Chapter 6"}
Let $P \subseteq \mathbb{R}^n$ be a polytope with $B(0, r) \subseteq P \subseteq B(0, R)$, where $B(0, r)$ is the ball with the center 0 and the radius $r > 0$. Suppose that a routine finds for each row $c$ a point of $P$ with the largest value $cx$. We build an approximate separation routine for $P$, in exact arithmetic.

1. Let $P^\circ$ be the set of the rows $c$ with $cx \le 1$ for all $x \in P$. Show that it is convex and that $B(0, 1/R) \subseteq P^\circ \subseteq B(0, 1/r)$.
2. Give a separation routine for $P^\circ$ that makes one call.
3. Let $|y| \le R$, $0 < \varepsilon < 1$ and $(1 - \varepsilon) y \notin P$. Show that $K = \{c \in P^\circ : cy \ge 1\}$ contains a ball with the radius $\varepsilon/(2R)$.
4. Apply the ellipsoid method to $K$. Show that after at most $2n(n+1) \ln \frac{2R}{r\varepsilon}$ steps we have a row $c$ with $cx \le 1 \le cy$ for all $x \in P$, or we know that $(1 - \varepsilon) y \in P$.
:::

::: exercise exr:pldy-c5 {level=2 compute=true}
Let $P$ be the polytope of the independent sets of the cycle with 5 vertices. Use the Go package to find the corners and the facets of $P$. Which facet does not come from an edge or from $x \ge 0$? What is the largest value of $x_1 + \dots + x_5$ without it?
:::

::: exercise exr:pldy-lean-hull-min {level=2 lean=true}
State and prove in Lean: for a nonempty finite set $S$ of points in a real vector space and a linear function $f$ there is a point $s \in S$ with $f(s) \le f(x)$ for each $x$ in the convex hull of $S$.
:::

## Talk about it

- *Teach it.* Explain to a friend with the triangle of Section 2.1 why a linear program can give the answer $3/2$ to a question about whole vertices. Then explain what the inequality $x_1 + x_2 + x_3 \le 1$ changes.
- Two people describe the same polytope with different systems. How can both be right? Which rows must their systems share?
- A polytope has a million facets, and a program finds the best corner in a second. Explain to a friend how this can be.
- Project: take a small problem of your own with at most 5 yes-or-no decisions. List the feasible sets, compute the facets of their polytope with the Go package, and explain two of the facets in words.
