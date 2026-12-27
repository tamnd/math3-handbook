---
title: Conformal metrics and curvature
---

Each model has a natural way to measure lengths, and the quotients inherit it. So each Riemann surface has a geometry of constant curvature. At the end the geometry gives Picard's theorem on entire functions.

## Conformal metrics

::: definition def:unfm-conformal-metric (Conformal metric)
A **conformal metric** $m$ on a Riemann surface $X$ gives for each chart $z$ a smooth function $\lambda_z > 0$ on the domain of $z$, such that on the overlap of two charts
$$ \lambda_z = \lambda_{w} \left| \frac{dw}{dz} \right| . $$ {#eq:unfm-metric-change}
We write $m = \lambda_z \, |dz|$. The *length* of a piecewise smooth path $\gamma$ is $\int_\gamma \lambda_z \, |dz|$, and the *area* of a set $A$ is $\int_A \lambda_z^2 \, dx \, dy$.
:::

::: lean def:unfm-conformal-metric
:::

By @eq:unfm-metric-change and the formula for a change of variables, whose Jacobian is $|dw/dz|^2$, length and area do not depend on the charts. A conformal metric is the same as a Riemannian metric $\lambda_z^2 (dx^2 + dy^2)$, for which each chart keeps angles.

A locally biholomorphic map $F \colon Y \to X$ pulls $m = \lambda_w |dw|$ back to the metric $F^* m = (\lambda_w \circ F) \left| \frac{dF}{dz} \right| |dz|$ on $Y$. A biholomorphic map $F \colon X \to X$ is an *isometry* of $m$ if $F^* m = m$.

::: definition def:unfm-curvature (Curvature)
The *curvature* of the conformal metric $m = \lambda |dz|$ is the function
$$ K = - \frac{\Delta \log \lambda}{\lambda^2} , \qquad \Delta = \frac{\partial^2}{\partial x^2} + \frac{\partial^2}{\partial y^2} . $$ {#eq:unfm-curvature}
:::

::: lean def:unfm-curvature
:::

The curvature is the same in each chart, and $F^* m$ has the curvature $K \circ F$. Indeed, for a locally biholomorphic $F$ let $\mu = (\lambda \circ F) |F'|$. The function $\log |F'|$ is harmonic, and $\Delta (u \circ F) = |F'|^2 (\Delta u) \circ F$ for each smooth $u$. So $\Delta \log \mu = |F'|^2 (\Delta \log \lambda) \circ F$, and we divide by $\mu^2 = |F'|^2 \, \lambda^2 \circ F$. For a change of charts this is the first claim.

## The metrics of the models

::: proposition prop:unfm-hyperbolic-metric (The hyperbolic metric) {lean="none: Mathlib has the hyperbolic distance on the upper half-plane but no curvature of a conformal metric"}
Let $m_{\mathbb{D}} = \frac{2 |dz|}{1 - |z|^2}$ on $\mathbb{D}$ and $m_H = \frac{|dz|}{\operatorname{Im} z}$ on $H$.

1. The map $C(z) = \frac{z - i}{z + i}$ from $H$ to $\mathbb{D}$ satisfies $C^* m_{\mathbb{D}} = m_H$. Both metrics have the curvature $-1$.
2. The automorphisms of $\mathbb{D}$ and $H$ are isometries of these metrics. For each holomorphic $f \colon \mathbb{D} \to \mathbb{D}$ and each path $\gamma$, the length of $f \circ \gamma$ is at most that of $\gamma$.
3. The least length of a path from $z$ to $w$ in $\mathbb{D}$ is the hyperbolic distance $d(z, w)$ of @def:conf-hyperbolic-distance. The corresponding distance on $H$ is
$$ \cosh d(z, w) = 1 + \frac{|z - w|^2}{2 \operatorname{Im} z \operatorname{Im} w} . $$ {#eq:unfm-cosh}
:::

::: proof
1. We have $C'(z) = \frac{2i}{(z + i)^2}$ and $|z + i|^2 - |z - i|^2 = 4 \operatorname{Im} z$. So
$$ \frac{2 |C'(z)|}{1 - |C(z)|^2} = \frac{4}{|z + i|^2 - |z - i|^2} = \frac{1}{\operatorname{Im} z} . $$
For $m_H$ we get $\Delta \log \lambda = - \frac{\partial^2}{\partial y^2} \log y = \frac{1}{y^2} = \lambda^2$, so $K = -1$. A pullback does not change this.
2. By the Schwarz-Pick lemma (@thm:conf-schwarz-pick), $\frac{2 |f'|}{1 - |f|^2} \leq \frac{2}{1 - |z|^2}$. Integrate along $\gamma$. For an automorphism there is equality. By part 1 the same holds for $H$.
3. By part 2 and @cor:conf-hyperbolic-contraction an automorphism changes neither side. So we may take $z = 0$ and $w = r \geq 0$. Along a path from $0$ to $r$ we have $|dz| \geq |d|z||$, so its length is at least $\int_0^r \frac{2 \, dt}{1 - t^2} = \log \frac{1 + r}{1 - r} = d(0, r)$. The segment has this length. For $z, w \in H$ a computation gives $\rho = \left| \frac{C(z) - C(w)}{1 - \overline{C(w)} C(z)} \right| = \left| \frac{z - w}{z - \bar{w}} \right|$, and $d = 2 \operatorname{artanh} \rho$ means $\cosh d = \frac{1 + \rho^2}{1 - \rho^2}$. Now use $|z - \bar{w}|^2 - |z - w|^2 = 4 \operatorname{Im} z \operatorname{Im} w$.
:::

The proof also shows which paths are shortest: the segments of diameters of $\mathbb{D}$ and their images under automorphisms. The whole diameters and their images, which are diameters or arcs orthogonal to the unit circle, are the *geodesics* of $\mathbb{D}$ (@fig:unfm-geodesics).

::: figure fig:unfm-geodesics {fig=g6-unfm-geodesics width=0.9}
Geodesics. (a) In $\mathbb{D}$ they are diameters and arcs that meet the unit circle at right angles. The solid curves pass through one point $a$, and the dashed one does not meet the diameter through $a$. (b) In $H$ they are half circles with centre on the real line and vertical half lines.
:::

::: algorithm alg:unfm-hyperbolic-distance (Hyperbolic distance)
Input: points $z$ and $w$ of $H$. Output: $d(z, w)$.
1. Compute $\rho = |z - w| / |z - \bar{w}|$.
2. Return $2 \operatorname{artanh} \rho$.
:::

::: lean alg:unfm-hyperbolic-distance
:::

```go file=examples/G6/uniformize/uniformize.go region=distance
// Distance returns the hyperbolic distance of two points of the upper
// half-plane.
func Distance(z, w complex128) float64 {
    rho := cmplx.Abs(z-w) / cmplx.Abs(z-cmplx.Conj(w))
    return 2 * math.Atanh(rho)
}
```

For example, $d(i, 2i) = \log 2$. For $i$ and $3 + i$ formula @eq:unfm-cosh gives $\cosh d = 1 + \frac{9}{2} = \frac{11}{2}$ and $d = 2.3895$. The tests check both values, and that the algorithm agrees with @eq:unfm-cosh. They also compare two points of $\mathbb{D}$ with their images under $f(z) = z^2$, as in @fig:unfm-pick.

::: figure fig:unfm-pick {fig=g6-unfm-pick width=0.95}
The Schwarz-Pick lemma for $f(z) = z^2$. (a) The points $z = 0.2 + 0.3i$ and $w = -0.5 + 0.4i$ and the geodesic between them, with $d(z, w) = 1.744$. (b) The images, with $d(f(z), f(w)) = 1.130$. The solid curve is the geodesic between the images. The dashed curve is the image of the geodesic of (a). Its length is also at most $1.744$.
:::

::: proposition prop:unfm-area (Hyperbolic area) {lean="none: Mathlib has the hyperbolic distance on the upper half-plane but no hyperbolic area measure"}
The area elements of $m_{\mathbb{D}}$ and $m_H$ are
$$ \frac{4 \, dx \, dy}{(1 - x^2 - y^2)^2} \quad \text{and} \quad \frac{dx \, dy}{y^2} . $$ {#eq:unfm-area}
The automorphisms of $\mathbb{D}$ and of $H$ keep the area of each set. A disc of hyperbolic radius $R$ has the area $2 \pi (\cosh R - 1)$.
:::

::: proof
The first formulas are the definition $\lambda^2 \, dx \, dy$. Isometries keep area. So we may take the centre $0$ of the disc in $\mathbb{D}$. It is $\{ |z| < r \}$ with $R = \log \frac{1 + r}{1 - r}$, and its area is
$$ \int_0^r \frac{4 \cdot 2 \pi t \, dt}{(1 - t^2)^2} = 4 \pi \Big( \frac{1}{1 - r^2} - 1 \Big) = \frac{4 \pi r^2}{1 - r^2} = 2 \pi \Big( \frac{1 + r^2}{1 - r^2} - 1 \Big) = 2 \pi (\cosh R - 1) . $$
:::

In the plane the area is $\pi R^2$. The hyperbolic area is larger, and it grows like $\pi e^R$.

## A metric on each surface

::: theorem thm:unfm-curvature-metric (Metrics of constant curvature) {lean="none: the proof uses the uniformization theorem and the curvature of the hyperbolic metric, which Mathlib does not have"}
Let $X$ be a Riemann surface and $\pi \colon M \to X$ its covering by a model.

1. $X$ has a conformal metric of constant curvature $K$, with $K = 1$ if $M = \mathbb{P}^1$, $K = 0$ if $M = \mathbb{C}$, and $K = -1$ if $M = \mathbb{D}$.
2. If $X$ is hyperbolic, there is exactly one conformal metric $m$ on $X$ with $\pi^* m = m_{\mathbb{D}}$. It does not depend on the choice of $\pi$, and each automorphism of $X$ is an isometry of it.
:::

::: proof
1. On $M$ take the metric $m_M$ given by $\frac{2 |dz|}{1 + |z|^2}$ on $\mathbb{P}^1$, $|dz|$ on $\mathbb{C}$, and $m_{\mathbb{D}}$ on $\mathbb{D}$. The first is a metric also at $\infty$: with $w = 1/z$ we have $|dz| = |dw|/|w|^2$, and the formula becomes $\frac{2 |dw|}{1 + |w|^2}$. From $\Delta \log(1 + x^2 + y^2) = \frac{4}{(1 + x^2 + y^2)^2}$ we get $K = 1$. In the second case $K = 0$. The third is @prop:unfm-hyperbolic-metric. The group $\Gamma$ consists of isometries of $m_M$: on $\mathbb{P}^1$ it is trivial, on $\mathbb{C}$ it consists of translations, and on $\mathbb{D}$ all automorphisms are isometries.

   On a sheet $V$ over an evenly covered connected set $U$ let $m = ((\pi|_V)^{-1})^* m_M$. Another sheet over $U$ is $gV$ with $g \in \Gamma$, and it gives the same metric, since $g^* m_M = m_M$. So $m$ is well defined on $X$, with $\pi^* m = m_M$, and it has the curvature of $m_M$.
2. The condition $\pi^* m = m_{\mathbb{D}}$ determines $m$ on each $U$. Another covering map is $\pi \circ g$ with $g \in \operatorname{Aut}(\mathbb{D})$, and $(\pi \circ g)^* m = g^* m_{\mathbb{D}} = m_{\mathbb{D}}$. If $F$ is an automorphism of $X$, then $F \circ \pi$ is another covering map, so $\pi^* (F^* m) = (F \circ \pi)^* m = m_{\mathbb{D}}$, and $F^* m = m$.
:::

The metric of part 2 is the *hyperbolic metric* of $X$. So a compact surface of genus $g \geq 2$ has a conformal metric with $K = -1$. Section 10.5 computes its area from a polygon and finds $2 \pi (2g - 2)$, which depends only on $g$.

## Picard's theorem

::: theorem thm:unfm-picard (Picard's little theorem) {lean="none: Mathlib has no little theorem of Picard, and the proof in the book uses the uniformization theorem"}
Let $f \colon \mathbb{C} \to \mathbb{C}$ be an entire function, and let $a \neq b$ be two numbers that $f$ does not take. Then $f$ is constant.
:::

::: proof
The map $z \mapsto \frac{z - a}{b - a}$ takes $a$ to $0$ and $b$ to $1$. So we may assume that $a = 0$ and $b = 1$. Then $f$ is a holomorphic map from $\mathbb{C}$ to $X = \mathbb{C} \setminus \{ 0, 1 \}$. By @prop:unfm-list there is a holomorphic covering map $\pi \colon \mathbb{D} \to X$. Since $\mathbb{C}$ is simply connected, $f$ has a continuous lift $\tilde{f} \colon \mathbb{C} \to \mathbb{D}$ with $\pi \circ \tilde{f} = f$ (@cor:covr-simply-connected-lift). By @lem:unfm-cover the lift is holomorphic. It is a bounded entire function, so it is constant (@thm:cif-liouville), and so is $f = \pi \circ \tilde{f}$.
:::

The function $e^z$ omits the one value $0$, so two values are needed. The proof uses only that $X$ is hyperbolic: every holomorphic map from $\mathbb{C}$ to a hyperbolic Riemann surface is constant. For example, no nonconstant entire functions $x(t)$, $y(t)$ satisfy $y^2 = x^5 - 1$. @fig:unfm-picard shows the covering of $\mathbb{C} \setminus \{ 0, 1 \}$.

::: figure fig:unfm-picard {fig=g6-unfm-picard width=0.95}
The covering of $\mathbb{C} \setminus \{ 0, 1 \}$ by the disc. (a) Geodesic triangles with corners on the unit circle. Each shaded triangle is mapped onto the upper half-plane and each white one onto the lower half-plane. Only the larger triangles are drawn. (b) The plane without $0$ and $1$. The three sides of a triangle go to the three intervals of the real line. The labels at the corners of the middle triangle are the limits of the map there.
:::

::: check chk:unfm-metrics
1. Find the curvature of the metric $\frac{4 |dz|}{1 - |z|^2}$ on $\mathbb{D}$.
2. Compute $d(i, 1 + 2i)$ in $H$.
3. Let $f$ and $g$ be entire functions with $e^f + e^g = 1$. Show that both are constant.
:::
