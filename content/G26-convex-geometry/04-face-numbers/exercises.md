---
title: Exercises
---

::: exercise exr:fltc-prisms {level=1}
Find the f-vectors of the prism, the pyramid and the bipyramid over an $m$-gon, $m \ge 3$, and check Euler's relation.
:::

::: exercise exr:fltc-cube-euler {level=1}
Show that the cube $[0, 1]^d$ has $f_k = \binom{d}{k} 2^{d-k}$, and check @thm:fltc-euler with @thm:binomial-theorem.
:::

::: exercise exr:fltc-cube-h {level=1}
Find the h-vector of the cube $[0, 1]^d$ with $\ell(x) = x_1 + \dots + x_d$.
:::

::: exercise exr:fltc-edges {level=1}
For which $E$ is there a polytope of dimension $3$ with $E$ edges?
:::

::: exercise exr:fltc-gale-six {level=1}
List the facets of $C(6, 3)$ by Gale's evenness condition.
:::

::: exercise exr:fltc-compute-gale {level=2 compute=true}
Write a program that counts the sets that satisfy Gale's evenness condition, and compare the count with $f_{d-1}(C(n, d))$ of @thm:fltc-upper-bound for $d \le 8$ and $n \le 14$.
:::

::: exercise exr:fltc-small-facet {level=2}
Show that each polytope of dimension $3$ has a facet with at most $5$ edges.
:::

::: exercise exr:fltc-vertex-figure {level=2}
Show that a vertex figure of a simple polytope is a simplex. Show that a polytope of dimension $3$ whose graph is $3$-regular is simple.
:::

::: exercise exr:fltc-lean-h-to-f {level=2 lean=true}
For a simple polytope, show that $\sum_k f_k (x - 1)^k = \sum_i h_i x^{d - i}$. For $d = 3$, state and prove in Lean the formulas for $h_0, \dots, h_3$ in terms of $f_0, \dots, f_3$.
:::

::: exercise exr:fltc-simplicial-four {level=2}
Show that a simplicial polytope of dimension $4$ has $f_3 = f_1 - f_0$ and $f_2 = 2(f_1 - f_0)$.
:::

::: exercise exr:fltc-permutahedron-h {level=2}
Show that $\Pi_n$ is simple and that $h_i(\Pi_n)$ is the number of permutations of $1, \dots, n$ with $i$ descents. Check $h(\Pi_4) = (1, 11, 11, 1)$.
:::

::: exercise exr:fltc-octahedron {level=2}
Find two line shellings of the octahedron $\operatorname{conv}\{ \pm e_1, \pm e_2, \pm e_3 \}$ and an order of its facets that is not a shelling.
:::

::: exercise exr:fltc-eight {level=2}
Show that in a polytope of dimension $3$ the number of vertices of degree $3$ plus the number of triangles among the facets is at least $8$.
:::

::: exercise exr:fltc-only-ds {level=3}
Show that each affine relation that holds for the h-vectors of all simple polytopes of dimension $d$ follows from $h_0 = 1$ and the Dehn-Sommerville relations.
:::

::: exercise exr:fltc-stacked {level=3}
Start from a simplex of dimension $d \ge 2$ and apply @lem:fltc-stacking $n - d - 1$ times. Show that the result is simplicial with $h = (1, n - d, \dots, n - d, 1)$.
:::

::: exercise exr:fltc-zero-one {level=3}
Let the vertices of a polytope $P$ lie in $\{0, 1\}^d$. Show that $G(P)$ has diameter at most $d$, and that the cube has diameter $d$.
:::

::: exercise exr:fltc-facet-count {level=3}
Show that $C(n, d)$ has $\frac{n}{n - e} \binom{n - e}{e}$ facets for $d = 2e$ and $2 \binom{n - e - 1}{e}$ facets for $d = 2e + 1$.
:::

::: exercise exr:fltc-centrally-symmetric {level=4 source=billerabjorner2017}
A polytope $Q$ is centrally symmetric if $Q = -Q$. Stanley proved that a centrally symmetric simplicial polytope of dimension $d$ has $g_i \ge \binom{d}{i} - \binom{d}{i-1}$ for $1 \le i \le \lfloor d/2 \rfloor$ [@billerabjorner2017, Theorem 17.3.9]. Deduce that it has at least $2^d$ facets.
:::

## Talk about it

1. Which steps of this chapter need a simple polytope, and which hold for all polytopes?
2. Explain to a friend why the graph of a cube determines the cube, and why the graph of a cyclic polytope of dimension $4$ does not determine it.

Project: extend the program of @exr:fltc-compute-gale to list the faces of $C(n, d)$ and compute their h-vectors.
