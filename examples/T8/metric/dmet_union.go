// Package metric computes with the sets A_q of T8, Chapter 11: the numbers x
// in [0, 1) with |x - a/q| < psi(q)/q for some a prime to q. It has the measure
// of unions, the overlaps of two sets, and a player for Schmidt's game.
package metric

import (
	"cmp"
	"math"
	"slices"
)

func gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

// Phi is Euler's function.
func Phi(n int) int {
	r := n
	for p := 2; p*p <= n; p++ {
		if n%p == 0 {
			r -= r / p
			for n%p == 0 {
				n /= p
			}
		}
	}
	if n > 1 {
		r -= r / n
	}
	return r
}

// region union

// UnionBounds returns a lower and an upper bound for the measure of the union
// of A_q for from <= q <= to. All ends are integers in units of 2^-52, rounded
// inwards for the lower bound and outwards for the upper bound. The intervals
// must lie in (0, 1).
func UnionBounds(from, to int, psi func(int) float64) (lo, hi float64) {
	const unit = 1 << 52
	var in, out [][2]int64
	for q := from; q <= to; q++ {
		w := psi(q) / float64(q) * unit
		less, more := int64(w*(1-1e-12)), int64(w*(1+1e-12))+1
		for a := 1; a < q; a++ {
			if gcd(a, q) == 1 {
				floor := int64(a) * unit / int64(q)
				in = append(in, [2]int64{floor + 1 - less, floor + less})
				out = append(out, [2]int64{floor - more, floor + 1 + more})
			}
		}
	}
	return float64(length(in)) / unit, float64(length(out)) / unit
}

// length returns the length of a union of intervals: sort them by their left
// ends, and add what each interval has to the right of all earlier ones.
func length(v [][2]int64) (sum int64) {
	slices.SortFunc(v, func(x, y [2]int64) int { return cmp.Compare(x[0], y[0]) })
	end := int64(math.MinInt64)
	for _, x := range v {
		sum += max(0, x[1]-max(x[0], end))
		end = max(end, x[1])
	}
	return sum
}

// endregion

// MeasureSum returns the sum of 2 psi(q) phi(q)/q for from <= q <= to.
func MeasureSum(from, to int, psi func(int) float64) float64 {
	s := 0.0
	for q := from; q <= to; q++ {
		s += 2 * psi(q) * float64(Phi(q)) / float64(q)
	}
	return s
}
