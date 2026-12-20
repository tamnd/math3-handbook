---
title: Exercises
---

::: exercise exr:htpy-letters-word {level=1}
Sort the letters of the word TOPOLOGY, in the sans serif capitals of @fig:htpy-letters, into homotopy types. Find two letters of the word that have the same homotopy type but are not homeomorphic, and prove that they are not homeomorphic.
:::

::: exercise exr:htpy-rn-contract {level=1}
Write a homotopy from the identity of $\mathbb{R}^n$ to the constant map at a point $c$. Check that it is continuous, and that it keeps $c$ fixed at each time.
:::

::: exercise exr:htpy-retract-closed {level=1}
Prove @prop:htpy-retract-closed: a retract $A$ of a Hausdorff space $X$ is closed. (Show that $A = \{ x : r(x) = x \}$ and that the complement is open.) Give an example of a retract of a space that is not Hausdorff which is not closed.
:::

::: exercise exr:htpy-sphere-minus-point {level=1}
Show that $S^n$ minus the north pole $N = (0, \dots, 0, 1)$ is contractible, by the stereographic projection $p(x) = (x_1, \dots, x_n)/(1 - x_{n+1})$ onto $\mathbb{R}^n$, with the inverse $p^{-1}(y) = (2y, |y|^2 - 1)/(|y|^2 + 1)$. What is $S^n$ minus two points, up to homotopy type?
:::

::: exercise exr:htpy-lean-contractible {level=1 lean=true}
Prove in Lean that $\mathbb{R}^n$ is contractible. In Mathlib, `EuclideanSpace ℝ (Fin n)` is $\mathbb{R}^n$, and `ContractibleSpace X` says that $X$ has the homotopy type of a point.

```lean
import Mathlib.Analysis.Convex.Contractible
import Mathlib.Analysis.InnerProductSpace.PiL2

example (n : ℕ) : ContractibleSpace (EuclideanSpace ℝ (Fin n)) := by
  sorry
```
:::

::: exercise exr:htpy-punctured-explicit {level=2}
Let $p \in \mathbb{R}^n$ and $\rho > 0$. Write an explicit deformation retraction of $\mathbb{R}^n \setminus \{ p \}$ onto the sphere $|x - p| = \rho$, and check the three conditions of @def:htpy-deformation-retraction.
:::

::: exercise exr:htpy-into-contractible {level=2}
Let $Y$ be contractible. Show that each map $f \colon X \to Y$ is nullhomotopic, and that any two maps $X \to Y$ are homotopic. Is each map from a contractible space nullhomotopic?
:::

::: exercise exr:htpy-contractible-id {level=2}
Show that a space $X$ is contractible exactly when $X$ is not empty and $\mathrm{id}_X$ is nullhomotopic. Then show that a contractible space is path-connected.
:::

::: exercise exr:htpy-solid-torus {level=2}
Show that the solid torus $S^1 \times D^2$ has a deformation retraction onto the circle $S^1 \times \{ 0 \}$. Then show that the solid torus in $\mathbb{R}^3$ obtained by rotating the disc $(x - 2)^2 + z^2 \le 1$, $y = 0$, about the $z$ axis is homeomorphic to $S^1 \times D^2$.
:::

::: exercise exr:htpy-projective-minus-point {level=2}
The projective plane $\mathbb{R}P^2$ is the disc $D^2$ with $x$ and $-x$ glued for each $x \in S^1$. Show that $\mathbb{R}P^2$ minus the class of the centre deformation retracts onto the image of $S^1$, and that this image is a circle.
:::

::: exercise exr:htpy-cone-cylinder {level=2}
Show that the mapping cylinder of the map from $X$ to a point is homeomorphic to the cone $C X$, and that the mapping cylinder of $\mathrm{id}_X$ is homeomorphic to $X \times I$. Use the universal property of the quotient in both directions.
:::

::: exercise exr:htpy-core-compute {level=2 compute=true}
Use the function `Core` of the Go package `finitespace` on the face spaces of ten complexes. The first five are a point, an edge, a path of three vertices, the boundary of a triangle and the triangle. The other five are the boundary of a square, two triangles on an edge, two triangle boundaries with one common vertex, the theta graph with each edge cut in two, and the boundary of a tetrahedron. List the number of points of each face space and of its core. Which of the cores are one point, and why are those complexes the contractible ones?
:::

::: exercise exr:htpy-mapping-cylinder-proof {level=3}
Prove @thm:htpy-mapping-cylinder. Show that the formula for $H$ respects the gluing $[x, 1] = f(x)$, and that $H$ is continuous on $M_f \times I$ by @lem:htpy-quotient-product. Check that $H$ is a deformation retraction onto $Y$.
:::

::: exercise exr:htpy-disc-hep-proof {level=3}
Complete the proof of @thm:htpy-disc-hep. Show that the two formulas for $r$ agree where $|x| = 1 - t/2$, that $r$ maps $D^n \times I$ into $D^n \times \{ 0 \} \cup S^{n-1} \times I$, and that $r$ fixes the points of this set. Show also that $r(x, t)$ lies on the line through $(0, 2)$ and $(x, t)$.
:::

::: exercise exr:htpy-comb {level=3}
Let $K$ be the comb space. Show that $K$ has a deformation retraction onto each point $(x, 0)$ of its base. Then show that for $0 < y \le 1$ it has no deformation retraction onto the point $(0, y)$, as in @prop:htpy-comb-no-retraction.
:::

::: exercise exr:htpy-triangle-boundary-core {level=3}
Let $X$ be the face space of the boundary of the triangle with the vertices $0$, $1$ and $2$. Draw its Hasse diagram. Show that $X$ has no beat point, so that it is its own core and has $6$ points. Show that $X$ is not homeomorphic to the four point circle, and conclude that the two spaces have different homotopy types. Then find a finite space of $8$ points that is a minimal finite space and is a model of the boundary of a square.
:::

::: exercise exr:htpy-stong {level=4 source=stong1966}
Show that a connected minimal finite space with more than one point has at least four points. Then show that a connected minimal finite space with exactly four points is homeomorphic to the four point circle. (Start at a minimal point $x$, and look at the minimal elements of $\hat{F}_x$.)
:::

::: exercise exr:htpy-mccord {level=4 source=mccord1966}
Let $S$ be the four point circle, with $a, b < c, d$. Its chains $\{ a, c \}$, $\{ a, d \}$, $\{ b, c \}$ and $\{ b, d \}$ are the edges of a square $Q$ with the vertices $a$, $c$, $b$ and $d$, in this order. Define $\mu \colon Q \to S$ by $\mu(v) = v$ at a vertex, and let $\mu(z)$ be the smaller end point of the edge for a point $z$ inside an edge. Show that $\mu$ is continuous, and that $\mu^{-1}(U_v)$ is contractible for each point $v$ of $S$. McCord proved that a map with this property induces isomorphisms on all homotopy groups, and that the same construction works for each finite $T_0$ space.
:::
