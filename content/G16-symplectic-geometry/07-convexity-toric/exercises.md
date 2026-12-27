---
title: Exercises
---

::: exercise exr:delz-two-spheres {level=1}
Let $T^2$ act on $S^2 \times S^2$ by rotations of the two factors, which have the areas $1$ and $2$. Draw the image of the moment map, and find the weights at the four fixed points.
:::

::: exercise exr:delz-four-triangles {level=1}
Which triangles are Delzant polygons?

1. $(0, 0)$, $(1, 0)$, $(1, 1)$
2. $(0, 0)$, $(3, 0)$, $(0, 2)$
3. $(0, 0)$, $(2, 1)$, $(1, 2)$
4. $(0, 0)$, $(1, 2)$, $(0, 1)$
:::

::: exercise exr:delz-real-two {level=1}
Find all real symmetric $2 \times 2$ matrices with the eigenvalues $1$ and $0$, and the set of their diagonals. How many of them have a given diagonal?
:::

::: exercise exr:delz-cut-volume {level=1}
Blow up $\mathbb{C}P^2$ with line area $3$ at two fixed points of $T^2$, with the sizes $1$ and $\frac32$. Find the volume and the areas of the five spheres over the edges.
:::

::: exercise exr:delz-cp3 {level=2}
Find the polytope of $\mathbb{C}P^3$ with line area $1$ and its inward normals. Check the lattice condition. Read the volume, $\chi$ and the areas of the spheres over the edges.
:::

::: exercise exr:delz-schur {level=2}
Let $P$ be a doubly stochastic matrix and $x = P\lambda$. Show that $x$ is in the convex hull of the vectors $\lambda_\sigma$. This is Schur's half of @thm:delz-schur-horn, by @eq:delz-doubly-stochastic. (Separate a point outside the hull by a vector $\xi$, and order the entries of $\xi$ and $\lambda$.)
:::

::: exercise exr:delz-largest-eigenvalue {level=2}
Derive from @thm:delz-schur-horn that each diagonal entry of a Hermitian matrix is at most its largest eigenvalue $\lambda_1$. Show with moment maps that $a_{11} = \lambda_1$ implies $a_{1j} = 0$ for $j \ne 1$.
:::

::: exercise exr:delz-subcircle {level=2}
Let $T^2$ act on $\mathbb{C}P^2$ with the triangle $(0, 0)$, $(c, 0)$, $(0, c)$ as its image. The integers $m_1, m_2$ define an action of a circle by $t \mapsto (m_1t, m_2t) \in T^2$. Find the image of its moment map. When does the circle have exactly three fixed points?
:::

::: exercise exr:delz-three-fixed-points {level=2}
Let $T^2$ act effectively with a moment map on a compact connected symplectic $4$-manifold. Show that there are at least three fixed points. What is the manifold if there are exactly three? (Use @exr:delz-triangles.)
:::

::: exercise exr:delz-second-betti {level=2}
Let $M$ be a toric manifold of dimension $4$ whose polygon has $d$ sides. Show that $b_2(M) = d - 2$.
:::

::: exercise exr:delz-triangles {level=2}
Show that each Delzant triangle is the image of a triangle $(0, 0)$, $(c, 0)$, $(0, c)$ under a matrix in $GL_2(\mathbb{Z})$ and a translation.
:::

::: exercise exr:delz-circle-valued {level=2}
Let $T^2 = \mathbb{R}^2/\mathbb{Z}^2$ with $\omega = dq \wedge dp$, and let the circle act by $t \cdot (q, p) = (q + 2t, p)$. Find a map $f \colon T^2 \to \mathbb{R}/\mathbb{Z}$ with $df = \omega(\xi_M, \cdot)$ for the generator $\xi$. Show that its fibers are disconnected. Which hypothesis of @thm:delz-convexity fails?
:::

::: exercise exr:delz-first-step {level=3}
Let a Delzant polygon have $d \ge 5$ sides.

1. Let $\nu_p$ and $\nu_q$ be normals with $\det(\nu_p, \nu_q) = 1$ and at least one normal between them, or $\nu_q = -\nu_p$ and at least two between them. Show that some $\nu_j$ between them has $e_j = -1$. (Take a function that is linear and positive between them.)
2. Show that some side has $e_j = -1$. (Start with the longest normal.)
3. Show that the polygon comes from a Delzant polygon with $d - 1$ sides by cutting a corner.
:::

::: exercise exr:delz-twelve {level=3}
Show that $\sum_i e_i = 12 - 3d$ for each Delzant polygon with $d$ sides.
:::

::: exercise exr:delz-real-schur-horn {level=3}
Show that each point of the convex hull of the vectors $\lambda_\sigma$ is the diagonal of a real symmetric matrix with the eigenvalues $\lambda_1, \dots, \lambda_n$. (A rotation in one coordinate plane changes two diagonal entries.)
:::

::: exercise exr:delz-corner-balls {level=4 source=pelayo2006}
A *corner ball* of size $c$ in a toric $4$-manifold is the image of the open ball $\pi\lvert z\rvert^2 < c$ under a corner chart.

1. Find the largest corner ball at each corner of $\Delta_{a, b, k}$.
2. Let $a = b = k = 1$. Show that disjoint corner balls fill at most $\frac23$ of the volume, and that this value occurs.
:::

::: exercise exr:delz-level-set {level=2 compute=true}
For the trapezoid $\Delta_{1, 1, 2}$ write the equations of the level $Z \subset \mathbb{C}^4$. Test them on random points with $\pi\lvert z_i\rvert^2 = s_i(a)$. Then estimate the volume of $M_\Delta$ with random points in a corner chart.
:::

::: exercise exr:delz-lean {level=2 lean=true}
Prove in Lean that the numbers $\lvert u_{ij}\rvert^2$ of a unitary matrix form a doubly stochastic matrix, and that the diagonal of $U\operatorname{diag}(l)U^*$ is an average of $l$.

```lean
open Matrix in
example {n : ℕ} (U : Matrix (Fin n) (Fin n) ℂ)
    (hU : U ∈ unitaryGroup (Fin n) ℂ) (l : Fin n → ℝ) :
    (of fun i j => Complex.normSq (U i j)) ∈ doublyStochastic ℝ (Fin n) ∧
    ∀ i, (U * diagonal (fun j => (l j : ℂ)) * Uᴴ) i i =
      ((∑ j, Complex.normSq (U i j) * l j : ℝ) : ℂ) := by
  sorry
```
:::
