// Package torus computes the complex torus C/Lambda of an elliptic curve
// over the reals, for T4, Chapter 8: the invariants g2 and g3 of the
// lattice, its periods by the arithmetic-geometric mean, the map
// z -> (wp(z), wp'(z)) and its inverse on the real points.
//
// A curve is a Weierstrass equation [a1, a2, a3, a4, a6] with real
// coefficients. The change X = x + b2/12, Y = 2y + a1 x + a3 turns it into
// Y^2 = 4X^3 - g2 X - g3 with g2 = c4/12 and g3 = c6/216, and the lattice
// of the curve is the lattice with these invariants.
package torus

import "errors"

// Curve holds the coefficients a1, a2, a3, a4, a6 of
// y^2 + a1 xy + a3 y = x^3 + a2 x^2 + a4 x + a6.
type Curve struct {
	A1, A2, A3, A4, A6 float64
}

// ErrSingular is returned for a curve with discriminant 0.
var ErrSingular = errors.New("torus: the discriminant is 0")

// ErrNotOnCurve is returned by Log for a point that is not a real point
// of the curve.
var ErrNotOnCurve = errors.New("torus: the point is not on the curve")

func (c Curve) b() (b2, b4, b6 float64) {
	b2 = c.A1*c.A1 + 4*c.A2
	b4 = 2*c.A4 + c.A1*c.A3
	b6 = c.A3*c.A3 + 4*c.A6
	return
}

// region invariants
// Invariants returns g2 = c4/12 and g3 = c6/216, the invariants of the
// lattice of c, and the discriminant g2^3 - 27 g3^2 = (c4^3 - c6^2)/1728.
func (c Curve) Invariants() (g2, g3, disc float64) {
	b2, b4, b6 := c.b()
	c4 := b2*b2 - 24*b4
	c6 := -b2*b2*b2 + 36*b2*b4 - 216*b6
	g2, g3 = c4/12, c6/216
	return g2, g3, g2*g2*g2 - 27*g3*g3
}

// endregion

// ToLattice sends a point (x, y) of c to the point (X, Y) of
// Y^2 = 4X^3 - g2 X - g3, and FromLattice is its inverse.
func (c Curve) ToLattice(x, y float64) (X, Y float64) {
	b2, _, _ := c.b()
	return x + b2/12, 2*y + c.A1*x + c.A3
}

// FromLattice is the inverse of ToLattice.
func (c Curve) FromLattice(X, Y complex128) (x, y complex128) {
	b2, _, _ := c.b()
	x = X - complex(b2/12, 0)
	y = (Y - complex(c.A1, 0)*x - complex(c.A3, 0)) / 2
	return x, y
}
