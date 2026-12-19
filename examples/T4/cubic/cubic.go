// Package cubic computes with plane cubic curves, for Chapter 1 of T4. It
// lists the points of the projective plane over F_p and of a cubic in it,
// finds the singular points of a cubic over F_p by the gradient, and finds
// the third point of a line with a cubic over Q with exact rationals.
package cubic

import (
	"errors"
	"math/big"
)

// Cubic is a homogeneous polynomial of degree 3 in X, Y, Z with integer
// coefficients. C[i][j] is the coefficient of X^i Y^j Z^(3-i-j), for
// i + j <= 3; the other entries are 0.
type Cubic struct{ C [4][4]int64 }

// Weierstrass returns the cubic of the affine equation
// y^2 + a1 xy + a3 y = x^3 + a2 x^2 + a4 x + a6, that is
// F = Y^2 Z + a1 XYZ + a3 YZ^2 - X^3 - a2 X^2 Z - a4 XZ^2 - a6 Z^3.
func Weierstrass(a1, a2, a3, a4, a6 int64) Cubic {
	var f Cubic
	f.C[0][2] = 1
	f.C[1][1] = a1
	f.C[0][1] = a3
	f.C[3][0] = -1
	f.C[2][0] = -a2
	f.C[1][0] = -a4
	f.C[0][0] = -a6
	return f
}

// ProjPoint is a point [X : Y : Z] of the projective plane over F_p, written
// with its last nonzero coordinate equal to 1.
type ProjPoint struct{ X, Y, Z int64 }

func mod(a, p int64) int64 {
	a %= p
	if a < 0 {
		a += p
	}
	return a
}

func powMod(a int64, e int, p int64) int64 {
	r := int64(1) % p
	for range e {
		r = r * mod(a, p) % p
	}
	return r
}

// Eval returns F(x, y, z) mod p.
func (f Cubic) Eval(x, y, z, p int64) int64 {
	var s int64
	for i := 0; i <= 3; i++ {
		for j := 0; i+j <= 3; j++ {
			m := mod(f.C[i][j], p) * powMod(x, i, p) % p
			m = m * powMod(y, j, p) % p
			s = (s + m*powMod(z, 3-i-j, p)) % p
		}
	}
	return s
}

// Grad returns the three partial derivatives (F_X, F_Y, F_Z) at (x, y, z),
// mod p. The derivative of X^i is i X^(i-1), as for the formal derivative.
func (f Cubic) Grad(x, y, z, p int64) [3]int64 {
	var g [3]int64
	for i := 0; i <= 3; i++ {
		for j := 0; i+j <= 3; j++ {
			k := 3 - i - j
			c := mod(f.C[i][j], p)
			if i > 0 {
				m := c * int64(i) % p * powMod(x, i-1, p) % p
				g[0] = (g[0] + m*powMod(y, j, p)%p*powMod(z, k, p)) % p
			}
			if j > 0 {
				m := c * int64(j) % p * powMod(x, i, p) % p
				g[1] = (g[1] + m*powMod(y, j-1, p)%p*powMod(z, k, p)) % p
			}
			if k > 0 {
				m := c * int64(k) % p * powMod(x, i, p) % p
				g[2] = (g[2] + m*powMod(y, j, p)%p*powMod(z, k-1, p)) % p
			}
		}
	}
	return g
}

// region proj

// PlanePoints returns the p^2 + p + 1 points of the projective plane over
// F_p: first the points [x : y : 1] of the affine chart, then the points
// [x : 1 : 0] and [1 : 0 : 0] of the line at infinity. Every nonzero vector
// of F_p^3 is a nonzero multiple of exactly one of them.
func PlanePoints(p int64) []ProjPoint {
	var out []ProjPoint
	for y := range p {
		for x := range p {
			out = append(out, ProjPoint{x, y, 1})
		}
	}
	for x := range p {
		out = append(out, ProjPoint{x, 1, 0})
	}
	return append(out, ProjPoint{1, 0, 0})
}

// CurvePoints returns the points of the plane over F_p at which f vanishes.
func CurvePoints(f Cubic, p int64) []ProjPoint {
	var out []ProjPoint
	for _, q := range PlanePoints(p) {
		if f.Eval(q.X, q.Y, q.Z, p) == 0 {
			out = append(out, q)
		}
	}
	return out
}

// endregion

// region singular

// SingularPoints returns the points of the curve f = 0 over F_p at which
// the three partial derivatives vanish as well. It sees only the points
// with coordinates in F_p, not those over an extension of F_p.
func SingularPoints(f Cubic, p int64) []ProjPoint {
	var out []ProjPoint
	for _, q := range CurvePoints(f, p) {
		if f.Grad(q.X, q.Y, q.Z, p) == [3]int64{} {
			out = append(out, q)
		}
	}
	return out
}

// endregion

// Point is a point [X : Y : Z] of the projective plane over Q. An affine
// point (x, y) has Z = 1; a point at infinity has Z = 0.
type Point struct{ X, Y, Z *big.Rat }

// Affine returns the point (x, y) = [x : y : 1].
func Affine(x, y *big.Rat) Point { return Point{x, y, big.NewRat(1, 1)} }

// AffineInt returns the point (a/b, c/d).
func AffineInt(a, b, c, d int64) Point { return Affine(big.NewRat(a, b), big.NewRat(c, d)) }

// IsInf reports whether P lies on the line at infinity.
func (P Point) IsInf() bool { return P.Z.Sign() == 0 }

// Equal reports whether P and Q are the same point of the plane.
func (P Point) Equal(Q Point) bool {
	// [a] = [b] when the cross products of the coordinate vectors vanish
	a := [3]*big.Rat{P.X, P.Y, P.Z}
	b := [3]*big.Rat{Q.X, Q.Y, Q.Z}
	for i := range 3 {
		for j := i + 1; j < 3; j++ {
			l := new(big.Rat).Mul(a[i], b[j])
			r := new(big.Rat).Mul(a[j], b[i])
			if l.Cmp(r) != 0 {
				return false
			}
		}
	}
	return true
}

func (P Point) String() string {
	if P.IsInf() {
		return "[" + P.X.RatString() + " : " + P.Y.RatString() + " : 0]"
	}
	return "(" + P.X.RatString() + ", " + P.Y.RatString() + ")"
}

func rat(n int64) *big.Rat { return big.NewRat(n, 1) }

func ratPow(x *big.Rat, e int) *big.Rat {
	r := rat(1)
	for range e {
		r.Mul(r, x)
	}
	return r
}

// at returns f(x, y) = F(x, y, 1) and its partial derivatives f_x and f_y.
func (f Cubic) at(x, y *big.Rat) (v, fx, fy *big.Rat) {
	v, fx, fy = rat(0), rat(0), rat(0)
	for i := 0; i <= 3; i++ {
		for j := 0; i+j <= 3; j++ {
			c := rat(f.C[i][j])
			m := new(big.Rat).Mul(c, ratPow(x, i))
			v.Add(v, m.Mul(m, ratPow(y, j)))
			if i > 0 {
				m := new(big.Rat).Mul(c, rat(int64(i)))
				m.Mul(m, ratPow(x, i-1))
				fx.Add(fx, m.Mul(m, ratPow(y, j)))
			}
			if j > 0 {
				m := new(big.Rat).Mul(c, rat(int64(j)))
				m.Mul(m, ratPow(x, i))
				fy.Add(fy, m.Mul(m, ratPow(y, j-1)))
			}
		}
	}
	return v, fx, fy
}

// Errors of Third.
var (
	ErrInfinite = errors.New("cubic: the method works with affine points only")
	ErrSingular = errors.New("cubic: the tangent at a singular point is not defined")
	ErrOnCurve  = errors.New("cubic: the point is not on the curve")
	ErrLine     = errors.New("cubic: the line lies on the curve")
)

// region third

// Third returns the third point P * Q in which the line through the affine
// points P and Q of the curve f = 0 meets the curve; for P = Q the line is
// the tangent at P. It restricts f to the line P + t d, where d = Q - P for
// a chord and d = (-f_y(P), f_x(P)) for a tangent, so that g(t) = f(P + t d)
// is a cubic with the known roots 0 and 1, or 0 twice. The sum of the three
// roots is -c2/c3, where c2 and c3 are the coefficients of t^2 and t^3.
func Third(f Cubic, P, Q Point) (Point, error) {
	if P.IsInf() || Q.IsInf() {
		return Point{}, ErrInfinite
	}
	for _, R := range []Point{P, Q} {
		if v, _, _ := f.at(R.X, R.Y); v.Sign() != 0 {
			return Point{}, ErrOnCurve
		}
	}
	tangent := P.Equal(Q)
	var dx, dy *big.Rat
	if tangent {
		_, fx, fy := f.at(P.X, P.Y)
		if fx.Sign() == 0 && fy.Sign() == 0 {
			return Point{}, ErrSingular
		}
		dx, dy = new(big.Rat).Neg(fy), fx // the tangent f_x(x - a) + f_y(y - b) = 0
	} else {
		dx, dy = new(big.Rat).Sub(Q.X, P.X), new(big.Rat).Sub(Q.Y, P.Y)
	}
	var g [4]*big.Rat // g(0), g(1), g(2), g(3)
	for t := range 4 {
		x := new(big.Rat).Add(P.X, new(big.Rat).Mul(rat(int64(t)), dx))
		y := new(big.Rat).Add(P.Y, new(big.Rat).Mul(rat(int64(t)), dy))
		g[t], _, _ = f.at(x, y)
	}
	// finite differences: 6 c3 = g(3) - 3g(2) + 3g(1) - g(0), 2 c2 + 6 c3 = g(2) - 2g(1) + g(0)
	d3 := new(big.Rat).Sub(g[3], new(big.Rat).Mul(rat(3), g[2]))
	d3.Add(d3, new(big.Rat).Mul(rat(3), g[1])).Sub(d3, g[0])
	d2 := new(big.Rat).Sub(g[2], new(big.Rat).Mul(rat(2), g[1]))
	d2.Add(d2, g[0])
	c3 := new(big.Rat).Quo(d3, rat(6))
	c2 := new(big.Rat).Quo(new(big.Rat).Sub(d2, d3), rat(2))
	if c3.Sign() == 0 {
		if c2.Sign() == 0 {
			return Point{}, ErrLine // g has the roots 0, 1 or 0, 0 and degree < 2
		}
		return Point{dx, dy, rat(0)}, nil // the third point is at infinity
	}
	t3 := new(big.Rat).Neg(new(big.Rat).Quo(c2, c3)) // the sum of the roots
	if !tangent {
		t3.Sub(t3, rat(1))
	}
	x := new(big.Rat).Add(P.X, new(big.Rat).Mul(t3, dx))
	y := new(big.Rat).Add(P.Y, new(big.Rat).Mul(t3, dy))
	return Affine(x, y), nil
}

// endregion

// Curve is a Weierstrass equation y^2 + a1 xy + a3 y = x^3 + a2 x^2 + a4 x + a6
// with integer coefficients, with its point O = [0 : 1 : 0].
type Curve struct{ A1, A2, A3, A4, A6 int64 }

// Cubic returns the homogeneous cubic of the curve.
func (E Curve) Cubic() Cubic { return Weierstrass(E.A1, E.A2, E.A3, E.A4, E.A6) }

// O returns the point [0 : 1 : 0] at infinity of the curve.
func O() Point { return Point{rat(0), rat(1), rat(0)} }

// star returns O * R: the vertical line through R meets the curve again at
// (x, -y - a1 x - a3), and the line at infinity meets it three times at O.
func (E Curve) star(R Point) Point {
	if R.IsInf() {
		return O()
	}
	y := new(big.Rat).Neg(R.Y)
	y.Sub(y, new(big.Rat).Mul(rat(E.A1), R.X)).Sub(y, rat(E.A3))
	return Affine(R.X, y)
}

// Add returns P + Q = O * (P * Q) by the chord-and-tangent rule.
func (E Curve) Add(P, Q Point) (Point, error) {
	switch {
	case P.IsInf():
		return Q, nil // O * Q is the reflection of Q, and O * (O * Q) = Q
	case Q.IsInf():
		return P, nil
	}
	if P.X.Cmp(Q.X) == 0 && E.star(P).Equal(Q) {
		return O(), nil // the vertical line through P and Q meets the curve at O
	}
	R, err := Third(E.Cubic(), P, Q)
	if err != nil {
		return Point{}, err
	}
	return E.star(R), nil
}

// Multiples returns P, 2P, ..., nP.
func (E Curve) Multiples(P Point, n int) ([]Point, error) {
	out := []Point{P}
	for len(out) < n {
		R, err := E.Add(out[len(out)-1], P)
		if err != nil {
			return nil, err
		}
		out = append(out, R)
	}
	return out, nil
}
