---
title: Exercises
---

::: exercise exr:shom-dd-triangle {level=1}
Let $X$ be the ordered simplicial complex of all nonempty subsets of $\{ 0, 1, 2 \}$.

1. Write $\partial [0, 1, 2]$ and $\partial \partial [0, 1, 2]$ term by term, and check that each vertex occurs twice with opposite signs.
2. Write the matrices $D_1$ and $D_2$ of $\partial_1$ and $\partial_2$ in the bases of @ex:shom-triangle, and check that $D_1 D_2 = 0$.
3. Find the homology of $X$, and explain the answer by @cor:shom-contractible.
:::

::: exercise exr:shom-three-points {level=1}
Let $X = \{ p, q, r \}$ with the discrete topology.

1. Describe all singular $n$-simplices of $X$, and show that $C(X)$ is the direct sum of three copies of the complex of a point.
2. Find $H_n(X)$ and $\tilde{H}_n(X)$ for all $n$.
3. Find $H_0(\mathbb{Q})$, where $\mathbb{Q}$ has the topology of a subspace of $\mathbb{R}$.
:::

::: exercise exr:shom-triangle-boundary {level=1}
The boundary of a triangle is a circle.

1. Compute the simplicial homology of the complex with the vertices $0$, $1$, $2$ and the edges $[0, 1]$, $[0, 2]$, $[1, 2]$, by @alg:shom-homology.
2. Compute it for the Delta complex of the circle with one vertex and one edge.
3. Compute it for the Delta complex with two vertices $u$, $w$ and two edges, both from $u$ to $w$. Give a generator of $H^\Delta_1$ in each case.
:::

::: exercise exr:shom-euler-count {level=1}
Compute $V - E + F$ for the icosahedron and for the cylinder $S^1 \times I$ cut into $6$ triangles with $6$ vertices. Use the Betti numbers of $S^2$ and of $S^1$, and @eq:shom-euler, to explain both values.
:::

::: exercise exr:shom-lean-triangle {level=1 lean=true}
Prove in Lean that $D_1 D_2 = 0$ for the boundary of the triangle $[0, 1, 2]$. The rows of `d1` are the vertices $0$, $1$, $2$ and its columns the edges $[0, 1]$, $[0, 2]$, $[1, 2]$. The column `d2` is $\partial [0, 1, 2] = [1, 2] - [0, 2] + [0, 1]$.

```lean
import Mathlib.LinearAlgebra.Matrix.Notation

def d1 : Matrix (Fin 3) (Fin 3) ℤ := !![-1, -1, 0; 1, 0, -1; 0, 1, 1]

def d2 : Matrix (Fin 3) (Fin 1) ℤ := !![1; -1; 1]

example : d1 * d2 = 0 := by
  sorry
```
:::

::: lean exr:shom-lean-triangle
:::

::: exercise exr:shom-wedge {level=2}
Give $S^1 \vee S^1$ the Delta complex structure with one vertex $v$ and two edges $a$ and $b$.

1. Compute its simplicial homology.
2. Give it a simplicial complex structure, with the fewest vertices you can, and compute again by @alg:shom-homology.
3. Use @cor:shom-h1-examples to check $H_1$. Which elements of $\pi_1$ lie in the kernel of the Hurewicz homomorphism?
:::

::: exercise exr:shom-klein-again {level=2}
The Klein bottle is also the square with the word $a a b b$ (@prop:cw-klein-rp2 shows that it is $\mathbb{R}P^2 \# \mathbb{R}P^2$).

1. Show that a cut of the square by one diagonal does not give a Delta complex: one of the two triangles has its three arrows round a cycle. Cut the square instead into four triangles by both diagonals, with a new vertex at the centre, and put the centre last in each triangle.
2. Compute its simplicial homology, and compare with @prop:shom-klein.
3. Find a $1$-cycle whose class has order $2$, and draw it on the square.
:::

::: exercise exr:shom-chain-homotopic {level=2}
Let $C$ and $D$ be chain complexes.

1. Show that chain homotopy is an equivalence relation on the chain maps $C \to D$.
2. Show that if $f \simeq f'$ by $s$ and $g \colon D \to E$ is a chain map, then $g f \simeq g f'$ by $g s$.
3. Let $C$ be $0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to 0$ in the degrees $1$ and $0$. Show that the identity of $C$ is not chain homotopic to $0$, though both induce the same map on $H_1(C) = 0$. Which maps do they induce on $H_0(C)$?
:::

::: exercise exr:shom-reduced-point {level=2}
1. Write the augmented chain complex of a point, and show directly that it is exact.
2. Show that $\tilde{H}_n(X) = 0$ for all $n$ exactly when $X$ is path connected and $H_n(X) = 0$ for all $n \ge 1$.
3. Let $x_0 \in X$. Show that $\tilde{H}_n(X)$ is isomorphic to the homology of the quotient complex $C(X) / C(\{ x_0 \})$. Use the constant map $X \to \{ x_0 \}$, which is a retraction.
:::

::: exercise exr:shom-mobius {level=2}
The Möbius band is the square $[0, 1]^2$ with $(0, t) \sim (1, 1 - t)$.

1. Cut it into two triangles, and give it a Delta complex structure.
2. Compute its simplicial homology.
3. Compare with the homology of $S^1$ that @thm:shom-homotopy-invariance and @cor:shom-h1-examples give. Which $1$-cycle along the edge of the band is homologous to twice a generator?
:::

::: exercise exr:shom-dunce-hat {level=2}
The dunce hat is the triangle with its three edges glued by the word $a a a^{-1}$.

1. Cut the triangle into triangles so that the result is a Delta complex. Use as few as you can.
2. Compute its simplicial homology.
3. Use @thm:shom-hurewicz and @prop:cw-presentation to check $H_1$. The dunce hat is contractible. Is that consistent with your answer?
:::

::: exercise exr:shom-compute-snf {level=2 compute=true}
Use the functions `Boundary`, `SNF` and `Homology` of `examples/G5/homology/homology.go`.

1. Compute the homology of the $7$-vertex torus of @fig:cw-triangulation, of the $6$-vertex projective plane of @sec:shom-simplicial, and of the boundary of the $4$-simplex.
2. Print the invariant factors of each boundary matrix, and check @eq:shom-euler in each case.
3. Remove one triangle from the $7$-vertex torus and compute again. Explain why $b_2$ drops to $0$ while $b_1$ stays $2$.
:::

::: exercise exr:shom-prism-proof {level=3}
This exercise checks @thm:shom-homotopy-invariance by the prism in low degrees.

1. For $n = 1$, write $P \sigma$ as two singular $2$-simplices, and list the six edges of their boundaries with signs. Check that $\partial P \sigma + P \partial \sigma = g \circ \sigma - f \circ \sigma$.
2. For $n = 2$, write $P \sigma$ as three singular $3$-simplices, and check the same identity. Draw the twelve faces on @fig:shom-prism.
3. Deduce @thm:shom-homotopy-invariance for $H_1$ from parts 1 and 2 without @prop:shom-prism.
:::

::: exercise exr:shom-hurewicz-proof {level=3}
Let $X$ be path connected, and let $\Phi$ and $\gamma_x$ be as in the proof of @thm:shom-hurewicz.

1. Show that $\Phi$ restricted to $Z_1(X)$ induces a homomorphism $\bar{\Phi} \colon H_1(X) \to \pi_1(X, x_0)^{\mathrm{ab}}$.
2. Show that $\bar{\Phi} \circ \bar{h}$ is the identity, where $\bar{h}$ is the map that $h$ induces on the abelianization.
3. Show that $\bar{h} \circ \bar{\Phi}$ is the identity, by the computation of the proof that $h$ is onto.
4. Show that $\bar{\Phi}$ does not depend on the choice of the paths $\gamma_x$.
:::

::: exercise exr:shom-torus-ranks {level=3}
Let $X$ be the $7$-vertex torus of @fig:cw-triangulation, with the triangles $\{ i, i+1, i+3 \}$ and $\{ i, i+2, i+3 \}$ modulo $7$.

1. Show that $r_1 = 6$, since the $1$-skeleton is a connected graph with $7$ vertices.
2. Show that the $2$-cycles form a group of rank $1$: if a $2$-cycle has the coefficient $m$ at one triangle, then it has $\pm m$ at the neighbours. Conclude that $r_2 = 13$.
3. Deduce $b_1 = 2$, and show that $H_1$ has no torsion by @thm:shom-simplicial-singular and @cor:shom-h1-examples.
:::

::: exercise exr:shom-genus-two {level=3}
The surface $M_2$ is the octagon with the word $a_1 b_1 a_1^{-1} b_1^{-1} a_2 b_2 a_2^{-1} b_2^{-1}$.

1. Cut the octagon into $6$ triangles by the diagonals from one corner. Show that the result, with one vertex, $9$ edges and $6$ triangles, is a Delta complex for a suitable order of the vertices of each triangle.
2. Compute its simplicial homology.
3. Check that $\chi = -2$, and compare with the table of @sec:shom-comparison.
:::

::: exercise exr:shom-poincare1900 {level=4 source=poincare1900}
Poincaré [@poincare1900] computed Betti numbers from incidence matrices modulo primes, and found the torsion coefficients when the counts modulo different primes disagreed. Let $C$ be a chain complex with $C_n = \mathbb{Z}^{c_n}$, and let $p$ be a prime. Reduce the boundary matrices modulo $p$, and let $b_n^{(p)}$ be the dimension of the homology over the field $\mathbb{Z}/p$.

1. Show that $b_n^{(p)} = b_n + t_n(p) + t_{n-1}(p)$, where $t_n(p)$ is the number of torsion coefficients of $H_n(C)$ divisible by $p$.
2. Find $b_n^{(2)}$ and $b_n^{(3)}$ for $\mathbb{R}P^2$ and for the Klein bottle.
3. Show that $\sum_n (-1)^n b_n^{(p)} = \sum_n (-1)^n b_n$ for each prime $p$.
4. The projective plane and a point have the same Betti numbers over $\mathbb{Q}$. Which prime tells them apart?
:::

::: exercise exr:shom-noether1925 {level=4 source=noether1925}
Noether [@noether1925] pointed out that the Betti numbers and the torsion coefficients are the invariants of a group, and that the groups carry more information than the numbers. Here are three examples of this extra information.

1. Show that the map $z \mapsto z^2$ of $S^1$ induces multiplication by $2$ on $H_1(S^1) \cong \mathbb{Z}$. Can the Betti numbers of the two circles see this map?
2. Let $i \colon S^1 \to T^2$ be the inclusion of the circle $a$ of @fig:shom-torus-delta, and $q \colon T^2 \to S^1$ the projection onto the circle $a$. Compute $i_*$ and $q_*$ on $H_1$.
3. Let $f \colon K \to S^1$ be a map. Show that $f_*$ is $0$ on the torsion of $H_1(K)$. Show that there is a map $K \to S^1$ with $f_*$ onto, using the circle bundle structure of the Klein bottle.
4. Explain why a statement such as $H_1(X) \cong \pi_1(X, x_0)^{\mathrm{ab}}$ cannot be expressed by the Betti numbers and the torsion coefficients only.
:::
