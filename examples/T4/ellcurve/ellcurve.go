// Package ellcurve computes with points on a curve in general Weierstrass form
//
//	y^2 + a1 xy + a3 y = x^3 + a2 x^2 + a4 x + a6
//
// over the rationals, with exact big.Rat arithmetic, and over F_p or Z/nZ,
// with big.Int residues. It adds, negates, doubles and multiplies points by
// the chord-and-tangent rule, computes the quantities b2, b4, b6, b8, c4, c6,
// the discriminant and the j-invariant, applies admissible changes of
// variables, and brings a curve to the short form y^2 = x^3 + ax + b.
//
// This is the package of T4, Chapter 2. The later packages of T4 import it.
// A curve and its points are generic in the type E of the field elements:
//
//	E := ellcurve.NewQ(0, 0, 1, -1, 0)    // y^2 + y = x^3 - x over Q
//	P := E.PointInt(0, 0)
//	Q, _ := E.Mul(5, P)                   // (1/4, -5/8)
//
//	F := ellcurve.NewFp(5, 0, 0, 0, 1, 1) // y^2 = x^3 + x + 1 over F_5
//	pts, _ := F.Points()                  // 9 points, with O
package ellcurve

import (
	"errors"
	"math/big"
	"strings"
)

// Curve is a Weierstrass equation y^2 + a1 xy + a3 y = x^3 + a2 x^2 + a4 x + a6
// with coefficients in the field F. It is an elliptic curve when its
// discriminant is not zero (IsElliptic). The coefficients are never changed.
type Curve[E any] struct {
	F                  Field[E]
	A1, A2, A3, A4, A6 E
}

// Point is a point of a curve: the point O at infinity when Inf is true, and
// otherwise the affine point (X, Y).
type Point[E any] struct {
	X, Y E
	Inf  bool
}

// ErrSingular is returned for the j-invariant or the short form of an
// equation whose discriminant is zero.
var ErrSingular = errors.New("ellcurve: the discriminant is zero")

// ErrCharacteristic is returned when a step needs 2 or 3 to be invertible.
var ErrCharacteristic = errors.New("ellcurve: the step needs a field of characteristic other than 2 and 3")

// New is the curve [a1, a2, a3, a4, a6] over the field f.
func New[E any](f Field[E], a1, a2, a3, a4, a6 E) *Curve[E] {
	return &Curve[E]{F: f, A1: a1, A2: a2, A3: a3, A4: a4, A6: a6}
}

// NewQ is the curve [a1, a2, a3, a4, a6] with integer coefficients over Q.
func NewQ(a1, a2, a3, a4, a6 int64) *Curve[*big.Rat] {
	return New[*big.Rat](Q, Q.Int(a1), Q.Int(a2), Q.Int(a3), Q.Int(a4), Q.Int(a6))
}

// NewFp is the curve [a1, a2, a3, a4, a6] over Z/pZ, reduced modulo p.
func NewFp(p, a1, a2, a3, a4, a6 int64) *Curve[*big.Int] {
	f := Fp(p)
	return New[*big.Int](f, f.Int(a1), f.Int(a2), f.Int(a3), f.Int(a4), f.Int(a6))
}

// Short is the curve y^2 = x^3 + ax + b over the field f.
func Short[E any](f Field[E], a, b E) *Curve[E] {
	return New(f, f.Zero(), f.Zero(), f.Zero(), a, b)
}

// String writes the curve as the list [a1, a2, a3, a4, a6].
func (c *Curve[E]) String() string {
	parts := []string{}
	for _, a := range []E{c.A1, c.A2, c.A3, c.A4, c.A6} {
		parts = append(parts, c.F.String(a))
	}
	return "[" + strings.Join(parts, ", ") + "]"
}

// O is the point at infinity, the zero of the group.
func (c *Curve[E]) O() Point[E] { return Point[E]{X: c.F.Zero(), Y: c.F.Zero(), Inf: true} }

// Point is the affine point (x, y). It does not check that it lies on c.
func (c *Curve[E]) Point(x, y E) Point[E] { return Point[E]{X: x, Y: y} }

// PointInt is the affine point (x, y) with integer coordinates.
func (c *Curve[E]) PointInt(x, y int64) Point[E] { return c.Point(c.F.Int(x), c.F.Int(y)) }

// FormatPoint writes O or (x, y).
func (c *Curve[E]) FormatPoint(P Point[E]) string {
	if P.Inf {
		return "O"
	}
	return "(" + c.F.String(P.X) + ", " + c.F.String(P.Y) + ")"
}

func (c *Curve[E]) isZero(a E) bool { return c.F.Equal(a, c.F.Zero()) }

// lhs and rhs are the two sides of the equation at (x, y).
func (c *Curve[E]) lhs(x, y E) E {
	f := c.F
	return f.Add(f.Mul(y, y), f.Add(f.Mul(c.A1, f.Mul(x, y)), f.Mul(c.A3, y)))
}

func (c *Curve[E]) rhs(x E) E {
	f := c.F
	x2 := f.Mul(x, x)
	return f.Add(f.Add(f.Mul(x2, x), f.Mul(c.A2, x2)), f.Add(f.Mul(c.A4, x), c.A6))
}

// OnCurve reports whether P lies on c. The point O always does.
func (c *Curve[E]) OnCurve(P Point[E]) bool {
	return P.Inf || c.F.Equal(c.lhs(P.X, P.Y), c.rhs(P.X))
}

// Equal reports whether P and Q are the same point.
func (c *Curve[E]) Equal(P, Q Point[E]) bool {
	if P.Inf || Q.Inf {
		return P.Inf == Q.Inf
	}
	return c.F.Equal(P.X, Q.X) && c.F.Equal(P.Y, Q.Y)
}

// Neg is -P. For P = (x, y) it is (x, -y - a1 x - a3), the other point of the
// vertical line through P.
func (c *Curve[E]) Neg(P Point[E]) Point[E] {
	if P.Inf {
		return P
	}
	f := c.F
	return c.Point(P.X, f.Sub(f.Neg(P.Y), f.Add(f.Mul(c.A1, P.X), c.A3)))
}

// Add is P + Q by the chord-and-tangent rule. Over a field the error is
// always nil. Over Z/nZ with n composite it is a *NotInvertibleError when a
// denominator has a common factor with n.
func (c *Curve[E]) Add(P, Q Point[E]) (Point[E], error) {
	if P.Inf {
		return Q, nil
	}
	if Q.Inf {
		return P, nil
	}
	f := c.F
	// region add
	var num, den, nu E // the line through P and Q is y = (num x + nu)/den
	if f.Equal(P.X, Q.X) {
		if f.Equal(Q.Y, c.Neg(P).Y) {
			return c.O(), nil // Q = -P: the line is vertical
		}
		// Q = P: the tangent, of slope (3x^2 + 2a2 x + a4 - a1 y)/(2y + a1 x + a3)
		x, y := P.X, P.Y
		xx := f.Mul(x, x)
		num = f.Add(f.Mul(f.Int(3), xx), f.Mul(f.Int(2), f.Mul(c.A2, x)))
		num = f.Sub(f.Add(num, c.A4), f.Mul(c.A1, y))
		den = f.Add(f.Add(f.Mul(f.Int(2), y), f.Mul(c.A1, x)), c.A3)
		nu = f.Add(f.Neg(f.Mul(xx, x)), f.Mul(c.A4, x))
		nu = f.Sub(f.Add(nu, f.Mul(f.Int(2), c.A6)), f.Mul(c.A3, y))
	} else {
		// the chord, of slope (y2 - y1)/(x2 - x1)
		num = f.Sub(Q.Y, P.Y)
		den = f.Sub(Q.X, P.X)
		nu = f.Sub(f.Mul(P.Y, Q.X), f.Mul(Q.Y, P.X))
	}
	inv, err := f.Inv(den)
	if err != nil {
		return c.O(), err
	}
	lam := f.Mul(num, inv)
	nu = f.Mul(nu, inv)
	// x3 = lam^2 + a1 lam - a2 - x1 - x2 and y3 = -(lam + a1) x3 - nu - a3
	x3 := f.Sub(f.Add(f.Mul(lam, lam), f.Mul(c.A1, lam)), f.Add(c.A2, f.Add(P.X, Q.X)))
	y3 := f.Sub(f.Neg(f.Mul(f.Add(lam, c.A1), x3)), f.Add(nu, c.A3))
	// endregion
	return c.Point(x3, y3), nil
}

// Sub is P - Q.
func (c *Curve[E]) Sub(P, Q Point[E]) (Point[E], error) { return c.Add(P, c.Neg(Q)) }

// Double is 2P, by the tangent at P.
func (c *Curve[E]) Double(P Point[E]) (Point[E], error) { return c.Add(P, P) }

// Third is P * Q, the third point of the line through P and Q, which is
// -(P + Q).
func (c *Curve[E]) Third(P, Q Point[E]) (Point[E], error) {
	S, err := c.Add(P, Q)
	return c.Neg(S), err
}

// Mul is nP, by doubling and adding along the binary digits of |n|.
func (c *Curve[E]) Mul(n int64, P Point[E]) (Point[E], error) {
	return c.MulBig(big.NewInt(n), P)
}

// MulBig is nP for an integer n of any size.
func (c *Curve[E]) MulBig(n *big.Int, P Point[E]) (Point[E], error) {
	if n.Sign() < 0 {
		return c.MulBig(new(big.Int).Neg(n), c.Neg(P))
	}
	R := c.O()
	for i := n.BitLen() - 1; i >= 0; i-- {
		var err error
		if R, err = c.Double(R); err != nil {
			return R, err
		}
		if n.Bit(i) == 1 {
			if R, err = c.Add(R, P); err != nil {
				return R, err
			}
		}
	}
	return R, nil
}

// Multiples lists P, 2P, ..., nP.
func (c *Curve[E]) Multiples(P Point[E], n int) ([]Point[E], error) {
	out := make([]Point[E], 0, n)
	R := c.O()
	for range n {
		var err error
		if R, err = c.Add(R, P); err != nil {
			return out, err
		}
		out = append(out, R)
	}
	return out, nil
}

// Order is the least k >= 1 with kP = O, or 0 when no k <= limit works.
func (c *Curve[E]) Order(P Point[E], limit int) (int, error) {
	R := P
	for k := 1; k <= limit; k++ {
		if R.Inf {
			return k, nil
		}
		var err error
		if R, err = c.Add(R, P); err != nil {
			return 0, err
		}
	}
	return 0, nil
}

// Points lists the points of a curve over a finite field: O first, then the
// affine points (x, y) in the order of x and then y. The field must be Finite.
func (c *Curve[E]) Points() ([]Point[E], error) {
	ff, ok := c.F.(Finite[E])
	if !ok {
		return nil, errors.New("ellcurve: Points needs a finite field")
	}
	els := ff.Elements()
	out := []Point[E]{c.O()}
	for _, x := range els {
		r := c.rhs(x)
		for _, y := range els {
			if c.F.Equal(c.lhs(x, y), r) {
				out = append(out, c.Point(x, y))
			}
		}
	}
	return out, nil
}
