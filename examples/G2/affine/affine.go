// Package affine computes barycentric coordinates, the affine map that sends
// three points to three points, and the convex hull of points in the plane,
// in exact rational arithmetic. It goes with G2, Chapter 5, Section 5.7.
package affine

import (
	"errors"
	"math/big"
	"slices"
)

// A Point is a point of the plane with rational coordinates.
type Point struct{ X, Y *big.Rat }

// Pt returns the point (x, y) with integer coordinates.
func Pt(x, y int64) Point { return Point{big.NewRat(x, 1), big.NewRat(y, 1)} }

func sub(a, b *big.Rat) *big.Rat { return new(big.Rat).Sub(a, b) }
func mul(a, b *big.Rat) *big.Rat { return new(big.Rat).Mul(a, b) }

// cross returns (b - a) x (c - a), twice the signed area of the triangle abc.
// It is positive when a, b, c turn counterclockwise.
func cross(a, b, c Point) *big.Rat {
	return sub(mul(sub(b.X, a.X), sub(c.Y, a.Y)), mul(sub(b.Y, a.Y), sub(c.X, a.X)))
}

// region barycentric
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

// endregion barycentric

// Combine returns the affine combination w[0] p[0] + w[1] p[1] + w[2] p[2].
// The weights must add up to 1.
func Combine(w [3]*big.Rat, p [3]Point) Point {
	x, y := new(big.Rat), new(big.Rat)
	for i := range 3 {
		x.Add(x, mul(w[i], p[i].X))
		y.Add(y, mul(w[i], p[i].Y))
	}
	return Point{x, y}
}

// region affine-map
// AffineMap returns the affine map that sends the points from[0], from[1],
// from[2] to to[0], to[1], to[2]. It fails when from is collinear.
func AffineMap(from, to [3]Point) (func(Point) Point, error) {
	if cross(from[0], from[1], from[2]).Sign() == 0 {
		return nil, errors.New("the three points are collinear")
	}
	return func(x Point) Point {
		w, _ := Barycentric(x, from[0], from[1], from[2])
		return Combine(w, to)
	}, nil
}

// endregion affine-map

// region hull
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

// endregion hull
