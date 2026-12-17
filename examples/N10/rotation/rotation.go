// Package rotation computes rotation numbers of circle homeomorphisms (N10
// Chapter 6). A homeomorphism is given by a lift F with F(x + 1) = F(x) + 1.
// Number estimates the rotation number from one orbit with an error below
// 1/n (alg:rotn-number), Arnold gives the lifts of the Arnold family, Tongue
// finds the interval of parameters on which a member of a family has a given
// rational rotation number by bisection (alg:rotn-tongue), and Gaps and
// ClosestReturns study the orbits of a rotation.
package rotation

import (
	"errors"
	"math"
	"sort"
)

// Arnold returns the lift F(x) = x + omega + K/(2 pi) sin(2 pi x) of the
// Arnold family. It is a lift of a homeomorphism for 0 <= K <= 1.
func Arnold(omega, k float64) func(float64) float64 {
	c := k / (2 * math.Pi)
	return func(x float64) float64 {
		return x + omega + c*math.Sin(2*math.Pi*x)
	}
}

// Number returns the estimate F^n(0)/n of the rotation number of the lift F
// of a circle homeomorphism, and the bound 1/n on its error. The orbit is
// kept in [0, 1), with its integer part counted apart, so that the rounding
// error does not grow with F^n(0).
func Number(f func(float64) float64, n int) (rho, bound float64) {
	// region number
	x, m := 0.0, 0.0
	for k := 0; k < n; k++ {
		y := f(x)
		j := math.Floor(y)
		m += j
		x = y - j
	}
	// Now F^n(0) = m + x, and |F^n(0) - n rho| < 1.
	return (m + x) / float64(n), 1 / float64(n)
	// endregion
}

// extremes returns the largest and the least value over [0, 1) of
// g(x) = F^q(x) - x - p, which has the period 1. It samples g on a grid of
// m points and refines the best grid point by golden section search.
func extremes(f func(float64) float64, p, q, m int) (hi, lo float64) {
	g := func(x float64) float64 {
		y := x
		for k := 0; k < q; k++ {
			y = f(y)
		}
		return y - x - float64(p)
	}
	h := 1 / float64(m)
	best := func(sgn float64) float64 {
		i0, v0 := 0, math.Inf(-1)
		for i := 0; i < m; i++ {
			if v := sgn * g(float64(i)*h); v > v0 {
				i0, v0 = i, v
			}
		}
		a, b := float64(i0)*h-h, float64(i0)*h+h
		r := (math.Sqrt(5) - 1) / 2
		for k := 0; k < 80; k++ {
			c, d := b-r*(b-a), a+r*(b-a)
			if sgn*g(c) > sgn*g(d) {
				b = d
			} else {
				a = c
			}
		}
		return math.Max(v0, sgn*g((a+b)/2)) * sgn
	}
	return best(1), best(-1)
}

// ErrK reports a parameter K outside [0, 1], where the Arnold map is not a
// homeomorphism.
var ErrK = errors.New("rotation: K must lie in [0, 1]")

// Tongue returns the interval [lo, hi] of the numbers omega for which the
// Arnold map with the parameters omega and K has the rotation number p/q,
// to within tol. The map has rho >= p/q exactly when F^q(x) >= x + p for
// some x, and rho <= p/q exactly when F^q(x) <= x + p for some x. Both
// conditions are monotone in omega, and bisection finds where they start
// and stop to hold.
func Tongue(p, q int, k, tol float64) (lo, hi float64, err error) {
	if k < 0 || k > 1 {
		return 0, 0, ErrK
	}
	// region tongue
	c := k / (2 * math.Pi)
	r := float64(p) / float64(q)
	bisect := func(useMax bool) float64 {
		// |F(x) - x - omega| <= c, so the end lies in [r - c, r + c].
		a, b := r-c-tol, r+c+tol
		for b-a > tol {
			w := (a + b) / 2
			hi, lo := extremes(Arnold(w, k), p, q, 64*q)
			v := lo
			if useMax {
				v = hi
			}
			if v >= 0 {
				b = w
			} else {
				a = w
			}
		}
		return (a + b) / 2
	}
	return bisect(true), bisect(false), nil
	// endregion
}

// frac returns the distance from x to the nearest integer.
func frac(x float64) float64 {
	return math.Abs(x - math.Round(x))
}

// Gaps returns the distinct lengths of the arcs into which the points
// 0, alpha, ..., (n-1) alpha modulo 1 cut the circle, in increasing order.
// Lengths that differ by less than 1e-9 count as equal.
func Gaps(alpha float64, n int) []float64 {
	pts := make([]float64, n)
	for j := range pts {
		v := float64(j) * alpha
		pts[j] = v - math.Floor(v)
	}
	sort.Float64s(pts)
	var lens []float64
	for j := range pts {
		next := 1.0
		if j+1 < n {
			next = pts[j+1]
		}
		lens = append(lens, next-pts[j])
	}
	sort.Float64s(lens)
	var out []float64
	for _, l := range lens {
		if len(out) == 0 || l-out[len(out)-1] > 1e-9 {
			out = append(out, l)
		}
	}
	return out
}

// ClosestReturns returns the numbers q <= n at which the orbit of 0 under
// the rotation by alpha comes closer to 0 than at any earlier step q' with
// 1 <= q' < q.
func ClosestReturns(alpha float64, n int) []int {
	var out []int
	best := math.Inf(1)
	for q := 1; q <= n; q++ {
		if d := frac(float64(q) * alpha); d < best {
			best = d
			out = append(out, q)
		}
	}
	return out
}
