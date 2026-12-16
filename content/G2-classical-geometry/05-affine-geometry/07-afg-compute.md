---
title: Affine maps by computer
---

The package examples/G2/affine computes with points of the plane with rational coordinates, in the exact fractions of Go's `math/big`, so a test whether a point lies on a line has no rounding error. The programs rest on the cross product
$$ (B - A) \times (C - A) = (b_1 - a_1)(c_2 - a_2) - (b_2 - a_2)(c_1 - a_1) . $$
It is twice the signed area of the triangle $ABC$. It is positive when $A$, $B$, $C$ turn counterclockwise, and zero when they lie on one line.

## Barycentric coordinates

Let $X - A = \lambda_1 (B - A) + \lambda_2 (C - A)$. The cross product of both sides with $C - A$, and of $B - A$ with both sides, gives $\lambda_1$ and $\lambda_2$, since $v \times v = 0$. This is Cramer's rule.

::: algorithm alg:afg-barycentric (Barycentric coordinates)
1. $d \gets (B - A) \times (C - A)$; if $d = 0$, stop: the points are on one line
2. $\lambda_1 \gets (X - A) \times (C - A) / d$
3. $\lambda_2 \gets (B - A) \times (X - A) / d$
4. return $(1 - \lambda_1 - \lambda_2, \ \lambda_1, \ \lambda_2)$
:::

```go file=examples/G2/affine/affine.go region=barycentric
// Barycentric returns the barycentric coordinates of x with respect to the
// triangle abc. It fails when a, b and c are collinear.
func Barycentric(x, a, b, c Point) ([3]*big.Rat, error) {
    d := cross(a, b, c)
    if d.Sign() == 0 {
        return [3]*big.Rat{}, errors.New("the three points are collinear")
    }
    l1 := new(big.Rat).Quo(cross(a, x, c), d)
    l2 := new(big.Rat).Quo(cross(a, b, x), d)
    l0 := sub(sub(big.NewRat(1, 1), l1), l2)
    return [3]*big.Rat{l0, l1, l2}, nil
}
```

Here `cross(a, b, c)` is $(B - A) \times (C - A)$. By @thm:afg-maps-basis, the function `AffineMap` of the package combines three image points with the barycentric coordinates of $X$, and the tests check it on @ex:afg-map-triangle.

## The convex hull in the plane

The convex hull of finitely many points of the plane is a convex polygon. [Andrew's monotone chain]{.idx} sorts the points from left to right and builds the lower and the upper boundary in one pass each [@andrew1979]. A counterclockwise boundary turns left at each corner, so the program removes the last point of the path while the path makes a right turn or no turn.

::: algorithm alg:afg-hull (Convex hull by the monotone chain)
1. sort the points by $x$, and points with equal $x$ by $y$
2. for each point $Q$ in this order: while the path has two points $U$, $V$ at its end with $(V - U) \times (Q - U) \le 0$, remove $V$; then add $Q$ to the path. The path is the lower boundary
3. repeat step 2 with the points in the reverse order, to get the upper boundary
4. return the lower boundary without its last point, followed by the upper boundary without its last point
:::

```go file=examples/G2/affine/affine.go region=hull
// Hull returns the vertices of the convex hull of the points, counterclockwise
// from the point with the least x (and then the least y). A point inside an
// edge of the hull is not a vertex.
func Hull(pts []Point) []Point {
    p := slices.Clone(pts)
    slices.SortFunc(p, func(a, b Point) int {
        if c := a.X.Cmp(b.X); c != 0 {
            return c
        }
        return a.Y.Cmp(b.Y)
    })
    if len(p) < 3 {
        return p
    }
    lower := chain(p)
    slices.Reverse(p)
    upper := chain(p)
    return append(lower[:len(lower)-1], upper[:len(upper)-1]...)
}

// chain walks through the points in order and keeps a path that turns left
// at each of its inner vertices.
func chain(p []Point) []Point {
    var h []Point
    for _, q := range p {
        for len(h) >= 2 && cross(h[len(h)-2], h[len(h)-1], q).Sign() <= 0 {
            h = h[:len(h)-1]
        }
        h = append(h, q)
    }
    return h
}
```

Each point enters each path once and leaves it at most once, so the passes take a time proportional to the number $N$ of points, and the sort a time proportional to $N \log N$. An affine map keeps convex hulls, and a test checks that the hull of the image under the map of @ex:afg-map-triangle is the image of the hull. @exr:afg-helly-discs tests Helly's theorem on random discs.

::: check chk:afg-compute
1. Compute $(B - A) \times (C - A)$ for $A = (0, 0)$, $B = (2, 1)$, $C = (1, 3)$. Do the points turn counterclockwise?
2. Run @alg:afg-barycentric by hand for $X = (1, 1)$ and the triangle of question 1.
3. Which points of $(0, 0)$, $(1, 0)$, $(2, 0)$, $(1, 1)$ does @alg:afg-hull return, and in which order?
:::
