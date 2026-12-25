---
title: Exercises
---

::: exercise exr:smf-circle-graph {level=1}
The circle $S^1$ has the four graph charts $\gamma_2^+(x, y) = x$ on $y > 0$, $\gamma_2^-(x, y) = x$ on $y < 0$, $\gamma_1^+(x, y) = y$ on $x > 0$ and $\gamma_1^-(x, y) = y$ on $x < 0$. Find the transition map $\gamma_1^+ \circ (\gamma_2^+)^{-1}$, its domain and its derivative, and check that it is a diffeomorphism onto its image.
:::

::: exercise exr:smf-circle-one-chart {level=1}
Show that $S^1$ has no chart with the domain $S^1$. Give two proofs: one with compactness, and one with connectedness after one point is removed.
:::

::: exercise exr:smf-gr-small {level=1}
Find the dimensions of $\mathrm{Gr}(2, \mathbb{R}^4)$, $\mathrm{Gr}(3, \mathbb{R}^5)$ and $\mathrm{Gr}(k, \mathbb{R}^n)$ for $k = n - 1$. How many coordinate charts does each one have?
:::

::: exercise exr:smf-odd-powers {level=2}
For an odd number $k \ge 1$ let $\psi_k(t) = t^k$, a chart of $\mathbb{R}$ with the domain $\mathbb{R}$. For which odd $k$ and $m$ are $\psi_k$ and $\psi_m$ smoothly compatible? How many different smooth structures on $\mathbb{R}$ do these charts give?
:::

::: exercise exr:smf-stereo-sn {level=2}
Show that the transition map of the two stereographic charts @eq:smf-stereo-n of $S^n$ is $\mathbf{u} \mapsto \mathbf{u}/\lVert \mathbf{u} \rVert^2$ on $\mathbb{R}^n \setminus \{ \mathbf{0} \}$. Show that its Jacobian matrix is $\lVert \mathbf{u} \rVert^{-2} \big( I - 2\mathbf{u}\mathbf{u}^{\mathsf T}/\lVert \mathbf{u} \rVert^2 \big)$, and that its Jacobian determinant is $-\lVert \mathbf{u} \rVert^{-2n}$.
:::

::: exercise exr:smf-circle-charts {level=2}
Show that the angle chart $\alpha_\pi$ of $S^1$ (the inverse of $\theta \mapsto (\cos\theta, \sin\theta)$ on $(-\pi, \pi)$) and the stereographic chart $\varphi_N(x, y) = x/(1 - y)$ are smoothly compatible. Use $\varphi_N(\cos\theta, \sin\theta) = \cos\theta/(1 - \sin\theta)$ and the identity $\cos\theta/(1 - \sin\theta) = \tan(\pi/4 + \theta/2)$.
:::

::: exercise exr:smf-rp1 {level=2}
Let $Q[x : y] = \big( (x^2 - y^2), \ 2xy \big)/(x^2 + y^2)$.

1. Show that $Q$ is a well defined bijection from $\mathbb{R}P^1$ onto $S^1$. Write $x + iy = re^{i\theta}$ and describe $Q$ as $\theta \mapsto 2\theta$.
2. Let $\varphi_1[x : y] = y/x$ and $\varphi_2[x : y] = x/y$ be the affine charts, and let $\sigma_-(x, y) = y/(1 + x)$ and $\sigma_+(x, y) = y/(1 - x)$ be the stereographic charts of $S^1$ from the points $(-1, 0)$ and $(1, 0)$. Show that $\sigma_- \circ Q \circ \varphi_1^{-1}(s) = s$ and $\sigma_+ \circ Q \circ \varphi_2^{-1}(s) = s$.
3. Conclude that $Q$ carries the smooth structure of $\mathbb{R}P^1$ to that of $S^1$.
:::

::: exercise exr:smf-torus-quotient {level=2}
Let $T = \mathbb{R}^2/\mathbb{Z}^2$, with the quotient map $q$. For a point $\mathbf{a} \in \mathbb{R}^2$ let $W_{\mathbf{a}}$ be the open square of side $1$ centred at $\mathbf{a}$, and let $\chi_{\mathbf{a}}$ be the inverse of $q|_{W_{\mathbf{a}}}$, a map from $q(W_{\mathbf{a}})$ to $W_{\mathbf{a}}$.

1. Show that the charts $\chi_{\mathbf{a}}$ form a smooth atlas of $T$, whose transition maps are translations by vectors of $\mathbb{Z}^2$ on each piece of their domains.
2. Show that $E(q(s, t)) = (e^{2\pi i s}, e^{2\pi i t})$ is a bijection of $T$ onto $S^1 \times S^1$ that carries these charts to charts compatible with the products of angle charts. So $T$ and $S^1 \times S^1$ are the same smooth manifold.
:::

::: exercise exr:smf-hemisphere {level=2}
Let $H = \{ (x, y, z) \in S^2 : z \ge 0 \}$. Find charts of $H$ into $\mathbb{H}^2$ at the points of the equator, show that they and the graph chart $\gamma_3^+$ form a smooth atlas, and show that $\partial H$ is the equator.
:::

::: exercise exr:smf-two-subspaces {level=2}
Let $V$ be a real vector space and $A, B$ proper subspaces. Show that $A \cup B \ne V$. Take $\mathbf{a} \in V \setminus A$; if $\mathbf{a} \notin B$ you are done, and otherwise look at $\mathbf{a} + \mathbf{b}$ for a suitable $\mathbf{b}$.
:::

::: exercise exr:smf-gr-dual {level=2}
Let $D(S) = S^\perp$ for a plane $S$ through $0$ in $\mathbb{R}^3$. Show that $D$ is a bijection of $\mathrm{Gr}(2, \mathbb{R}^3)$ onto $\mathbb{R}P^2$. Use the chart of the planes $z = ax + by$, from the splitting with $P$ the $xy$-plane and $Q$ the $z$-axis. Express $D$ in the affine chart $\varphi_3$, and show that it is smooth with a smooth inverse.
:::

::: exercise exr:smf-chart-lemma-conditions {level=3}
Show that conditions 4 and 5 of @thm:smf-chart-lemma cannot be dropped.

1. Glue two copies of $\mathbb{R}$ along $\mathbb{R} \setminus \{ 0 \}$ by the identity, as in the line with two origins. Check conditions 1 to 4, and show that 5 fails.
2. Glue the two copies along $\mathbb{R} \setminus \{ 0 \}$ by the map $t \mapsto 1/t$ instead. Show that condition 5 still fails for the family of the two charts, and that it holds after you add the restrictions of the two charts to the preimages of $(-1, 1)$. Show that the result is $S^1$ with its stereographic charts.
3. Find a set with charts that satisfy conditions 1, 2, 3 and 5 but not 4.
:::

::: exercise exr:smf-gr-atlas {level=3}
In $\mathrm{Gr}(2, \mathbb{R}^4)$ take the coordinate charts with $I = \{ 1, 2 \}$ and $J = \{ 1, 3 \}$. The chart $I$ sends the plane spanned by the columns of $X = \begin{pmatrix} 1 & 0 \\ 0 & 1 \\ a & b \\ c & d \end{pmatrix}$ to $\begin{pmatrix} a & b \\ c & d \end{pmatrix}$. Find the domain of the transition map from chart $I$ to chart $J$ in these coordinates, and compute the transition map.
:::

::: exercise exr:smf-gr-compact {level=3}
Let $\mathcal{V}$ be the set of the $n \times k$ matrices $X$ with $X^{\mathsf T} X = I$, and let $\pi(X)$ be the column space of $X$. Show that $\mathcal{V}$ is compact, that $\pi$ maps it onto $\mathrm{Gr}(k, \mathbb{R}^n)$, and that $\pi$ is continuous in the coordinate charts. Conclude that $\mathrm{Gr}(k, \mathbb{R}^n)$ is compact.
:::

::: exercise exr:smf-log-chart {level=3}
Let $B$ be the open ball of radius $\pi$ and $F$ the map of @prop:smf-so3-ball. Show that $F$ is a homeomorphism of $B$ onto the set $V$ of the rotations of angle less than $\pi$, and that $c \circ F(\mathbf{v}) = -\tan(\lVert \mathbf{v} \rVert/2) \, \mathbf{v}/\lVert \mathbf{v} \rVert$. Show that this map is a diffeomorphism of $B$ onto $\mathbb{R}^3$. Conclude that $(V, F^{-1})$ is a smooth chart of $SO(3)$.
:::

::: exercise exr:smf-product-boundary {level=3}
Let $M$ be a smooth $n$-manifold without boundary. Show that $M \times [0, 1]$ is a smooth manifold with boundary, with $\partial(M \times [0, 1]) = M \times \{ 0, 1 \}$. Then explain why the same product charts do not make $[0, 1] \times [0, 1]$ a smooth manifold with boundary.
:::

::: exercise exr:smf-riemann {level=4 source=riemann1868}
Read Part I of Riemann's lecture of 1854 on the hypotheses of geometry [@riemann1868]. How does he build an $n$-fold extended manifold from one of fewer dimensions, and how does he reduce the determination of a position to $n$ numbers? Which parts of @def:smf-smooth-manifold are absent? Riemann also names manifolds in which a position needs infinitely many numbers. Give his examples.
:::

::: exercise exr:smf-whitney {level=4 source=whitney1936}
Read the introduction and Section 1 of Whitney's paper of 1936 [@whitney1936]. Whitney defines a manifold of class $C^r$ by a set $M$ and maps $\phi_i$ of the open unit ball into $M$, with four assumptions $(\alpha)$ to $(\delta)$. Match his assumptions with the conditions of @thm:smf-chart-lemma, and explain the role of his assumption $(\gamma)$. What does he call the "first fundamental theorem", and which example of this chapter does he name in a footnote?
:::

::: exercise exr:smf-compute {level=2 compute=true}
The package `examples/G4/atlas` has the eight charts of $S^2$ of @thm:smf-sphere.

1. Show that the transition map from the north chart $\varphi_N$ to the upper graph chart $\gamma_3^+$ is $\mathbf{u} \mapsto 2\mathbf{u}/(\lVert \mathbf{u} \rVert^2 + 1)$ on the set $\lVert \mathbf{u} \rVert > 1$, and that its Jacobian determinant is $4(1 - \lVert \mathbf{u} \rVert^2)/(1 + \lVert \mathbf{u} \rVert^2)^3$.
2. Compare these closed forms with `Transition` and `Jacobian` at $1000$ random points of $[-3, 3]^2$, and test that `Transition` reports the overlap exactly when $\lVert \mathbf{u} \rVert > 1$. What is the determinant at $\mathbf{u} = (2, 0)$?
3. Run `Check` on all ordered pairs of the eight charts. Which pairs do not overlap?
:::

::: exercise exr:smf-lean {level=2 lean=true}
Mathlib makes the unit sphere of `EuclideanSpace ℝ (Fin 3)` a smooth manifold modelled on $\mathbb{R}^2$, with the stereographic charts. Complete the two proofs: the sphere is a smooth manifold, and each point lies in the domain of its chart `chartAt`.

```lean
open Manifold in
example : IsManifold (𝓡 2) ⊤ (Metric.sphere (0 : EuclideanSpace ℝ (Fin 3)) 1) := by
  sorry

example (p : Metric.sphere (0 : EuclideanSpace ℝ (Fin 3)) 1) :
    p ∈ (chartAt (EuclideanSpace ℝ (Fin 2)) p).source := by
  sorry
```
:::

::: lean exr:smf-lean
:::
