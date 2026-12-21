package lseries

import (
	"errors"
	"math"
	"math/big"

	"github.com/tamnd/math3-handbook/examples/T4/ecfp"
	"github.com/tamnd/math3-handbook/examples/T4/height"
)

// Point is a rational point (X, Y) of a curve, or O when Inf.
type Point struct {
	X, Y *big.Rat
	Inf  bool
}

// Pt is the point (x, y) with integer coordinates.
func Pt(x, y int64) Point { return Point{X: big.NewRat(x, 1), Y: big.NewRat(y, 1)} }

// Add returns P + Q by the chord and tangent rule for the long Weierstrass
// form.
func Add(c ecfp.Curve, P, Q Point) Point {
	switch {
	case P.Inf:
		return Q
	case Q.Inf:
		return P
	}
	r := func(n int64) *big.Rat { return big.NewRat(n, 1) }
	a1, a2, a3, a4 := r(c.A1), r(c.A2), r(c.A3), r(c.A4)
	var l, nu big.Rat
	if P.X.Cmp(Q.X) == 0 {
		// Q = -P when y_P + y_Q + a1 x + a3 = 0
		var s big.Rat
		s.Add(P.Y, Q.Y)
		s.Add(&s, new(big.Rat).Mul(a1, P.X))
		s.Add(&s, a3)
		if s.Sign() == 0 {
			return Point{Inf: true}
		}
		// l = (3x^2 + 2 a2 x + a4 - a1 y)/(2y + a1 x + a3)
		var num big.Rat
		num.Mul(P.X, P.X)
		num.Mul(&num, r(3))
		num.Add(&num, new(big.Rat).Mul(new(big.Rat).Mul(r(2), a2), P.X))
		num.Add(&num, a4)
		num.Sub(&num, new(big.Rat).Mul(a1, P.Y))
		den := new(big.Rat).Mul(r(2), P.Y)
		den.Add(den, new(big.Rat).Mul(a1, P.X))
		den.Add(den, a3)
		l.Quo(&num, den)
	} else {
		l.Quo(new(big.Rat).Sub(Q.Y, P.Y), new(big.Rat).Sub(Q.X, P.X))
	}
	nu.Sub(P.Y, new(big.Rat).Mul(&l, P.X))
	x := new(big.Rat).Mul(&l, &l)
	x.Add(x, new(big.Rat).Mul(a1, &l))
	x.Sub(x, a2)
	x.Sub(x, P.X)
	x.Sub(x, Q.X)
	y := new(big.Rat).Add(&l, a1)
	y.Mul(y, x)
	y.Add(y, &nu)
	y.Add(y, a3)
	y.Neg(y)
	return Point{X: x, Y: y}
}

// ErrTorsion is returned by Height for the point O.
var ErrTorsion = errors.New("lseries: the point is O")

// region height
// Height returns the canonical height of P in the normalization of
// Chapter 4, the limit of log max(|num x|, den x)/4^n at 2^n P. It is the
// sum of two local terms. The local term at the primes is log of the
// denominator of x(P); this needs an equation that is minimal and P of
// nonsingular reduction at every prime, which holds when every Tamagawa
// number is 1. The term at infinity is Tate's series
// log|x| + (1/4) sum of 4^(-n) log z(2^n P), after a shift of x that makes
// x >= 1 on E(R), with z = 1 - b4 t^2 - 2 b6 t^3 - b8 t^4 and t = 1/x.
func Height(c ecfp.Curve, P Point) (float64, error) {
	if P.Inf {
		return 0, ErrTorsion
	}
	b2 := float64(c.A1*c.A1 + 4*c.A2)
	b4 := float64(2*c.A4 + c.A1*c.A3)
	b6 := float64(c.A3*c.A3 + 4*c.A6)
	b8 := float64(c.A1*c.A1*c.A6 + 4*c.A2*c.A6 - c.A1*c.A3*c.A4 + c.A2*c.A3*c.A3 - c.A4*c.A4)
	// shift x = x' + r with r = e1 - 1, where e1 is the least real root of
	// 4x^3 + b2 x^2 + 2 b4 x + b6, so that x' >= 1 on E(R)
	r := leastRoot(4, b2, 2*b4, b6) - 1
	b2, b4, b6, b8 = b2+12*r, b4+r*b2+6*r*r, b6+2*r*b4+r*r*b2+4*r*r*r,
		b8+3*r*b6+3*r*r*b4+r*r*r*b2+3*r*r*r*r
	xf, _ := P.X.Float64()
	t := 1 / (xf - r)
	sum, scale := 0.0, 1.0
	for range 40 {
		w := 4*t + b2*t*t + 2*b4*t*t*t + b6*t*t*t*t
		z := 1 - b4*t*t - 2*b6*t*t*t - b8*t*t*t*t
		sum += math.Log(z) / scale
		t = w / z
		scale *= 4
	}
	inf := math.Log(xf-r) + sum/4
	return inf + height.LogAbs(P.X.Denom()), nil
}

// endregion

// leastRoot is the least real root of a x^3 + b x^2 + c x + d, a > 0, by
// bisection from below the Cauchy bound.
func leastRoot(a, b, c, d float64) float64 {
	f := func(x float64) float64 { return ((a*x+b)*x+c)*x + d }
	B := 1 + math.Max(math.Abs(b), math.Max(math.Abs(c), math.Abs(d)))/a
	lo := -B
	// step right until the sign changes, then bisect
	hi := lo
	for f(hi) < 0 {
		hi += B / 4096
	}
	lo = hi - B/4096
	for range 200 {
		m := (lo + hi) / 2
		if f(m) < 0 {
			lo = m
		} else {
			hi = m
		}
	}
	return hi
}

// region regulator
// Regulator returns the determinant of the matrix with entries
// (h(P_i + P_j) - h(P_i) - h(P_j))/2, where h is Height. The diagonal
// entries are h(P_i), so for one point the regulator is h(P).
func Regulator(c ecfp.Curve, gens []Point) (float64, error) {
	r := len(gens)
	h := make([]float64, r)
	for i, P := range gens {
		var err error
		if h[i], err = Height(c, P); err != nil {
			return 0, err
		}
	}
	m := make([][]float64, r)
	for i := range m {
		m[i] = make([]float64, r)
		m[i][i] = h[i]
		for j := range i {
			s, err := Height(c, Add(c, gens[i], gens[j]))
			if err != nil {
				return 0, err
			}
			m[i][j] = (s - h[i] - h[j]) / 2
			m[j][i] = m[i][j]
		}
	}
	return det(m), nil
}

// endregion

// det is the determinant by Gaussian elimination with partial pivoting.
func det(m [][]float64) float64 {
	n := len(m)
	d := 1.0
	for k := range n {
		p := k
		for i := k + 1; i < n; i++ {
			if math.Abs(m[i][k]) > math.Abs(m[p][k]) {
				p = i
			}
		}
		if m[p][k] == 0 {
			return 0
		}
		if p != k {
			m[p], m[k] = m[k], m[p]
			d = -d
		}
		d *= m[k][k]
		for i := k + 1; i < n; i++ {
			f := m[i][k] / m[k][k]
			for j := k; j < n; j++ {
				m[i][j] -= f * m[k][j]
			}
		}
	}
	return d
}
