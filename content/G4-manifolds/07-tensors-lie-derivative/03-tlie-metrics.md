---
title: Riemannian metrics
---

An [[inner-product|inner product]] on a vector space measures lengths and angles. A Riemannian metric puts one on each tangent space of a manifold, and asks that it vary smoothly with the point.

::: definition def:tlie-riemannian-metric (Riemannian metric)
A **Riemannian metric** on a smooth manifold $M$ is a smooth symmetric covariant $2$-tensor field $g$ on $M$ that is positive definite at each point: $g_p(v, v) > 0$ for each $p \in M$ and each $v \ne 0$ in $T_pM$.
:::

::: lean def:tlie-riemannian-metric
:::

::: definition def:tlie-riemannian-manifold (Riemannian manifold)
A **Riemannian manifold** is a pair $(M, g)$ of a smooth manifold $M$ and a Riemannian metric $g$ on $M$.
:::

::: lean def:tlie-riemannian-manifold
:::

We write $\langle v, w \rangle_g = g_p(v, w)$ and $\lvert v \rvert_g = \sqrt{g_p(v, v)}$ for $v, w \in T_pM$. In a chart,
$$ g = \sum_{i, j} g_{ij} \, dx^i \, dx^j , \qquad g_{ij} = g\Big( \frac{\partial}{\partial x^i}, \frac{\partial}{\partial x^j} \Big) , $$ {#eq:tlie-metric-components}
with the symmetric products of @eq:tlie-symmetric-product. At each point the matrix $(g_{ij})$ is symmetric and [[positive-definite|positive definite]], and its entries are smooth functions. The Euclidean metric of $\mathbb{R}^n$ is $\bar{g} = (dx^1)^2 + \dots + (dx^n)^2$, the dot product at each point. In polar coordinates it is $dr^2 + r^2 \, dt^2$, by @eq:tlie-polar-metric.

## Induced metrics

Most metrics in this chapter come from $\mathbb{R}^N$. A tangent vector of a submanifold of $\mathbb{R}^N$ is a vector of $\mathbb{R}^N$, so the dot product measures it. In general, a metric pulls back along each immersion (@def:sie-immersion).

::: proposition prop:tlie-induced-metric (Induced metrics) {lean="none: this library has not stated it yet"}
Let $F \colon M \to N$ be an immersion and $h$ a Riemannian metric on $N$. Then $F^*h$ is a Riemannian metric on $M$. In particular, an embedded submanifold $M \subseteq \mathbb{R}^N$ has the metric $\iota^*\bar{g}$, with $\iota^*\bar{g}(v, w) = v \cdot w$ for $v, w \in T_pM \subseteq \mathbb{R}^N$. If $\psi$ is the inverse of a chart of $M$, its components are
$$ g_{ij} = \frac{\partial \psi}{\partial u^i} \cdot \frac{\partial \psi}{\partial u^j} . $$ {#eq:tlie-induced-components}
:::

::: proof
The tensor field $F^*h$ is smooth and symmetric, by @eq:tlie-pullback-tensor. For $v \ne 0$ in $T_pM$, $dF_p(v) \ne 0$ since $dF_p$ is injective, so $(F^*h)_p(v, v) = h(dF_p v, dF_p v) > 0$. For the inclusion $\iota$, $d\iota_p$ sends $v \in T_pM$ to itself as a vector of $\mathbb{R}^N$ (@prop:sie-tangent-subspace). In the chart, $\partial/\partial u^i$ goes to the column $\partial\psi/\partial u^i$ of $D\psi$, which gives @eq:tlie-induced-components.
:::

The metric $\iota^*\bar{g}$ is the **induced metric** of the submanifold. The **round metric** of the sphere $S^n$ is the metric induced from $\mathbb{R}^{n + 1}$. In longitude and latitude $(\theta, \varphi)$ it is $\cos^2\varphi \, d\theta^2 + d\varphi^2$, by @eq:tlie-induced-components, which is @eq:ffm-sphere of G3. In the stereographic chart it has a simple form.

::: proposition prop:tlie-round-metric (The round metric in the stereographic chart) {lean="none: this library has not stated it yet"}
In the stereographic chart $\varphi_N$ of @eq:smf-stereographic, with the coordinates $(u, v)$, the round metric of $S^2$ is
$$ g = \frac{4 \, (du^2 + dv^2)}{(1 + u^2 + v^2)^2} . $$ {#eq:tlie-round-metric}
:::

::: proof
Put $D = 1 + u^2 + v^2$. The inverse of the chart is
$$ \psi(u, v) = \Big( \frac{2u}{D}, \ \frac{2v}{D}, \ 1 - \frac{2}{D} \Big) . $$
It lies on $S^2$, and $\varphi_N(\psi(u, v)) = (u, v)$, since $1 - z = 2/D$. Its partial derivatives are
$$ \frac{\partial\psi}{\partial u} = \frac{1}{D^2} \big( 2D - 4u^2, \ -4uv, \ 4u \big) , \qquad \frac{\partial\psi}{\partial v} = \frac{1}{D^2} \big( -4uv, \ 2D - 4v^2, \ 4v \big) . $$
Then $D^4 g_{11} = (2D - 4u^2)^2 + 16u^2v^2 + 16u^2 = 4D^2 - 16u^2 D + 16u^2(u^2 + v^2 + 1) = 4D^2$. In the same way $D^4 g_{22} = 4D^2$, and
$$ D^4 g_{12} = -4uv(2D - 4u^2) - 4uv(2D - 4v^2) + 16uv = -16uvD + 16uv(u^2 + v^2 + 1) = 0 . $$
So $g_{11} = g_{22} = 4/D^2$ and $g_{12} = 0$, by @eq:tlie-induced-components.
:::

The matrix of @eq:tlie-round-metric is a multiple of the identity, so the chart keeps angles: it is the conformal map of @prop:ffm-stereographic-conformal. It does not keep lengths. A vector at the point $(u, v)$ with the Euclidean length $\ell$ has the length $2\ell/D$ on the sphere. Near $0$ the sphere measures twice as much as the plane, and far from $0$ it measures much less. @fig:tlie-round-metric shows the effect on circles: circles of one radius on $S^2$ become circles in the plane that grow as their centres move away from $0$.

::: figure fig:tlie-round-metric {fig=g4-tlie-round-metric width=1.0}
The round metric in the stereographic chart. (a) Five circles on $S^2$ of the same radius $0.3$, measured on the sphere, centred on one meridian at the latitudes $-90°$, $-55°$, $-20°$, $15°$ and $50°$. (b) Their images under $\varphi_N$. The images are circles. For small circles the radius is close to $0.3 \, D/2$, with $D = 1 + u^2 + v^2$ at the image of the centre. The radii grow from about $0.15$ at the origin to about $1.56$ at the latitude $50°$, where $0.3 \, D/2$ is only $1.28$.
:::

The torus has two metrics that we compare. The torus of revolution with the radii $a > b > 0$ (@eq:smf-torus) gets from $\mathbb{R}^3$ the metric
$$ g_{\mathrm{rev}} = (a + b\cos v)^2 \, du^2 + b^2 \, dv^2 $$ {#eq:tlie-torus-metric}
in the angles $(u, v)$, by @exr:tlie-torus-metric. The product $S^1 \times S^1 \subseteq \mathbb{R}^4$ of two unit circles is the image of $(u, v) \mapsto (\cos u, \sin u, \cos v, \sin v)$. Its partial derivatives are orthonormal, so its induced metric is
$$ g_{\mathrm{flat}} = du^2 + dv^2 . $$ {#eq:tlie-flat-torus}
Both are metrics on one manifold, the torus $T^2$, with the same angle charts. In $g_{\mathrm{flat}}$ the parametrization by the angles maps each small open square onto an open set of $T^2$ without changing any length. The flat torus is the square with its opposite sides glued, the abstract surface of @ex:egr-flat-torus. In $g_{\mathrm{rev}}$ the circles $v = \text{const}$ have the lengths $2\pi(a + b\cos v)$, which vary with $v$. Panels (b) and (c) of @fig:tlie-opening show the difference, and @exr:tlie-tori-not-isometric proves that no map turns one metric into the other.

## Every manifold has a metric

Inner products on a vector space form a convex cone. If $g_1$ and $g_2$ are inner products and $s, t \ge 0$ are not both $0$, then $s g_1 + t g_2$ is an inner product, since $s g_1(v, v) + t g_2(v, v) > 0$ for $v \ne 0$. A partition of unity takes such sums of local metrics.

::: theorem thm:tlie-metric-exists (Existence of Riemannian metrics) {lean="none: this library has Riemannian metrics and smooth partitions of unity, but not this result"}
Every smooth manifold $M$ has a Riemannian metric.
:::

::: proof
Let $(U_\alpha, \varphi_\alpha)$ be the charts of an atlas of $M$. On $U_\alpha$, the pullback $g_\alpha = \varphi_\alpha^* \bar{g}$ of the Euclidean metric is a Riemannian metric, by @prop:tlie-induced-metric, since a chart is a diffeomorphism onto its image. By @thm:pou-partition-exists there is a smooth partition of unity $(\psi_\alpha)$ with $\operatorname{supp} \psi_\alpha \subseteq U_\alpha$. Put
$$ g = \sum_\alpha \psi_\alpha \, g_\alpha , $$ {#eq:tlie-glued-metric}
where $\psi_\alpha g_\alpha$ means $0$ outside $U_\alpha$. Each term is a smooth symmetric $2$-tensor field on $M$: on $U_\alpha$ it is smooth, and it is $0$ on the open set $M \setminus \operatorname{supp}\psi_\alpha$. The supports are locally finite, so near each point only finitely many terms are not $0$, and $g$ is smooth and symmetric. At $p$, each term $\psi_\alpha(p) g_\alpha(v, v)$ is at least $0$. Some $\psi_\alpha(p)$ is positive, since the $\psi_\alpha(p)$ add up to $1$. For $v \ne 0$ that term is positive, so $g_p(v, v) > 0$.
:::

This is the bundle metric @eq:vbd-bundle-metric of Chapter 6 for the bundle $E = TM$ with the trivializations of the charts. @fig:tlie-metric-glue shows the construction on $S^1$, with two charts. The metric of the theorem depends on many choices, and a manifold has many metrics. The Riemannian geometry of G8 studies which properties of $(M, g)$ depend on $g$.

::: figure fig:tlie-metric-glue {fig=g4-tlie-metric-glue width=1.0}
A metric on $S^1$ glued from two charts, in the angle $\theta$. (a) A partition of unity $\psi_1 + \psi_2 = 1$, with $\psi_1 = 0$ near the north pole $\theta = \pi/2$ and $\psi_2 = 0$ near the south pole $\theta = -\pi/2$. (b) The metrics of the stereographic charts from the north and from the south pole, $g_1 = d\theta^2/(1 - \sin\theta)^2$ and $g_2 = d\theta^2/(1 + \sin\theta)^2$, each defined off one pole. It also shows the glued metric $g = (\psi_1 / (1 - \sin\theta)^2 + \psi_2 / (1 + \sin\theta)^2) \, d\theta^2$, which is smooth and positive on all of $S^1$.
:::

## Lengths and distances

::: definition def:tlie-length (Length of a curve)
Let $(M, g)$ be a Riemannian manifold, and let $\gamma \colon [a, b] \to M$ be piecewise smooth. Its length is
$$ L_g(\gamma) = \int_a^b \lvert \gamma'(t) \rvert_g \, dt , $$ {#eq:tlie-length}
the sum of the integrals over the intervals of a partition on which $\gamma$ is smooth.
:::

::: lean def:tlie-length
:::

In a chart, $\lvert \gamma'(t) \rvert_g = \big( \sum_{i, j} g_{ij}(\gamma(t)) \, (\gamma^i)'(t) \, (\gamma^j)'(t) \big)^{1/2}$. A change of parameter does not change the length, by the substitution rule, since the speed is multiplied by $\lvert \phi'(s) \rvert$. For the induced metric of a submanifold of $\mathbb{R}^N$, $\lvert \gamma'(t) \rvert_g$ is the Euclidean length of $\gamma'(t)$. So $L_g(\gamma)$ is the [[arc-length|arc length]] of $\gamma$ as a curve in $\mathbb{R}^N$, and on a surface of G3 it is the length of @def:ffm-length. In the stereographic chart, the circle of radius $\rho$ about $0$ has the speed $2\rho/(1 + \rho^2)$ for the metric @eq:tlie-round-metric when it is run as $t \mapsto (\rho\cos t, \rho\sin t)$, with the speed $\rho$ in the plane. So its length on $S^2$ is $4\pi\rho/(1 + \rho^2)$. This is a circle of latitude, and the unit circle is the equator, of length $2\pi$.

In general the integral has no closed form, and we compute it by Simpson's rule.

::: algorithm alg:tlie-length (The length of a curve in a chart)
Input: the components $g_{ij}$ of a metric in a chart, as functions of $\mathbf{x}$; a smooth curve $\mathbf{c} \colon [a, b] \to \mathbb{R}^n$ in the chart with its velocity $\mathbf{c}'$; an even count $m$ of intervals.

1. Put $h = (b - a)/m$ and $t_k = a + kh$ for $k = 0, \dots, m$.
2. Compute the speeds $s_k = \big( \mathbf{c}'(t_k)^{\mathsf T} \, G(\mathbf{c}(t_k)) \, \mathbf{c}'(t_k) \big)^{1/2}$, with the matrix $G = (g_{ij})$.
3. Return $\frac{h}{3} \big( s_0 + 4s_1 + 2s_2 + 4s_3 + \dots + 2s_{m - 2} + 4s_{m - 1} + s_m \big)$.

Output: an approximation of $L_g(\mathbf{c})$. If the speed is smooth on $[a, b]$, the error is $O(h^4)$.
:::

```go file=examples/G4/metric/metric.go region=length
// Metric is a Riemannian metric on an open set of R^n, given by its matrix of components g_ij(x) at the point x.
type Metric func(x []float64) [][]float64

// Curve is a smooth curve in a chart: it returns the point c(t) and the velocity c'(t).
type Curve func(t float64) (x, v []float64)

// Speed returns |v|_g = sqrt(g_ij(x) v^i v^j), the length of the vector v at x for the metric g.
func Speed(g Metric, x, v []float64) float64 {
    G := g(x)
    s := 0.0
    for i := range v {
        for j := range v {
            s += G[i][j] * v[i] * v[j]
        }
    }
    return math.Sqrt(s)
}

// Length returns the length of the curve c on [a, b] for the metric g, by Simpson's rule with n subintervals
// (n is rounded up to an even number).
func Length(g Metric, c Curve, a, b float64, n int) float64 {
    if n%2 == 1 {
        n++
    }
    h := (b - a) / float64(n)
    s := 0.0
    for k := 0; k <= n; k++ {
        x, v := c(a + float64(k)*h)
        w := 2.0
        if k == 0 || k == n {
            w = 1
        } else if k%2 == 1 {
            w = 4
        }
        s += w * Speed(g, x, v)
    }
    return s * h / 3
}

// ImageLength returns the length of the polygon through the points psi(c(t_k)) for n + 1 equally spaced times on
// [a, b], an approximation of the length of the image of c under a map psi into R^N.
func ImageLength(psi func(x []float64) []float64, c Curve, a, b float64, n int) float64 {
    h := (b - a) / float64(n)
    x0, _ := c(a)
    p := psi(x0)
    s := 0.0
    for k := 1; k <= n; k++ {
        x, _ := c(a + float64(k)*h)
        q := psi(x)
        d := 0.0
        for i := range q {
            d += (q[i] - p[i]) * (q[i] - p[i])
        }
        s += math.Sqrt(d)
        p = q
    }
    return s
}
```

The tests check the circles of latitude in the stereographic chart against $4\pi\rho/(1 + \rho^2)$, and the circles $u = \text{const}$ and $v = \text{const}$ of the torus of revolution against $2\pi b$ and $2\pi(a + b\cos v)$. For a curve with no closed form, they compare the length by the metric with the length of the image of the curve in $\mathbb{R}^3$, computed as the length of a fine polygon. The two agree to $10^{-9}$, as @prop:tlie-induced-metric predicts.

The shortest way from $p$ to $q$ measures their distance.

::: definition def:tlie-riemannian-distance (Riemannian distance)
Let $(M, g)$ be a connected Riemannian manifold. The **Riemannian distance** of $p, q \in M$ is
$$ d_g(p, q) = \inf \{ L_g(\gamma) : \gamma \text{ is a piecewise smooth curve from } p \text{ to } q \} . $$ {#eq:tlie-distance}
:::

::: lean def:tlie-riemannian-distance
:::

On $\mathbb{R}^n$ with $\bar{g}$, $d_g(p, q) = \lVert p - q \rVert$, since the segment is the shortest curve. On the round $S^2$ the distance is the angle $\arccos(p \cdot q)$ between the two points, the length of the shorter arc of a great circle (@exr:tlie-sphere-distance). @fig:tlie-distance compares this arc with another curve between the same two points.

::: figure fig:tlie-distance {fig=g4-tlie-distance width=1.0}
Two curves on the round $S^2$ between the points $p$ and $q$ of the latitude $45°$ whose longitudes differ by $90°$. (a) The arc of the circle of latitude, of length $\pi/(2\sqrt{2}) \approx 1.1107$, and the arc of the great circle through $p$ and $q$, of length $\pi/3 \approx 1.0472$. (b) The same curves in the stereographic chart, where the great circle is an arc of a circle and the circle of latitude is an arc about the origin. The great circle looks longer in the chart, but the metric @eq:tlie-round-metric weighs it less.
:::

::: theorem thm:tlie-distance-metrizes (The Riemannian distance gives the topology) {lean="none: the proof is long and is left to a later pass"}
Let $(M, g)$ be a connected Riemannian manifold. Then $d_g$ is a [[metric-space|metric]] on $M$, and the open sets of the metric space $(M, d_g)$ are the open sets of $M$.
:::

::: proof
Any two points $p$ and $q$ are joined by a piecewise smooth curve. The points that $p$ can reach in this way form an open set, since each point of a chart ball reaches its centre along a segment in the chart. The other points form an open set for the same reason. As $M$ is connected, all points are reached, and $d_g(p, q)$ is finite. A constant curve gives $d_g(p, p) = 0$. Reversing a curve gives $d_g(p, q) = d_g(q, p)$, and following one curve by another gives the triangle inequality.

Fix $p$ and a chart $\varphi$ at $p$ with $\varphi(p) = 0$ whose image contains the closed ball $\bar{B}_r$ of radius $r$ about $0$. Put $W = \varphi^{-1}(B_r)$. In the chart, $(\mathbf{x}, \mathbf{v}) \mapsto \lvert \mathbf{v} \rvert_g$ is continuous and positive on the compact set $\bar{B}_r \times S^{n - 1}$. Let $c > 0$ and $C$ be its least and its largest value. By homogeneity,
$$ c \, \lVert \mathbf{v} \rVert \le \lvert \mathbf{v} \rvert_g \le C \, \lVert \mathbf{v} \rVert \qquad \text{at each point of } \bar{B}_r . $$ {#eq:tlie-compare-norms}

Let $\gamma$ be a piecewise smooth curve from $p$ to $q$. If $\gamma$ stays in $W$, then $L_g(\gamma) \ge c$ times the Euclidean length of $\varphi \circ \gamma$, which is at least $\lVert \varphi(q) \rVert$. Otherwise let $t^*$ be the first time with $\gamma(t^*) \notin W$. The set $\varphi^{-1}(\bar{B}_r)$ is compact, so it is closed in the Hausdorff space $M$. It contains $\gamma(t)$ for $t < t^*$, so it contains $\gamma(t^*)$, and $\lVert \varphi(\gamma(t^*)) \rVert = r$. The part of $\gamma$ up to $t^*$ has a length of at least $cr$. In both cases $L_g(\gamma) \ge c \min(r, \lVert \varphi(q) \rVert)$, with $\lVert \varphi(q) \rVert$ read as $r$ when $q \notin W$. The segment $s \mapsto \varphi^{-1}(s\varphi(q))$ gives the bound from above. So
$$ d_g(p, q) \ge c \, \min(r, \lVert \varphi(q) \rVert) , \qquad d_g(p, q) \le C \, \lVert \varphi(q) \rVert \ \text{ for } q \in W . $$ {#eq:tlie-distance-bounds}
For $q \ne p$ in $W$, $\varphi(q) \ne 0$, and for $q \notin W$ the first bound is $cr$. So $d_g(p, q) > 0$, and $d_g$ is a metric.

By @eq:tlie-distance-bounds, the ball $B_{d}(p, \varepsilon)$ of the metric $d_g$ lies in $\varphi^{-1}(B_{\varepsilon/c})$ when $\varepsilon \le cr$, and it contains $\varphi^{-1}(B_{\varepsilon/C})$ when $\varepsilon \le Cr$. Let $U$ be open in $M$ and $p \in U$. Choose the chart inside $U$. Then $B_d(p, \varepsilon) \subseteq U$ for small $\varepsilon$, so $U$ is open for $d_g$. Conversely, let $q \in B_d(p, \rho)$ and $\delta = \rho - d_g(p, q)$. By the second inclusion at $q$, the ball $B_d(q, \delta)$ contains a chart ball about $q$, and $B_d(q, \delta) \subseteq B_d(p, \rho)$ by the triangle inequality. So each ball of $d_g$ is open in $M$, and so is each set that is open for $d_g$.
:::

Each manifold has a metric by @thm:tlie-metric-exists, and each of its components is open and connected. On a component, $d_g$ gives the topology. Between two points of different components put the distance $1$, and replace $d_g$ by $\min(d_g, 1)$. The result is a metric that gives the topology of $M$. So every smooth manifold is a [[metrizable-space|metrizable space]], as @exr:metz-manifold of G1 asked. For topological manifolds, G1 gets the same result from Urysohn's theorem without any metric.

## Isometries

::: definition def:tlie-isometry (Isometry)
Let $(M, g)$ and $(N, h)$ be Riemannian manifolds. An **isometry of Riemannian manifolds** is a diffeomorphism $F \colon M \to N$ with $F^*h = g$, so that $\langle dF_p v, dF_p w \rangle_h = \langle v, w \rangle_g$ for all $p$ and all $v, w \in T_pM$. A local diffeomorphism with $F^*h = g$ is a local isometry.
:::

::: lean def:tlie-isometry
:::

An isometry keeps the lengths of curves, since $\lvert (F \circ \gamma)'(t) \rvert_h = \lvert dF(\gamma'(t)) \rvert_h = \lvert \gamma'(t) \rvert_g$. It maps the curves from $p$ to $q$ onto the curves from $F(p)$ to $F(q)$, so it keeps distances: $d_h(F(p), F(q)) = d_g(p, q)$. The isometries of $(M, g)$ onto itself form a group under composition.

::: example ex:tlie-sphere-isometries (Isometries of the sphere)
Let $A$ be an orthogonal $3 \times 3$ matrix. The linear map $A$ keeps the dot product, so it maps $S^2$ onto itself, and its restriction $F$ is a diffeomorphism of $S^2$. Its differential is $A$ itself, on vectors tangent to $S^2$. So $\langle dF v, dF w \rangle = Av \cdot Aw = v \cdot w$, and $F$ is an isometry of the round metric. The rotations about an axis and the antipodal map $\mathbf{x} \mapsto -\mathbf{x}$ are examples.
:::

::: example ex:tlie-so3-metric (The metric of the rotation group)
The group $\mathrm{SO}(3)$ is an embedded submanifold of the space $\mathbb{R}^{3 \times 3} = \mathbb{R}^9$ of matrices, by @prop:sie-orthogonal-group. The dot product of $\mathbb{R}^9$ is $\langle A, B \rangle = \operatorname{tr}(A^{\mathsf T} B)$, and $\mathrm{SO}(3)$ gets its induced metric. For a rotation $R$, the maps $A \mapsto RA$ and $A \mapsto AR$ are linear maps of $\mathbb{R}^9$ that keep this product: $\operatorname{tr}((RA)^{\mathsf T} RB) = \operatorname{tr}(A^{\mathsf T} R^{\mathsf T} R B) = \operatorname{tr}(A^{\mathsf T} B)$, and the same for $AR$ by the cyclic rule of the trace. They map $\mathrm{SO}(3)$ onto itself, so they are isometries. A metric with this property is called bi-invariant. Chapter 12 uses bi-invariant metrics on Lie groups.
:::

::: check chk:tlie-metrics
1. Is $g = du^2 + 2 \, du \, dv + dv^2$ a Riemannian metric on $\mathbb{R}^2$? Is $du^2 + du \, dv + dv^2$?
2. Use @eq:tlie-induced-components to find the metric induced on the graph of $f(x, y) = x^2 + y^2$, in the chart $(x, y)$.
3. In the stereographic chart, how long is the segment from $(0, 0)$ to $(1, 0)$ for the round metric? Which curve on $S^2$ is it?
:::
