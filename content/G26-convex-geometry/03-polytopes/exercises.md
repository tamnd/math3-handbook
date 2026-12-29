---
title: Exercises
---

::: exercise exr:pltp-five-points {level=1}
Find the vertices and the facet inequalities of $\operatorname{conv}\{(0, 0), (2, 0), (3, 2), (1, 3), (1, 1)\}$.
:::

::: exercise exr:pltp-four-rows {level=1}
Find the vertices of $\{ x \in \mathbb{R}^2 : x_1 \ge 0, \ x_2 \ge 0, \ x_1 + 2x_2 \le 4, \ 3x_1 + x_2 \le 6 \}$.
:::

::: exercise exr:pltp-hexagon-polar {level=1}
Find the polar of the regular hexagon with the vertices $(\cos(k\pi/3), \sin(k\pi/3))$, $k = 0, \dots, 5$.
:::

::: exercise exr:pltp-cross-facets {level=1}
Find the facets of the cross-polytope $\operatorname{conv}\{\pm e_1, \dots, \pm e_n\}$ and their inequalities.
:::

::: exercise exr:pltp-segments {level=1}
Describe the sum of two segments in $\mathbb{R}^2$, and the sum of three segments with pairwise independent directions.
:::

::: exercise exr:pltp-compute-elimination {level=2 compute=true}
Eliminate $z$ from $z \ge 0$, $x + z \le 2$, $y + z \le 2$, $x + y - z \le 1$, $x \ge 0$, $y \ge 0$. Find the vertices of the projection, and the rows that you can drop. Check with a program.
:::

::: exercise exr:pltp-farkas-rows {level=2}
Show that $\langle a_i, x \rangle \le b_i$, $i = 1, \dots, m$, has no solution if and only if some $\lambda \ge 0$ has $\sum_i \lambda_i a_i = 0$ and $\sum_i \lambda_i b_i < 0$.
:::

::: exercise exr:pltp-products {level=2}
Let $0$ be interior in the polytopes $P \subseteq \mathbb{R}^p$ and $Q \subseteq \mathbb{R}^q$. Let $P \oplus Q = \operatorname{conv}(P \times \{0\} \cup \{0\} \times Q)$. Show that $(P \times Q)^\circ = P^\circ \oplus Q^\circ$ and $(P \oplus Q)^\circ = P^\circ \times Q^\circ$.
:::

::: exercise exr:pltp-lean-interval {level=2 lean=true}
State and prove in Lean that the convex hull of a nonempty finite set $s \subseteq \mathbb{R}$ is $[\min s, \max s]$.
:::

::: exercise exr:pltp-simple-and-simplicial {level=2}
Let $P$ be simple and simplicial of dimension $d \ge 3$. Show that $P$ is a simplex.
:::

::: exercise exr:pltp-birkhoff-edges {level=2}
Show that $[P_\sigma, P_\tau]$ is an edge of $B_n$ if and only if $\sigma^{-1}\tau$ is one cycle. Find $f_1(B_3)$.
:::

::: exercise exr:pltp-permutahedron-rows {level=2}
Show that $\Pi_n = \{ x : \sum_i x_i = n(n+1)/2, \ \sum_{i \in S} x_i \ge |S|(|S|+1)/2 \text{ for } \varnothing \ne S \subsetneq \{1, \dots, n\} \}$.
:::

::: exercise exr:pltp-line-free {level=2}
Show that a nonempty H-polyhedron in $\mathbb{R}^n$ that contains no line has a point with $n$ independent active rows.
:::

::: exercise exr:pltp-simplex-section {level=3}
Show that each polytope with interior points is the image under an injective affine map of a section of a simplex by an affine subspace.
:::

::: exercise exr:pltp-simplex-projection {level=3}
Show that each nonempty polytope is a linear image of a simplex, and that each nonempty polytope $P = -P$ is a linear image of a cross-polytope.
:::

::: exercise exr:pltp-zonotope-three {level=3}
Let $P \subseteq \mathbb{R}^3$ be a polytope of dimension $3$ whose facets are centrally symmetric. Show that $P$ is a zonotope.
:::

::: exercise exr:pltp-rational {level=3}
Show that a polytope has rational vertices if and only if it is $\{ \langle a_i, x \rangle \le b_i \}$ with rational $a_i$, $b_i$.
:::

::: exercise exr:pltp-mcmullen {level=4 source=henkrichtergebertziegler2017}
The Handbook chapter of Henk, Richter-Gebert and Ziegler states that a nonempty polytope is a zonotope if and only if its 2-faces are centrally symmetric [@henkrichtergebertziegler2017, p. 393]. Prove it. Then let $C = \operatorname{conv}\{ \pm e_i \pm e_j : i < j \} \subseteq \mathbb{R}^4$, the 24-cell. Our program finds that all $24$ facets of $C$ are octahedra. Check this for $F(C, e_1)$ and $F(C, \mathbb{1})$, and show that $C$ is not a zonotope.
:::

## Talk about it

1. Which form of a polytope, points or rows, would you store to compute a projection, a section or a sum?
2. Explain to a friend why the normal fan of $P + Q$ does not depend on the sizes of $P$ and $Q$.
3. Where does this chapter use that a polytope is bounded?

Project: extend the program of @sec:pltp-elimination to compute the f-vectors of $B_4$ and of the permutahedra $\Pi_5$ and $\Pi_6$, and compare them with @prop:pltp-permutahedron.
