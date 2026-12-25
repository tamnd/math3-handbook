// Package scattering computes the transmission and reflection coefficients
// t(k) and r(k) of a potential on the line by transfer matrices, and fits a
// peak of |t|^2 by a Breit-Wigner curve. It goes with Chapter 12 of volume
// N12, Spectral Theory.
//
// The potential is a sum of constant pieces V on [A, B) and point
// interactions alpha delta at X, and it vanishes outside them. The solution
// that is exp(ikx) to the right of everything is carried to the left as the
// pair (u, u'): across a piece by the exact solution for the constant V,
// across a point by the jump u'(X-) = u'(X+) - alpha u(X). On the left it is
// A exp(ikx) + B exp(-ikx), and then t = 1/A and r = B/A.
package scattering

import (
	"errors"
	"math"
	"math/cmplx"
	"sort"
)

// ErrInput reports invalid input.
var ErrInput = errors.New("scattering: bad input")

// Piece is the constant potential V on the interval [A, B).
type Piece struct{ A, B, V float64 }

// Point is the point interaction Alpha delta at X.
type Point struct{ X, Alpha float64 }

// sinc returns sin(z)/z, with the value 1 at 0.
func sinc(z complex128) complex128 {
	if cmplx.Abs(z) < 1e-8 {
		return 1 - z*z/6
	}
	return cmplx.Sin(z) / z
}

// Coefficients returns t(k) and r(k) for k > 0. The pieces must not overlap.
func Coefficients(k float64, pieces []Piece, points []Point) (t, r complex128, err error) {
	if !(k > 0) || math.IsInf(k, 0) {
		return 0, 0, ErrInput
	}
	var nodes []float64
	for _, p := range pieces {
		if !(p.A < p.B) || math.IsNaN(p.V) || math.IsInf(p.A, 0) || math.IsInf(p.B, 0) {
			return 0, 0, ErrInput
		}
		nodes = append(nodes, p.A, p.B)
	}
	for _, q := range points {
		if math.IsNaN(q.X) || math.IsInf(q.X, 0) || math.IsNaN(q.Alpha) {
			return 0, 0, ErrInput
		}
		nodes = append(nodes, q.X)
	}
	if len(nodes) == 0 {
		return 1, 0, nil
	}
	ps := append([]Piece(nil), pieces...)
	sort.Slice(ps, func(i, j int) bool { return ps[i].A < ps[j].A })
	for i := 1; i < len(ps); i++ {
		if ps[i].A < ps[i-1].B {
			return 0, 0, ErrInput
		}
	}
	sort.Float64s(nodes)
	alpha := map[float64]float64{}
	for _, q := range points {
		alpha[q.X] += q.Alpha
	}
	// value returns the potential on the interval with midpoint m.
	value := func(m float64) float64 {
		i := sort.Search(len(ps), func(i int) bool { return ps[i].B > m })
		if i < len(ps) && ps[i].A <= m {
			return ps[i].V
		}
		return 0
	}
	ik := complex(0, k)
	n := len(nodes)
	xr := nodes[n-1]
	u := cmplx.Exp(ik * complex(xr, 0))
	du := ik * u
	// region transfer
	for j := n - 1; j >= 0; j-- {
		x := nodes[j]
		if j < n-1 && nodes[j+1] > x {
			h := nodes[j+1] - x
			kap := cmplx.Sqrt(complex(k*k-value(x+h/2), 0))
			c := cmplx.Cos(kap * complex(h, 0))
			s := sinc(kap * complex(h, 0))
			hs := complex(h, 0) * s // sin(kap h)/kap
			u, du = c*u-hs*du, kap*kap*hs*u+c*du
		}
		if a, ok := alpha[x]; ok && (j == 0 || nodes[j-1] < x) {
			du -= complex(a, 0) * u
		}
	}
	xl := complex(nodes[0], 0)
	A := cmplx.Exp(-ik*xl) * (ik*u + du) / (2 * ik)
	B := cmplx.Exp(ik*xl) * (ik*u - du) / (2 * ik)
	// endregion
	return 1 / A, B / A, nil
}

// Delta returns the exact t(k) and r(k) of the point interaction alpha delta.
func Delta(k, alpha float64) (t, r complex128) {
	d := complex(-alpha, 2*k)
	return complex(0, 2*k) / d, complex(alpha, 0) / d
}

// Sample returns n pieces of equal length on [a, b) with the values of f
// at their midpoints.
func Sample(f func(float64) float64, a, b float64, n int) ([]Piece, error) {
	if n < 1 || !(a < b) {
		return nil, ErrInput
	}
	h := (b - a) / float64(n)
	ps := make([]Piece, n)
	for i := range ps {
		x0 := a + float64(i)*h
		x1 := a + float64(i+1)*h
		if i == n-1 {
			x1 = b
		}
		ps[i] = Piece{x0, x1, f(x0 + h/2)}
	}
	return ps, nil
}

// BreitWigner fits a peak of the samples T = |t|^2 at the energies E, which
// must increase. It takes the highest sample and the samples around it above
// half its height, fits 1/T by a parabola c0 + c1 s + c2 s^2 in s = E - E_max
// by least squares, and returns the resonance energy Er, the width Gamma at
// half height and the height P of the curve P (Gamma/2)^2 / ((E - Er)^2 +
// (Gamma/2)^2).
func BreitWigner(E, T []float64) (Er, Gamma, P float64, err error) {
	if len(E) != len(T) || len(E) < 3 {
		return 0, 0, 0, ErrInput
	}
	for i := range E {
		if !(T[i] > 0) || (i > 0 && !(E[i] > E[i-1])) {
			return 0, 0, 0, ErrInput
		}
	}
	// region fit
	m := 0
	for i := range T {
		if T[i] > T[m] {
			m = i
		}
	}
	lo, hi := m, m
	for lo > 0 && T[lo] > T[m]/2 {
		lo--
	}
	for hi < len(T)-1 && T[hi] > T[m]/2 {
		hi++
	}
	if T[lo] > T[m]/2 || T[hi] > T[m]/2 || hi-lo < 2 {
		return 0, 0, 0, ErrInput
	}
	var g [3][4]float64
	for i := lo; i <= hi; i++ {
		s := E[i] - E[m]
		phi := [3]float64{1, s, s * s}
		for a := 0; a < 3; a++ {
			for b := 0; b < 3; b++ {
				g[a][b] += phi[a] * phi[b]
			}
			g[a][3] += phi[a] / T[i]
		}
	}
	c, ok := solve3(g)
	if !ok || !(c[2] > 0) {
		return 0, 0, 0, ErrInput
	}
	Er = E[m] - c[1]/(2*c[2])
	low := c[0] - c[1]*c[1]/(4*c[2])
	if !(low > 0) {
		return 0, 0, 0, ErrInput
	}
	// endregion
	return Er, 2 * math.Sqrt(low/c[2]), 1 / low, nil
}

// solve3 solves a 3 by 3 system, given with its right side as the fourth
// column, by Gaussian elimination with partial pivoting.
func solve3(g [3][4]float64) ([3]float64, bool) {
	var x [3]float64
	for col := 0; col < 3; col++ {
		p := col
		for i := col + 1; i < 3; i++ {
			if math.Abs(g[i][col]) > math.Abs(g[p][col]) {
				p = i
			}
		}
		if g[p][col] == 0 {
			return x, false
		}
		g[col], g[p] = g[p], g[col]
		for i := col + 1; i < 3; i++ {
			f := g[i][col] / g[col][col]
			for j := col; j < 4; j++ {
				g[i][j] -= f * g[col][j]
			}
		}
	}
	for i := 2; i >= 0; i-- {
		s := g[i][3]
		for j := i + 1; j < 3; j++ {
			s -= g[i][j] * x[j]
		}
		x[i] = s / g[i][i]
	}
	return x, true
}
