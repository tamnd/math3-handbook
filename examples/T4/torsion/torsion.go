// Package torsion finds the points of finite order of an elliptic curve
//
//	y^2 = x^3 + ax + b,  a, b integers,
//
// over the rationals, for T4, Chapter 3. NagellLutz lists the candidates that
// the Nagell-Lutz theorem allows and keeps those of finite order. Psi and Phi
// compute the division polynomials by their recursion, with integer
// coefficients. ReductionBound counts the points of the reduced curves over
// F_p for small primes p of good reduction; their gcd is a multiple of the
// order of the torsion subgroup. The group law comes from the package
// ellcurve of Chapter 2.
package torsion

import (
	"math/big"
	"sort"

	"github.com/tamnd/math3-handbook/examples/T4/ellcurve"
)

// Point is a point (X, Y) of finite order of y^2 = x^3 + ax + b with integer
// coordinates, together with its order.
type Point struct {
	X, Y  int64
	Order int
}

// Disc is 4a^3 + 27b^2. The discriminant of the curve is -16 times it.
func Disc(a, b int64) *big.Int {
	A, B := big.NewInt(a), big.NewInt(b)
	d := new(big.Int).Exp(A, big.NewInt(3), nil)
	d.Mul(d, big.NewInt(4))
	e := new(big.Int).Mul(B, B)
	e.Mul(e, big.NewInt(27))
	return d.Add(d, e)
}

// region nagell-lutz
// NagellLutz returns the affine points of finite order of y^2 = x^3 + ax + b,
// ordered by x and then by y, for a curve with 4a^3 + 27b^2 != 0. The
// candidates are the integer points with y = 0 or y^2 | 4a^3 + 27b^2. A
// candidate P has finite order when its multiples reach O while every
// multiple is again a candidate; a multiple that is not a candidate shows
// that P has infinite order.
func NagellLutz(a, b int64) []Point {
	E := ellcurve.NewQ(0, 0, 0, a, b)
	D := Disc(a, b)
	var out []Point
	for _, y := range candidateY(D) {
		for _, x := range intRoots(a, b-y*y) {
			for _, s := range signs(y) {
				P := E.PointInt(x, s)
				if n := order(E, P, D); n > 0 {
					out = append(out, Point{x, s, n})
				}
			}
		}
	}
	sort.Slice(out, func(i, j int) bool {
		if out[i].X != out[j].X {
			return out[i].X < out[j].X
		}
		return out[i].Y < out[j].Y
	})
	return out
}

// order follows P, 2P, 3P, ... and returns the first k with kP = O, or 0 as
// soon as a multiple breaks the conditions of the Nagell-Lutz theorem.
func order(E *ellcurve.Curve[*big.Rat], P ellcurve.Point[*big.Rat], D *big.Int) int {
	R := P
	for k := 1; ; k++ {
		if R.Inf {
			return k
		}
		if !candidate(R, D) {
			return 0
		}
		var err error
		if R, err = E.Add(R, P); err != nil {
			return 0
		}
	}
}

// endregion

// candidate reports whether R has integer coordinates with y = 0 or y^2 | D.
func candidate(R ellcurve.Point[*big.Rat], D *big.Int) bool {
	if !R.X.IsInt() || !R.Y.IsInt() {
		return false
	}
	y := R.Y.Num()
	if y.Sign() == 0 {
		return true
	}
	y2 := new(big.Int).Mul(y, y)
	return new(big.Int).Rem(D, y2).Sign() == 0
}

// candidateY lists 0 and the y > 0 with y^2 | D, for D != 0.
func candidateY(D *big.Int) []int64 {
	out := []int64{0}
	r := new(big.Int).Sqrt(new(big.Int).Abs(D)).Int64()
	for y := int64(1); y <= r; y++ {
		y2 := big.NewInt(y * y)
		if new(big.Int).Rem(D, y2).Sign() == 0 {
			out = append(out, y)
		}
	}
	return out
}

// signs is {0} for y = 0 and {-y, y} otherwise.
func signs(y int64) []int64 {
	if y == 0 {
		return []int64{0}
	}
	return []int64{-y, y}
}

// intRoots lists the integer roots of x^3 + ax + c in increasing order. A
// nonzero root divides c; for c = 0 the roots are 0 and those of x^2 + a.
func intRoots(a, c int64) []int64 {
	f := func(x int64) bool { return x*x*x+a*x+c == 0 }
	var out []int64
	if c == 0 {
		out = append(out, 0)
		if a < 0 {
			r := new(big.Int).Sqrt(big.NewInt(-a)).Int64()
			if r*r == -a {
				out = append(out, -r, r)
			}
		}
	} else {
		m := c
		if m < 0 {
			m = -m
		}
		for d := int64(1); d*d <= m; d++ {
			if m%d != 0 {
				continue
			}
			for _, x := range []int64{d, -d, m / d, -m / d} {
				if f(x) && !contains(out, x) {
					out = append(out, x)
				}
			}
		}
	}
	sort.Slice(out, func(i, j int) bool { return out[i] < out[j] })
	return out
}

func contains(s []int64, v int64) bool {
	for _, w := range s {
		if w == v {
			return true
		}
	}
	return false
}

// Torsion is the order of the torsion subgroup of y^2 = x^3 + ax + b over Q:
// the number of points of finite order, with O.
func Torsion(a, b int64) int { return len(NagellLutz(a, b)) + 1 }
