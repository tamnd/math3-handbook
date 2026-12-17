// Package slices adds up the area under a graph by slicing the range, and
// covers the rationals of [0, 1] by short intervals, as in N6 Chapter 1
// (alg:riem-lebesgue-sum and alg:riem-rationals).
//
// LebesgueSum cuts the range of f at the levels y_0 < y_1 < ... < y_m and
// adds y_(k-1) times the length of E_k = {y_(k-1) <= f < y_k}. The lengths
// are measured on a grid: [a, b] is cut into n cells, and a cell counts for
// E_k when the value of f at its midpoint lies in [y_(k-1), y_k). So the
// result is the lower Lebesgue sum of the step function that equals f at
// the midpoints. RiemannSum is the midpoint sum on the same grid.
//
// Rationals lists the rationals of [0, 1] by denominator and numerator, and
// Cover puts an open interval of length eps 2^(-n-1) around the n-th of
// them, with total length less than eps/2.
package slices

import "fmt"

// LebesgueSum returns the lower Lebesgue sum of f on [a, b] for the levels
// ys, which must increase, with the lengths of the level sets measured on a
// grid of n cells. Every value of f at a midpoint must lie in
// [ys[0], ys[m]), where m = len(ys) - 1.
func LebesgueSum(f func(float64) float64, a, b float64, ys []float64, n int) float64 {
	m := len(ys) - 1
	// region lebesgue
	size := make([]float64, m+1) // size[k] is the length of E_k
	h := (b - a) / float64(n)
	for i := 0; i < n; i++ {
		v := f(a + (float64(i)+0.5)*h)
		size[level(ys, v)] += h
	}
	sum := 0.0
	for k := 1; k <= m; k++ {
		sum += ys[k-1] * size[k]
	}
	return sum
	// endregion
}

// level returns the k with ys[k-1] <= v < ys[k], by bisection.
func level(ys []float64, v float64) int {
	lo, hi := 0, len(ys)-1
	if v < ys[lo] || v >= ys[hi] {
		panic(fmt.Sprintf("slices: value %g outside [%g, %g)", v, ys[lo], ys[hi]))
	}
	for hi-lo > 1 { // ys[lo] <= v < ys[hi]
		mid := (lo + hi) / 2
		if v < ys[mid] {
			hi = mid
		} else {
			lo = mid
		}
	}
	return hi
}

// RiemannSum returns the midpoint Riemann sum of f on [a, b] with n cells.
func RiemannSum(f func(float64) float64, a, b float64, n int) float64 {
	h := (b - a) / float64(n)
	s := 0.0
	for i := 0; i < n; i++ {
		s += f(a + (float64(i)+0.5)*h)
	}
	return s * h
}

// Levels returns the m + 1 equally spaced levels lo, lo + (hi-lo)/m, ..., hi.
func Levels(lo, hi float64, m int) []float64 {
	ys := make([]float64, m+1)
	for k := range ys {
		ys[k] = lo + (hi-lo)*float64(k)/float64(m)
	}
	return ys
}

// Frac is the fraction P/Q in lowest terms.
type Frac struct{ P, Q int }

// Value returns P/Q as a float64.
func (r Frac) Value() float64 { return float64(r.P) / float64(r.Q) }

// Rationals returns the rationals of [0, 1] with denominator at most qmax,
// in the order r_1 = 0, r_2 = 1, then for q = 2, 3, ... the fractions p/q
// in lowest terms with 0 < p < q, by increasing p.
func Rationals(qmax int) []Frac {
	// region rationals
	rs := []Frac{{0, 1}, {1, 1}}
	for q := 2; q <= qmax; q++ {
		for p := 1; p < q; p++ {
			if gcd(p, q) == 1 {
				rs = append(rs, Frac{p, q})
			}
		}
	}
	return rs
	// endregion
}

func gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

// Interval is the open interval (Lo, Hi).
type Interval struct{ Lo, Hi float64 }

// Cover returns the open interval of length eps 2^(-n-1) centred at the
// n-th rational rs[n-1], for n = 1, ..., len(rs), and their total length.
// The lengths halve at each step, so beyond n = 50 or so they are below the
// rounding of a float64 near 1, and the computed intervals collapse.
func Cover(rs []Frac, eps float64) ([]Interval, float64) {
	out := make([]Interval, len(rs))
	total, w := 0.0, eps/2
	for i, r := range rs {
		w /= 2 // w = eps 2^(-n-1) for n = i + 1
		x := r.Value()
		out[i] = Interval{x - w/2, x + w/2}
		total += w
	}
	return out, total
}
