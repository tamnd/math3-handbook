---
title: Exercises
---

::: exercise exr:tlie-dtheta-components {level=1}
Let $\eta = x \, dy - y \, dx$ on $\mathbb{R}^2$. Find the components of $\eta$ in the polar coordinates $(r, t)$, with $x = r\cos t$ and $y = r\sin t$. Compute $\eta(X)$ for the rotation field $X = -y \, \partial_x + x \, \partial_y$ and for the scaling field $x \, \partial_x + y \, \partial_y$. Is $\eta$ the differential of a function?
:::

::: exercise exr:tlie-equator-length {level=1}
Use the round metric @eq:tlie-round-metric in the stereographic chart to compute the length of the curve $c(t) = (\cos t, \sin t)$, $0 \le t \le 2\pi$. Which curve on $S^2$ is it? Then compute the length of $c_\rho(t) = (\rho\cos t, \rho\sin t)$, and find the $\rho$ with the largest length.
:::

::: exercise exr:tlie-lie-function {level=1}
Let $X = x \, \partial_x + 2y \, \partial_y$ on $\mathbb{R}^2$ and $f = x^2 y$. Find the flow of $X$, compute $\theta_t^* f = f \circ \theta_t$, and check that its derivative at $t = 0$ is $Xf$. Then compute $\theta_t^*(dx \otimes dy)$ and $\mathcal{L}_X(dx \otimes dy)$.
:::

::: exercise exr:tlie-polar-metric {level=1}
On the plane minus a ray, the Euclidean metric is $dr^2 + r^2 \, dt^2$ by @eq:tlie-polar-metric.

1. Find the musical isomorphisms in these coordinates: compute $(\partial_r)^\flat$, $(\partial_t)^\flat$, $(dr)^\sharp$ and $(dt)^\sharp$.
2. Use @eq:tlie-gradient-coordinates to show that $\operatorname{grad} f = f_r \, \partial_r + r^{-2} f_t \, \partial_t$.
3. Compute $\operatorname{grad} t$, and compare it with the formula of the Euclidean gradient of the angle.
:::

::: exercise exr:tlie-round-stereo {level=2}
The south chart $\varphi_S$ of $S^2$ has $\varphi_S \circ \varphi_N^{-1}(\mathbf{u}) = \mathbf{u}/|\mathbf{u}|^2$.

1. Show that the round metric in the south chart is again $4(dw_1^2 + dw_2^2)/(1 + |\mathbf{w}|^2)^2$. Use the symmetry $(x, y, z) \mapsto (x, y, -z)$ of $S^2$.
2. Check the result with the change of components @eq:tlie-change-of-components for the inversion $\mathbf{w} = \mathbf{u}/|\mathbf{u}|^2$.
:::

::: exercise exr:tlie-torus-metric {level=2}
Let $\mathbf{x}(u, v) = ((a + b\cos v)\cos u, (a + b\cos v)\sin u, b\sin v)$ with $a > b > 0$.

1. Derive the metric @eq:tlie-torus-metric of the torus of revolution.
2. The area of a region in a chart is $\int \sqrt{\det(g_{ij})} \, du \, dv$. Show that the torus has the area $4\pi^2 ab$.
3. Compute the lengths of the outer circle $v = 0$, of the inner circle $v = \pi$ and of the circles $u = \text{const}$.
:::

::: exercise exr:tlie-angle-closed {level=2}
Let $\omega$ and $\iota$ be as in @prop:tlie-angle-form, and let $c(t) = (\cos t, \sin t)$ for $t \in [0, 2\pi]$.

1. Show that each smooth covector field $\eta$ on $S^1$ is $h \, \iota^*\omega$ for one smooth function $h$ on $S^1$.
2. Put $k = \frac{1}{2\pi} \int_c \eta$. Show that $\eta - k \, \iota^*\omega = df$ for a smooth function $f$ on $S^1$.
3. Conclude that $\eta$ is $df$ for a smooth $f$ exactly when $\int_c \eta = 0$.
:::

::: exercise exr:tlie-bracket-translation {level=2}
1. Let $X = \partial_x$ on $\mathbb{R}^n$, with the flow $\theta_t(\mathbf{x}) = \mathbf{x} + t\mathbf{e}_1$. Show that $(\theta_t^* Y)(\mathbf{x}) = Y(\mathbf{x} + t\mathbf{e}_1)$ for each field $Y$, so $\mathcal{L}_X Y = \partial Y/\partial x$. Check this with $[X, Y] = DY \cdot X - DX \cdot Y$.
2. Let $X = -y \, \partial_x + x \, \partial_y$ and $Y = \partial_x$ on $\mathbb{R}^2$, as in @fig:tlie-lie-derivative. Compute $\theta_t^* Y$, differentiate at $t = 0$, and compare with $[X, Y]$.
:::

::: exercise exr:tlie-sphere-gradient {level=2}
Let $h(x, y, z) = z$ on the round $S^2$. Write $h$ in the stereographic chart $\varphi_N$, and use @eq:tlie-gradient-coordinates to show that $\operatorname{grad} h = u \, \partial_u + v \, \partial_v$. Check the result with @prop:tlie-gradient-height at the south pole.
:::

::: exercise exr:tlie-metric-exists {level=3}
Let $M$ be a compact manifold.

1. Use the theorem of Whitney (@thm:pou-whitney) to embed $M$ in some $\mathbb{R}^N$, and show that the induced metric is a Riemannian metric on $M$.
2. Show that the Riemannian metrics on any manifold form a convex cone: if $g_1$ and $g_2$ are metrics and $s, t \ge 0$ are not both $0$, then $s g_1 + t g_2$ is a metric.
3. Is the set of all symmetric $2$-tensor fields that are positive semidefinite at each point closed under sums? Is the set of all nondegenerate symmetric $2$-tensor fields closed under sums?
:::

::: exercise exr:tlie-sphere-distance {level=3}
Let $\mathbf{p}, \mathbf{q} \in S^2$. Show that $d_g(\mathbf{p}, \mathbf{q}) = \arccos(\mathbf{p} \cdot \mathbf{q})$ for the round metric.

1. The great circle arc from $\mathbf{p}$ to $\mathbf{q}$ has this length, so $d_g(\mathbf{p}, \mathbf{q}) \le \arccos(\mathbf{p} \cdot \mathbf{q})$.
2. Let $f(\mathbf{x}) = \arccos(\mathbf{p} \cdot \mathbf{x})$ on $S^2 \setminus \{\pm\mathbf{p}\}$. Show that $\lvert \operatorname{grad} f \rvert_g = 1$.
3. For a piecewise smooth curve $\gamma$ from $\mathbf{p}$ to $\mathbf{q}$, show that $L_g(\gamma) \ge f(\mathbf{q}) - f(\mathbf{p})$. Take care at the times when $\gamma$ passes through $\pm\mathbf{p}$.
:::

::: exercise exr:tlie-killing-stereo {level=3}
In the stereographic chart, the round metric is $g = \lambda \, (du^2 + dv^2)$ with $\lambda = 4/D^2$ and $D = 1 + u^2 + v^2$. Let $X = uv \, \partial_u + \frac12 (1 - u^2 + v^2) \, \partial_v$, which is $L_x$ in this chart.

1. Show that $DX = \begin{pmatrix} v & u \\ -u & v \end{pmatrix}$ and $X\lambda = -8v/D^2$.
2. Show that for a metric $\lambda \bar{g}$ the Killing equation @eq:tlie-killing-equation is $(X\lambda) \, \delta_{ij} + \lambda (\partial_i X^j + \partial_j X^i) = 0$.
3. Conclude that $X$ is a Killing field, without the use of @thm:tlie-killing-sphere.
:::

::: exercise exr:tlie-tori-not-isometric {level=3}
Show that the flat torus @eq:tlie-flat-torus and the torus of revolution @eq:tlie-torus-metric are not isometric, for all $a > b > 0$.

1. Show that each point of the flat torus has a neighbourhood that is isometric to an open set of $\mathbb{R}^2$.
2. Use the Theorema Egregium (@thm:egr-theorema-egregium) to show that the torus of revolution has no such neighbourhood around a point of the outer circle $v = 0$.
3. Explain why the same argument does not work for the circles $v = \pm\pi/2$.
:::

::: exercise exr:tlie-killing-bracket {level=3}
Let $X$ and $Y$ be smooth vector fields and $A$ a smooth covariant tensor field.

1. Use @eq:tlie-lie-formula and the Jacobi identity of @thm:vff-bracket-jacobi to show that $\mathcal{L}_{[X, Y]} A = \mathcal{L}_X \mathcal{L}_Y A - \mathcal{L}_Y \mathcal{L}_X A$.
2. Conclude that the bracket of two Killing fields is a Killing field.
3. Check the result for the Killing fields $\partial_x$ and $-y \, \partial_x + x \, \partial_y$ of $\mathbb{R}^2$.
:::

::: exercise exr:tlie-riemann {level=4 source=riemann1868}
Read Riemann's lecture *Ueber die Hypothesen, welche der Geometrie zu Grunde liegen* [@riemann1868], given in 1854 and printed after his death. How does Riemann describe a manifold of $n$ dimensions? How does he propose to measure the length of a line, and why does he choose the square root of a quadratic form in the differentials? What does he say about the measure of curvature, and how many numbers does he need at each point?
:::

::: exercise exr:tlie-killing {level=4 source=killing1892}
Read the sections of Killing's *Ueber die Grundlagen der Geometrie* [@killing1892] on the motions of a space with a quadratic line element. Which system of equations do the infinitesimal motions satisfy, and how is it related to @eq:tlie-killing-equation? Then prove the following bound. On a connected Riemannian $n$-manifold, show that a Killing field $X$ with $X(p) = 0$ and $DX(p) = 0$ in a chart at $p$ is $0$. Conclude that the Killing fields form a space of a dimension at most $n(n + 1)/2$. Follow the proof of @prop:tlie-killing-plane: the second derivatives of $X$ are determined by $X$ and $DX$.
:::

::: exercise exr:tlie-compute {level=2 compute=true}
The package `examples/G4/metric` has `Length`, `ImageLength`, `LieFormula` and `LieFlow`, with the metrics `RoundStereo` and `Euclid`.

1. The curve $c(t) = (\cos t, \frac12 \sin t)$, $0 \le t \le 2\pi$, is an ellipse in the stereographic chart. Compute its length on $S^2$ with `Length`, and the length of the polygon through the images $\psi(c(t_k))$ in $\mathbb{R}^3$ with `ImageLength`. Do they agree?
2. How fast do the two methods converge? Find the factor by which the error falls when the number of steps doubles.
3. Compute the largest entry of $\mathcal{L}_X g$ for the round metric over the grid of $[-2, 2]^2$ with the step $0.5$, for $X = L_x$ and for the scaling field $u \, \partial_u + v \, \partial_v$. Use both `LieFormula` and `LieFlow`. Which field is a Killing field?
:::

::: exercise exr:tlie-lean {level=2 lean=true}
In Mathlib, `Bundle.RiemannianMetric E` is a family of inner products `g.inner b` on the fibres `E b` of a vector bundle. Each one is a continuous bilinear map, symmetric and positive definite. Two technical fields ask that it gives the topology of the fibre. Show that twice a Riemannian metric is a Riemannian metric.

```lean
example {B : Type*} [TopologicalSpace B] {F : Type*} [NormedAddCommGroup F] [NormedSpace ℝ F]
    {E : B → Type*} [TopologicalSpace (Bundle.TotalSpace F E)]
    [∀ b, TopologicalSpace (E b)] [∀ b, AddCommGroup (E b)] [∀ b, Module ℝ (E b)]
    [∀ b, IsTopologicalAddGroup (E b)] [∀ b, ContinuousConstSMul ℝ (E b)]
    [FiberBundle F E] [VectorBundle ℝ F E] (g : Bundle.RiemannianMetric E) :
    ∃ g' : Bundle.RiemannianMetric E, ∀ b (v w : E b), g'.inner b v w = 2 * g.inner b v w := by
  sorry
```
:::

::: lean exr:tlie-lean
:::
