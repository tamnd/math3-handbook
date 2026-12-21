---
title: Plane curves by computer
---

A computer stores a closed curve as a closed polygon, the points $\mathbf{p}_0, \dots, \mathbf{p}_{n-1}$ of a sample, with $\mathbf{p}_n = \mathbf{p}_0$. This section computes the angle function, the signed curvature, the rotation index, the area and the isoperimetric ratio of such a polygon. For a polygon the theorems of this chapter become exact statements about finite sums, and the tests of the programs check them on the examples of the chapter.

## Turning angles

At the vertex $\mathbf{p}_i$ the polygon arrives along the edge $\mathbf{a} = \mathbf{p}_i - \mathbf{p}_{i-1}$ and leaves along $\mathbf{b} = \mathbf{p}_{i+1} - \mathbf{p}_i$. Its [turning angle]{.idx} there is the signed angle $\varepsilon_i \in (-\pi, \pi]$ from $\mathbf{a}$ to $\mathbf{b}$, the exterior angle of @sec:gpc-turning-tangents. The two numbers $\mathbf{a} \cdot \mathbf{b} = \lVert\mathbf{a}\rVert\lVert\mathbf{b}\rVert\cos\varepsilon_i$ and $\det(\mathbf{a}, \mathbf{b}) = \lVert\mathbf{a}\rVert\lVert\mathbf{b}\rVert\sin\varepsilon_i$ fix it, and the two-argument arctangent $\operatorname{atan2}(\det, \cdot)$ returns it.

::: algorithm alg:gpc-angle (Angle function and signed curvature of a closed polygon)
Input: the vertices $\mathbf{p}_0, \dots, \mathbf{p}_{n-1}$ of a closed polygon, with no two neighbours equal.

1. For each $i$, with indices taken modulo $n$, compute the turning angle $\varepsilon_i = \operatorname{atan2}(\det(\mathbf{a}, \mathbf{b}), \mathbf{a} \cdot \mathbf{b})$ with $\mathbf{a} = \mathbf{p}_i - \mathbf{p}_{i-1}$ and $\mathbf{b} = \mathbf{p}_{i+1} - \mathbf{p}_i$.
2. Let $\theta_0$ be the angle of the first edge, in $(-\pi, \pi]$, and $\theta_i = \theta_{i-1} + \varepsilon_i$ for $i = 1, \dots, n - 1$. Then $\theta_i$ is an angle of the edge from $\mathbf{p}_i$ to $\mathbf{p}_{i+1}$.
3. Estimate the signed curvature at $\mathbf{p}_i$ by $k_i = \varepsilon_i / \big( \tfrac12(\lVert \mathbf{a} \rVert + \lVert \mathbf{b} \rVert) \big)$, the turning per unit length.
4. Return $\theta_0, \dots, \theta_{n-1}$ and $k_0, \dots, k_{n-1}$.
:::

::: lean alg:gpc-angle
:::

```go file=examples/G3/planecurve/planecurve.go region=angle
// Turns returns the turning angles of the closed polygon p[0], ..., p[n-1]: turn[i] is the signed angle in
// (-pi, pi] from the edge that ends at p[i] to the edge that starts at p[i].
func Turns(p []Pt) []float64 {
    n := len(p)
    turn := make([]float64, n)
    for i := range p {
        a := p[i].Sub(p[(i+n-1)%n])
        b := p[(i+1)%n].Sub(p[i])
        turn[i] = math.Atan2(a.X*b.Y-a.Y*b.X, a.X*b.X+a.Y*b.Y)
    }
    return turn
}

// Angles returns a continuous angle function along the edges: theta[i] is an angle of the edge from p[i] to
// p[i+1], with theta[0] in (-pi, pi] and theta[i] = theta[i-1] + turn[i].
func Angles(p []Pt) []float64 {
    n := len(p)
    turn := Turns(p)
    theta := make([]float64, n)
    e := p[1%n].Sub(p[0])
    theta[0] = math.Atan2(e.Y, e.X)
    for i := 1; i < n; i++ {
        theta[i] = theta[i-1] + turn[i]
    }
    return theta
}

// Curvature returns the signed curvature at each vertex: the turning angle divided by the mean length of the
// two edges at the vertex.
func Curvature(p []Pt) []float64 {
    n := len(p)
    turn := Turns(p)
    k := make([]float64, n)
    for i := range p {
        a := p[i].Sub(p[(i+n-1)%n]).Norm()
        b := p[(i+1)%n].Sub(p[i]).Norm()
        k[i] = turn[i] / ((a + b) / 2)
    }
    return k
}
```

Step 2 is the lifting of @thm:gpc-lifting in a discrete form. A turning angle in $(-\pi, \pi)$ is the natural choice when the sample is fine, since then the true tangent turns by little between two vertices. Step 3 is @prop:gpc-angle-derivative with a difference quotient. For the ellipse $(2\cos t, \sin t)$ with $n = 2000$ points, it gives $k = 1.999988$ at $t = 0$ and $k = 0.250000$ at $t = \pi/2$, against the exact values $2$ and $\frac14$ of @eq:gpc-ellipse-curvature. The local extrema of $k_0, \dots, k_{n-1}$ in cyclic order sit at the four indices $0$, $n/4$, $n/2$ and $3n/4$, the four vertices of @ex:gpc-ellipse-vertices.

## The rotation index of a polygon

::: algorithm alg:gpc-rotation-index (Rotation index of a closed polygon)
Input: the vertices of a closed polygon. Compute the turning angles $\varepsilon_i$ as in @alg:gpc-angle and return $\frac{1}{2\pi}\sum_{i=0}^{n-1} \varepsilon_i$ and the nearest integer.
:::

::: lean alg:gpc-rotation-index
:::

```go file=examples/G3/planecurve/planecurve.go region=rotation
// RotationIndex returns the sum of the turning angles divided by 2 pi, and the nearest integer. For a closed
// polygon the sum is an integer multiple of 2 pi, so the two agree up to rounding.
func RotationIndex(p []Pt) (float64, int) {
    sum := 0.0
    for _, a := range Turns(p) {
        sum += a
    }
    r := sum / (2 * math.Pi)
    return r, int(math.Round(r))
}
```

For a closed polygon the sum is an exact multiple of $2\pi$. The angle $\theta_0 + \varepsilon_1 + \dots + \varepsilon_{n-1}$ belongs to the last edge, and adding $\varepsilon_0$ turns it back into the first edge. So $\theta_0 + \sum \varepsilon_i$ is an angle of the first edge, as $\theta_0$ is. This is the discrete form of @thm:gpc-rotation-integer, and it needs no limit. For a simple polygon the sum is $\pm 2\pi$ by @thm:gpc-hopf-piecewise. The program rounds only to remove the rounding errors of floating point.

The tests sample curves with $1000$ or $2000$ points. A circle run once, backwards and twice gives $1$, $-1$ and $2$. The figure eight gives $0$ and the limaçon $r = \frac12 + \cos t$ gives $2$, as in @ex:gpc-index-examples. The curve $e^{it} + a\,e^{3it}$ gives $1$ for $a = 0.2$ and $a = 0.3$, and $3$ for $a = 0.5$, where the term $a\,e^{3it}$ is the faster one (@exr:gpc-epicycle-proof). For $a = 0.2$ the computed sum is $1.000000000000$ times $2\pi$ to twelve digits.

## Area, length and the isoperimetric ratio

The area of a polygon is the shoelace formula of N2 (@prop:shoelace), which is @eq:gpc-area for a polygon. It is positive when the polygon runs counterclockwise.

::: algorithm alg:gpc-isoperimetric (Isoperimetric ratio of a closed polygon)
Input: the vertices of a closed simple polygon.

1. Compute the signed area $A = \frac12 \sum_{i=0}^{n-1} (x_i y_{i+1} - x_{i+1} y_i)$.
2. Compute the length $L = \sum_{i=0}^{n-1} \lVert \mathbf{p}_{i+1} - \mathbf{p}_i \rVert$.
3. Return $Q = 4\pi\lvert A \rvert/L^2$.
:::

::: lean alg:gpc-isoperimetric
:::

```go file=examples/G3/planecurve/planecurve.go region=iso
// Area returns the signed area of the closed polygon by the shoelace formula; it is positive when the polygon
// runs counterclockwise.
func Area(p []Pt) float64 {
    n := len(p)
    s := 0.0
    for i := range p {
        q := p[(i+1)%n]
        s += p[i].X*q.Y - q.X*p[i].Y
    }
    return s / 2
}

// Length returns the length of the closed polygon.
func Length(p []Pt) float64 {
    n := len(p)
    s := 0.0
    for i := range p {
        s += p[(i+1)%n].Sub(p[i]).Norm()
    }
    return s
}

// IsoRatio returns 4 pi |A| / L^2, which is at most 1 for a simple closed polygon.
func IsoRatio(p []Pt) float64 {
    l := Length(p)
    return 4 * math.Pi * math.Abs(Area(p)) / (l * l)
}
```

The tests confirm @prop:gpc-polygons: the regular $n$-gons give $Q = 0.604600$, $0.785398$, $0.906900$ and $0.977049$ for $n = 3$, $4$, $6$ and $12$, equal to @eq:gpc-polygon-ratio to twelve digits, and $Q$ increases from $n = 3$ to $n = 12$. The ellipse with the semi-axes $2$ and $1$, sampled with $2000$ points, has the area $6.28317497$, against $2\pi = 6.28318531$, and the ratio $Q = 0.841164$. Its area is a little too small because the polygon lies inside the ellipse.

A last test draws random polygons. For $n$ sides it chooses $n$ random angles in $[0, 2\pi)$, sorts them, and puts a vertex at a random distance between $0.5$ and $1.5$ from the origin in each direction. If no gap between neighbouring angles exceeds $\pi$, the polygon is star shaped about the origin, so it is simple. The test skips the other draws. Of $1000$ draws, the best ratios are $0.8543$ for $n = 5$, $0.8901$ for $n = 8$ and $0.6247$ for $n = 20$. The regular polygons have $0.8648$, $0.9481$ and $0.9918$. With more sides, a random polygon is more jagged, and its ratio falls further below the one of the circle.

::: check chk:gpc-numeric
1. Compute by hand the turning angles of the square with the vertices $(0, 0)$, $(1, 0)$, $(1, 1)$, $(0, 1)$, and the output of @alg:gpc-rotation-index.
2. Why does @alg:gpc-angle return a wrong angle function for the unit circle sampled at only $n = 2$ points?
3. The ellipse sampled with $2000$ points has an area that is too small by about $1.0 \times 10^{-5}$. Estimate the error for $4000$ points.
:::
