---
title: Exercises
---

::: exercise exr:rsf-ellipsoid {level=1}
Let $a, b, c > 0$ and let $E$ be the ellipsoid $x^2/a^2 + y^2/b^2 + z^2/c^2 = 1$.

1. Let $\mathbf{x}(u, v) = (a\cos v\cos u, \ b\cos v\sin u, \ c\sin v)$ on the set $U$ of @eq:rsf-spherical. Show that $\mathbf{x}_u \times \mathbf{x}_v = \cos v\,(bc\cos v\cos u, \ ac\cos v\sin u, \ ab\sin v)$, and that it is not $\mathbf{0}$ on $U$.
2. Let $L(x, y, z) = (ax, by, cz)$. Show that $L \circ \mathbf{y}$ is a chart of $E$ for each chart $\mathbf{y}$ of $S^2$. Find two charts that cover $E$.
:::

::: exercise exr:rsf-graph-tangent {level=1}
The monkey saddle is the graph of $f(x, y) = x^3 - 3xy^2$. Find the tangent plane and the two unit normals at the point $(1, 1, -2)$, and the tangent plane at the origin.
:::

::: exercise exr:rsf-level-normal {level=1}
Let $A > R > 0$ and let $T$ be the torus with the chart $\mathbf{x}(u, v) = \big( (A + R\cos v)\cos u, \ (A + R\cos v)\sin u, \ R\sin v \big)$ of @sec:rsf-gallery. It is the level set $F = R^2$ of $F = \big( \sqrt{x^2 + y^2} - A \big)^2 + z^2$.

1. Show that $\nabla F = 2R\,(\cos v\cos u, \ \cos v\sin u, \ \sin v)$ at the point $\mathbf{x}(u, v)$.
2. Show that $\mathbf{x}_u \times \mathbf{x}_v = R(A + R\cos v)\,\nabla F / \lVert \nabla F \rVert$. So the chart normal and the normal of @prop:rsf-level-orientable are equal.
:::

::: exercise exr:rsf-cylinder {level=2}
Let $C$ be the cylinder $x^2 + y^2 = 1$, with the maps $\mathbf{x}(u, v) = (\cos u, \sin u, v)$ on $(0, 2\pi) \times \mathbb{R}$ and $\mathbf{y}(\bar u, \bar v) = (\cos\bar u, \sin\bar u, \bar v)$ on $(-\pi, \pi) \times \mathbb{R}$.

1. Show that $\mathbf{x}$ and $\mathbf{y}$ are charts and that they cover $C$.
2. Find the change of parameters. Its domain has two pieces. Show that its Jacobian determinant is $1$ on both.
3. Find the chart normal of $\mathbf{x}$, and compare it with the normal of @prop:rsf-level-orientable.
:::

::: exercise exr:rsf-cone-tangent {level=2}
Let $\mathbf{a}$ be a point and $\mathbf{w}$ a smooth curve with $\mathbf{w} \times \mathbf{w}' \ne \mathbf{0}$ on an interval $I$. Let $\mathbf{x}(t, v) = \mathbf{a} + v\,\mathbf{w}(t)$ for $t \in I$ and $v > 0$.

1. Show that $\mathbf{x}$ is regular, and that its tangent plane at $\mathbf{x}(t, v)$ does not depend on $v$.
2. Show that the affine tangent plane $\mathbf{p} + T_{\mathbf{p}}S$ contains the vertex $\mathbf{a}$.
3. Check both facts on the cone $x^2 + y^2 = z^2$, $z > 0$, with @cor:rsf-level-tangent.
:::

::: exercise exr:rsf-saddle-ruled {level=2}
Let $S$ be the surface $z = xy$.

1. Let $\mathbf{p} = (a, b, ab)$. Find all directions $\mathbf{d}$ such that the line $\mathbf{p} + s\mathbf{d}$ lies in $S$. Show that there are two, so that $S$ is doubly ruled.
2. Write $S$ as a ruled surface @eq:rsf-ruled in two ways, and check @eq:rsf-ruled-normal.
:::

::: exercise exr:rsf-helix-tube {level=2}
Let $a > 0$, $b \in \mathbb{R}$ and let $\boldsymbol{\beta}$ be the helix $(a\cos t, a\sin t, bt)$. Find its curvature and torsion. For which radii $r$ is the map @eq:rsf-tube of the tube about $\boldsymbol{\beta}$ regular at each point? Compare with the torus for $b = 0$.
:::

::: exercise exr:rsf-torus-height {level=2}
Let $h(x, y, z) = x$ on the torus $T$ of @exr:rsf-level-normal.

1. Write $h$ in the chart, and find the points where $dh_{\mathbf{p}} = 0$.
2. Show that these are the points where the normal is $\pm\mathbf{e}_1$, and find the values of $h$ there. Which of them are the largest and the smallest value of $h$?
:::

::: exercise exr:rsf-stereo-diffeo {level=2}
Let $P$ be the plane $z = 0$, a regular surface.

1. Show that $\pi_{\mathbf{n}}$ of @eq:rsf-stereo is a diffeomorphism of $S^2 \setminus \{\mathbf{n}\}$ onto $P$.
2. Let $\mathbf{s} = (0, 0, -1)$. Show that $d(\pi_{\mathbf{n}})_{\mathbf{s}}(\mathbf{w}) = \frac12\mathbf{w}$ for $\mathbf{w} \in T_{\mathbf{s}}S^2$, and compare with @eq:rsf-stereo-metric.
:::

::: exercise exr:rsf-enneper {level=2 compute=true}
Let $\mathbf{x}$ be the Enneper patch @eq:rsf-enneper.

1. Show that $\mathbf{x}_u \cdot \mathbf{x}_v = 0$ and $\lVert \mathbf{x}_u \rVert = \lVert \mathbf{x}_v \rVert = 1 + u^2 + v^2$. So the area element is $(1 + u^2 + v^2)^2$.
2. Show that $\mathbf{x}(u, v) = \mathbf{x}(-u, v)$ when $u^2 = 3(1 + v^2)$. So $\mathbf{x}$ is not one to one on a disc of radius more than $\sqrt3$.
3. Use `MinSeparation` with an $80 \times 80$ grid and $\delta = 0.5$ on the squares $[-s, s]^2$ for $s = 1.5, 1.6, 1.7, 1.75, 2$. Where does the value fall, and why there?
:::

::: exercise exr:rsf-lean {level=2 lean=true}
The stereographic chart @eq:rsf-stereo-inverse maps into $S^2$, and the ruled surface $(\cos t - w\sin t, \ \sin t + w\cos t, \ w)$ lies on the hyperboloid $x^2 + y^2 - z^2 = 1$. Complete the proof of both facts. The tactic `field_simp` clears denominators that are not $0$.

```lean
example (u v : ℝ) :
    (2 * u / (u ^ 2 + v ^ 2 + 1)) ^ 2 + (2 * v / (u ^ 2 + v ^ 2 + 1)) ^ 2
      + ((u ^ 2 + v ^ 2 - 1) / (u ^ 2 + v ^ 2 + 1)) ^ 2 = 1 ∧
    ∀ t w : ℝ, (Real.cos t - w * Real.sin t) ^ 2 + (Real.sin t + w * Real.cos t) ^ 2 - w ^ 2 = 1 := by
  sorry
```

Which ruling of @prop:rsf-hyperboloid-ruled is the line with fixed $t$?
:::

::: lean exr:rsf-lean
:::

::: exercise exr:rsf-two-orientations {level=3}
Let $S$ be a path-connected orientable surface with a unit normal field $\mathbf{N}$.

1. Show that each unit normal field on $S$ is $\mathbf{N}$ or $-\mathbf{N}$. So $S$ has exactly two orientations.
2. How many unit normal fields has the sphere without its equator?
:::

::: exercise exr:rsf-abs-not-regular {level=3}
Show that the set $S = \{ z = \lvert x \rvert \}$ is not a regular surface. Use @prop:rsf-local-graph, and test the three coordinate planes at the origin.
:::

::: exercise exr:rsf-compact-normals {level=3}
Let $S$ be a compact regular surface and $\mathbf{w}$ a unit vector. Show that $T_{\mathbf{p}}S = \mathbf{w}^\perp$ at a point $\mathbf{p}$ where $\mathbf{p} \cdot \mathbf{w}$ is largest. Conclude that each unit vector is a normal of $S$ at some point.
:::

::: exercise exr:rsf-mobius-surface {level=3}
Let $M$ and the maps $\mathbf{r}$, $\mathbf{x}$ and $\mathbf{y}$ be as in @sec:rsf-orientation.

1. Show that $\lVert \mathbf{r}_u \times \mathbf{r}_v \rVert \ge 2 + v\cos\frac{u}{2} \ge \frac32$.
2. Show that $\mathbf{x}$ is one to one, that its image is open in $M$, and that its inverse is continuous. Find a formula for $v$ in terms of $x$, $y$, $z$ and $u$.
3. Conclude that $M$ is a regular surface.
:::

::: exercise exr:rsf-gauss-tangent {level=4 source=gauss1827}
Read Articles 3 and 4 of Gauss's *Disquisitiones generales circa superficies curvas* [@gauss1827]. Gauss defines a surface in three ways. Match each with a result of this chapter, and compare his formulas for the normal with ours. Why does he call the third way a particular case of the first two? Which points does he exclude in Article 3, and how does @prop:rsf-cone treat one of them?
:::

::: exercise exr:rsf-gauss-orientation {level=4 source=gauss1827}
Read Article 2 (VII), Article 5 and the end of Article 6 of the same paper [@gauss1827]. How does Gauss choose between the two normals in each of his three ways? Write his rule for the second way as the sign of a determinant, and compare it with @eq:rsf-chart-normal. Why does the sign of his measure of curvature need a definite face of the surface?
:::
