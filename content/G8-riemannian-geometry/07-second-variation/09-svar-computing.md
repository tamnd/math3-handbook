---
title: Computing the index and cut points
---

## The matrix of the index form

To count the negative directions of $I$ we restrict it to a space of finite dimension. The simplest fields are linear on short pieces.

::: algorithm alg:svar-index (Index of a geodesic)
Input: the matrix function $r(t)$ of $R_\gamma$ in a parallel orthonormal frame, a length $L$, and a number $N$ of pieces.

1. Let $h = L/N$. The fields are the continuous ones that are linear on each piece $[ih, (i+1)h]$ and $0$ at $0$ and $L$. They have $(N - 1)(n - 1)$ coordinates, the values at the inner nodes.
2. Compute the matrix of $I$ in these coordinates. The term $\langle V', W' \rangle$ is constant on each piece. Integrate $\langle rV, W \rangle$ with the rule of Gauss with $3$ points.
3. Eliminate below the diagonal. Return the number of negative pivots. By Sylvester's law it is the number of negative eigenvalues. If a pivot is almost $0$, say so.
:::

```go file=examples/G8/variation/variation.go region=index

// Index returns the number of negative eigenvalues of the matrix of I on the normal fields that vanish at 0 and at
// length and are linear on each of n equal pieces, in a parallel orthonormal frame. There r(t) is the matrix of R_c.
// The integrals over a piece use the 3 points of Gauss. If a pivot is almost 0, the second value is false.
func Index(r func(t float64) [][]float64, length float64, n int) (int, bool) {
    h, m := length/float64(n), len(r(0))
    a := make([][]float64, (n-1)*m)
    for i := range a {
        a[i] = make([]float64, len(a))
    }
    add := func(p, q, b, c int, v float64) { // the nodes 0 and n carry no field
        if p > 0 && q > 0 && p < n && q < n {
            a[(p-1)*m+b][(q-1)*m+c] += v
        }
    }
    for i := range n {
        for b := range m {
            add(i, i, b, b, 1/h)
            add(i+1, i+1, b, b, 1/h)
            add(i, i+1, b, b, -1/h)
            add(i+1, i, b, b, -1/h)
        }
        for g, x := range []float64{0.5 - math.Sqrt(0.15), 0.5, 0.5 + math.Sqrt(0.15)} {
            w, R, f := h*[]float64{5, 8, 5}[g]/18, r((float64(i)+x)*h), []float64{1 - x, x}
            for k := range 4 {
                for b := range m {
                    for c := range m {
                        add(i+k/2, i+k%2, b, c, -w*f[k/2]*f[k%2]*R[b][c])
                    }
                }
            }
        }
    }
    return negative(a, 2*m, 1e-9/h)
}
```

*What the number proves.* The fields that are linear on pieces are a subspace of $\mathcal{V}$. So with exact integrals the number of negative eigenvalues is a lower bound of the index, for each $N$. If $r$ is constant, the rule of Gauss is exact, and only rounding remains. In general the integrals have an error, and the number is evidence. The bound can be too small: a field that makes $I$ only a little negative can be missed.

On $S^3$ with $N = 200$ the program finds $0$, $2$, $4$ and $6$ for the lengths $3$, $4$, $7$ and $10$, as in @ex:svar-sphere-index. The first negative eigenvalue appears at the length $\pi + 3.23 \cdot 10^{-5}$, a little after the conjugate point. For $\mathbb{C}P^2$, with $r$ constant and equal to $\operatorname{diag}(4, 1, 1)$, it finds $0, 1, 1, 4, 5$ for the lengths $1.5, 2, 3, 4, 5$ (@exr:svar-cpn-index).

## Cut points from a fan of geodesics

By @def:svar-cut-point the points of $\gamma_\xi$ after the cut point are exactly those with a shorter geodesic from $p$. On a surface we can search for one. A *fan* is a table of the points $\exp_p(s \, u(\beta))$ for many directions $\beta$ and times $s$, where $u(\beta)$ is the unit vector with the angle $\beta$.

::: algorithm alg:svar-cut (Cut point on a surface)
Input: the function $F(\beta, s) = \exp_p(s \, u(\beta))$, its fan with the time step $h$, and a direction $\alpha$.

1. For a time $t = mh$ look for a shorter geodesic to $q = F(\alpha, t)$. At each point of the fan that is nearer to $q$ than its neighbours, start Newton's method for $F(\beta, s) = q$. Accept a solution with $s < t$ and $\beta \ne \alpha$.
2. Bisect over $m$ to find the first $m$ for which there is one. It is a little after the cut point.
3. From this solution start Newton's method for $F(\alpha, c) = F(\beta, c)$ in the unknowns $\beta$ and $c$. Return $c$ and $\beta$.
:::

```go file=examples/G8/variation/cut.go region=cut

// Cut returns the cut distance c in the direction a, and the direction b of a second shortest geodesic to the cut point.
// The points after the cut point, and only these, have a shorter geodesic. So a bisection over the times of the fan
// finds a time soon after the cut point. Then c and b solve F(a, c) = F(b, c).
func (f Fan) Cut(a float64) (c, b float64, ok bool) {
    lo, hi, b, s := 0, len(f.P[0])+1, 0.0, 0.0 // no shorter geodesic at the time lo, a shorter one at hi
    for hi-lo > 1 {
        m := (lo + hi) / 2
        if x, y, found := f.shorter(a, m); found {
            hi, b, s = m, x, y
        } else {
            lo = m
        }
    }
    if hi > len(f.P[0]) {
        return 0, 0, false
    }
    t := float64(hi) * f.H
    b, c, ok = solve(func(b, c float64) []float64 { return diff(f.F(a, c), f.F(b, c)) }, b, (s+t)/2)
    return c, b, ok && c > 0 && c <= t && apart(a, b) > 1e-3
}
```

The result is evidence and not a proof. The program can miss a shorter geodesic if the fan is too coarse, and then $c$ is too large. It finds only cut points with two different shortest geodesics.

On the torus $\mathbb{R}^2/\mathbb{Z}^2$, with $72$ directions and $30$ times up to $0.75$, the cut distances in $144$ directions agree with $\frac{1}{2 \max(|\xi_1|, |\xi_2|)}$ up to $3 \cdot 10^{-16}$.

## The cut locus of a point of an ellipsoid

We take the ellipsoid with the half axes $1$, $1.2$, $1.5$ and the point $p = (0.7821, 0.5127, 0.6804)$ of Section 5.9. The fan has $90$ directions and $60$ times up to $4.2$, and the geodesics are computed with steps of length $0.05$. For $20$ directions with equal angles the cut distances go from $2.93808$ to $3.62195$. Each one is smaller than the distance to the first conjugate point, by at least $0.0129$. For the direction $1$ the program gives $3.1524465$, and with half the step the result changes by $3 \cdot 10^{-7}$.

::: figure fig:svar-cut-ellipsoid {fig=g8-svar-cut-ellipsoid width=1.0}
(a) The cut locus (thick) of the point $p$ on the ellipsoid, seen from the side opposite to $p$, inside the conjugate locus with its four cusps. Two geodesics of the same length to one cut point are drawn. (b) The cut distance and the distance to the first conjugate point as functions of the direction. They touch at the directions $1.7209$ and $4.8625$.
:::

The computed points form an arc (@fig:svar-cut-ellipsoid). The two geodesics to a cut point have the directions $\alpha$ and $\beta$ with $\alpha + \beta = 3.4419$ modulo $2\pi$, so they lie symmetric to the line with the angle $1.7209$. For $\alpha = 1.7209$ and for the opposite direction the two geodesics become one. There the cut point is the first conjugate point, at the distances $2.92666$ and $3.45612$. These are the two ends of the arc. Itoh and Kiyohara proved that the cut locus of a point of an ellipsoid is an arc of the curvature line through the opposite point $-p$ [@itohkiyohara2004]. This agrees with @thm:svar-cut-domain: the sphere without an arc is an open disc.

::: check chk:svar-computing
1. On $S^2$, use one piecewise linear field with $N = 2$ pieces on $[0, L]$. For which $L$ does it show that the index is at least $1$?
2. Why does @alg:svar-cut fail on the round sphere?
3. The algorithm uses the fan only to start Newton's method. What goes wrong if the fan has $4$ directions?
:::
