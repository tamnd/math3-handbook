// Package moser follows the fields of Moser's method, computes with the
// Fubini-Study form in the affine chart, and counts the closed invariant
// forms of the Kodaira-Thurston manifold.
package moser

import (
	"math"
	"math/bits"
	"math/cmplx"
)

// Func is a smooth function on the plane.
type Func func(x, y float64) float64

// region flow
// Map returns the image of (x, y) under Moser's flow at the time 1,
// computed with n steps of the classical Runge-Kutta method.
func Map(f, a, b Func, x, y float64, n int) (float64, float64) {
	field := func(t, x, y float64) (float64, float64) {
		m := f(x, y) + t*(1-f(x, y))
		return -a(x, y) / m, -b(x, y) / m
	}
	h := 1 / float64(n)
	for k := 0; k < n; k++ {
		t := float64(k) * h
		u1, v1 := field(t, x, y)
		u2, v2 := field(t+h/2, x+h/2*u1, y+h/2*v1)
		u3, v3 := field(t+h/2, x+h/2*u2, y+h/2*v2)
		u4, v4 := field(t+h, x+h*u3, y+h*v3)
		x += h / 6 * (u1 + 2*u2 + 2*u3 + u4)
		y += h / 6 * (v1 + 2*v2 + 2*v3 + v4)
	}
	return x, y
}

// endregion

// Det returns the determinant of the derivative of g at (x, y), with
// differences of the fourth order and the step h.
func Det(g func(x, y float64) (float64, float64), x, y, h float64) float64 {
	d := func(dx, dy float64) (float64, float64) {
		a1, b1 := g(x+dx, y+dy)
		a2, b2 := g(x-dx, y-dy)
		a3, b3 := g(x+2*dx, y+2*dy)
		a4, b4 := g(x-2*dx, y-2*dy)
		return (8*(a1-a2) - (a3 - a4)) / (12 * h), (8*(b1-b2) - (b3 - b4)) / (12 * h)
	}
	ux, vx := d(h, 0)
	uy, vy := d(0, h)
	return ux*vy - uy*vx
}

// Wave is the density 1 + sin(2 pi x) sin(2 pi y) / 2 on the unit square.
func Wave(x, y float64) float64 {
	return 1 + math.Sin(2*math.Pi*x)*math.Sin(2*math.Pi*y)/2
}

// WaveA and WaveB give the primitive a dy - b dx of (1 - Wave) dx dy. Both
// are 0 on the whole boundary of the square.
func WaveA(x, y float64) float64 {
	return -(1 - math.Cos(2*math.Pi*x)) * math.Sin(2*math.Pi*y) / (8 * math.Pi)
}

// WaveB is the second part of the primitive.
func WaveB(x, y float64) float64 { return WaveA(y, x) }

// Kepler solves x + t sin(2 pi x)/(4 pi) = v for 0 <= t <= 1 by Newton's
// method. This is the flow of the path 1 + (t/2) cos(2 pi x) on the torus.
func Kepler(t, v float64) float64 {
	x := v
	for i := 0; i < 60; i++ {
		x -= (x + t*math.Sin(2*math.Pi*x)/(4*math.Pi) - v) / (1 + t*math.Cos(2*math.Pi*x)/2)
	}
	return x
}

// FubiniStudy returns the value of the Fubini-Study form at the point w of
// the affine chart on the tangent vectors u and v.
func FubiniStudy(w, u, v []complex128) float64 {
	var n, uv, uw, wv complex128
	n = 1
	for k := range w {
		n += w[k] * cmplx.Conj(w[k])
		uv += cmplx.Conj(u[k]) * v[k]
		uw += cmplx.Conj(u[k]) * w[k]
		wv += cmplx.Conj(w[k]) * v[k]
	}
	return imag(uv/n - uw*wv/(n*n))
}

// Ball is the map of the unit ball to the affine chart.
func Ball(z []complex128) []complex128 {
	s := 1.0
	for _, c := range z {
		s -= real(c)*real(c) + imag(c)*imag(c)
	}
	w := make([]complex128, len(z))
	for k, c := range z {
		w[k] = c / complex(math.Sqrt(s), 0)
	}
	return w
}

// Gamma is the element of the group of the Kodaira-Thurston manifold with
// the numbers a, b, c, d.
type Gamma [4]int

// Mul returns the map g after h.
func (g Gamma) Mul(h Gamma) Gamma {
	return Gamma{g[0] + h[0], g[1] + h[1], g[2] + h[2] + g[0]*h[1], g[3] + h[3]}
}

// Inv returns the inverse of g.
func (g Gamma) Inv() Gamma {
	return Gamma{-g[0], -g[1], -g[2] + g[0]*g[1], -g[3]}
}

// Apply returns the image of a point (x, y, z, t).
func (g Gamma) Apply(p [4]float64) [4]float64 {
	a := float64(g[0])
	return [4]float64{p[0] + a, p[1] + float64(g[1]), p[2] + a*p[1] + float64(g[2]), p[3] + float64(g[3])}
}

// AbelianRank returns the rank of the quotient of the group by its
// commutators: 4 minus the rank of the commutators of the generators.
func AbelianRank() int {
	var rows [][]float64
	for i := 0; i < 4; i++ {
		for j := 0; j < i; j++ {
			var g, h Gamma
			g[i], h[j] = 1, 1
			c := g.Mul(h).Mul(g.Inv()).Mul(h.Inv())
			rows = append(rows, []float64{float64(c[0]), float64(c[1]), float64(c[2]), float64(c[3])})
		}
	}
	return 4 - rank(rows)
}

// wedge returns the sign and the product of two products of the forms e_1,
// ..., e_4, which are sets of bits.
func wedge(p, q int) (float64, int) {
	if p&q != 0 {
		return 0, 0
	}
	s := 0
	for r := p >> 1; r != 0; r >>= 1 {
		s += bits.OnesCount(uint(r & q))
	}
	return 1 - 2*float64(s%2), p | q
}

// D is the exterior derivative on the invariant forms, with the rule
// de_4 = -e_2 e_3. A form is a vector with 16 entries, one for each set.
func D(w [16]float64) (d [16]float64) {
	for p, c := range w {
		if c == 0 || p&8 == 0 {
			continue
		}
		q := p &^ 8 // the form is q e_4, and d(q e_4) = (-1)^{|q|} q de_4
		s, r := wedge(q, 6)
		d[r] -= c * s * float64(1-2*(bits.OnesCount(uint(q))%2))
	}
	return d
}

// InvariantBetti returns the dimensions of the closed invariant forms
// modulo the derivatives of invariant forms, in the degrees 0 to 4.
func InvariantBetti() (b [5]int) {
	var r [6]int
	var dim [5]int
	for k := 0; k <= 4; k++ {
		var rows [][]float64
		for p := 0; p < 16; p++ {
			if bits.OnesCount(uint(p)) == k {
				var w [16]float64
				w[p] = 1
				d := D(w)
				rows = append(rows, d[:])
				dim[k]++
			}
		}
		r[k+1] = rank(rows)
	}
	for k := range b {
		b[k] = dim[k] - r[k+1] - r[k]
	}
	return b
}

func rank(m [][]float64) int {
	r := 0
	for c := 0; len(m) > 0 && c < len(m[0]); c++ {
		p := r
		for p < len(m) && math.Abs(m[p][c]) < 1e-9 {
			p++
		}
		if p == len(m) {
			continue
		}
		m[r], m[p] = m[p], m[r]
		for i := r + 1; i < len(m); i++ {
			t := m[i][c] / m[r][c]
			for j := range m[i] {
				m[i][j] -= t * m[r][j]
			}
		}
		r++
	}
	return r
}
