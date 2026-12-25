// Package lattice finds short elements of ideals and computes Minkowski's
// bound for a number field, for Chapter 5 of T2.
package lattice

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/T2/ideals"
)

// region bound

// Bound returns the constant M_K of a number field of degree n with r2 pairs
// of complex embeddings and the discriminant d.
func Bound(n, r2 int, d int64) float64 {
	m := math.Sqrt(math.Abs(float64(d)))
	for i := 1; i <= n; i++ {
		m *= float64(i) / float64(n) // together n!/n^n
	}
	for range r2 {
		m *= 4 / math.Pi
	}
	return m
}

// endregion

// MinDisc returns the lower bound for |d_K| that follows from M_K >= 1.
func MinDisc(n, r2 int) float64 {
	m := Bound(n, r2, 1)
	return 1 / (m * m)
}

// Pairing returns 2 Re(x * conj(y)) for x, y in the ring Z[w] of integers of
// an imaginary quadratic field, where w^2 = t*w - m. It is an integer, and
// Pairing(r, x, x) is 2 N(x).
func Pairing(r ideals.Ring, x, y ideals.Elem) int64 {
	m, t := r.F[0], -r.F[1]
	return 2*x[0]*y[0] + t*(x[0]*y[1]+x[1]*y[0]) + 2*m*x[1]*y[1]
}

// nearest returns an integer nearest to a/b, for b > 0.
func nearest(a, b int64) int64 {
	q := (2*a + b) / (2 * b)
	if (2*a+b)%(2*b) < 0 {
		q--
	}
	return q
}

// region short

// Short returns a reduced basis v, w of the ideal a in the ring Z[w] of an
// imaginary quadratic field. The first vector v is a shortest nonzero element
// of a, so N(v) is the smallest norm.
func Short(r ideals.Ring, a ideals.Ideal) (v, w ideals.Elem) {
	v = ideals.Elem{a[0][0], a[0][1]}
	w = ideals.Elem{a[1][0], a[1][1]}
	for {
		if Pairing(r, w, w) < Pairing(r, v, v) {
			v, w = w, v
		}
		q := nearest(Pairing(r, v, w), Pairing(r, v, v))
		if q == 0 {
			return v, w
		}
		w = ideals.Elem{w[0] - q*v[0], w[1] - q*v[1]}
	}
}

// endregion
