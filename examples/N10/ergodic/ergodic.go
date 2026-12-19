// Package ergodic computes time averages along orbits (N10 Chapter 11).
// Average gives the Birkhoff average of a function along an orbit with
// compensated summation (alg:erg-average). Discrepancy gives the star
// discrepancy of a finite sequence in [0, 1) by sorting (alg:erg-discrepancy),
// and Gaps the lengths of the arcs into which the points cut the circle.
// LeadingDigits counts the leading digits of the powers of 2 in exact decimal
// arithmetic, and LeadingDigitsLog counts them from the fractional parts of
// n log10 2 (alg:erg-benford).
package ergodic

import (
	"math"
	"sort"
)

// Average returns the Birkhoff averages (1/n) sum_{k<n} g(f^k(x)) for the
// n in checkpoints, which must increase. The sum is compensated: a second
// variable keeps the low-order bits that each addition loses (Neumaier).
func Average(f, g func(float64) float64, x float64, checkpoints []int) []float64 {
	// region average
	out := make([]float64, 0, len(checkpoints))
	sum, comp := 0.0, 0.0
	k := 0
	for _, n := range checkpoints {
		for ; k < n; k++ {
			v := g(x)
			t := sum + v
			if math.Abs(sum) >= math.Abs(v) {
				comp += (sum - t) + v // the bits of v lost in t
			} else {
				comp += (v - t) + sum // the bits of sum lost in t
			}
			sum = t
			x = f(x)
		}
		out = append(out, (sum+comp)/float64(n))
	}
	return out
	// endregion
}

// Frac returns the fractional part of x, in [0, 1).
func Frac(x float64) float64 {
	y := x - math.Floor(x)
	if y >= 1 {
		y = 0
	}
	return y
}

// Rotation returns the points frac(x + k alpha), k = 0, ..., n-1, each
// computed from k directly, so that errors do not accumulate.
func Rotation(alpha, x float64, n int) []float64 {
	out := make([]float64, n)
	for k := range out {
		out[k] = Frac(x + float64(k)*alpha)
	}
	return out
}

// Discrepancy returns the star discrepancy
// sup_t |#{i : x_i < t}/N - t| of the points xs in [0, 1). After sorting,
// the supremum is the largest of i/N - x_(i) and x_(i) - (i-1)/N, with x_(i)
// the i-th smallest point. The slice xs is not changed.
func Discrepancy(xs []float64) float64 {
	// region discrepancy
	s := append([]float64(nil), xs...)
	sort.Float64s(s)
	n := float64(len(s))
	d := 0.0
	for i, x := range s { // x is x_(i+1)
		d = math.Max(d, math.Max(float64(i+1)/n-x, x-float64(i)/n))
	}
	return d
	// endregion
}

// Gaps returns the lengths of the arcs into which the points xs of [0, 1)
// cut the circle, in increasing order of position.
func Gaps(xs []float64) []float64 {
	s := append([]float64(nil), xs...)
	sort.Float64s(s)
	g := make([]float64, len(s))
	for i := range s {
		if i+1 < len(s) {
			g[i] = s[i+1] - s[i]
		} else {
			g[i] = s[0] + 1 - s[i]
		}
	}
	return g
}

// DistinctLengths groups the lengths that differ by less than tol and returns
// one of each group, in increasing order.
func DistinctLengths(g []float64, tol float64) []float64 {
	s := append([]float64(nil), g...)
	sort.Float64s(s)
	var out []float64
	for _, v := range s {
		if len(out) == 0 || v-out[len(out)-1] > tol {
			out = append(out, v)
		}
	}
	return out
}

// LeadingDigits returns c with c[d] the number of n in 1, ..., N whose power
// 2^n has the leading decimal digit d. It keeps 2^n exactly in base 10^9
// limbs, least significant first, and doubles it at each step.
func LeadingDigits(N int) [10]int {
	// region benford
	var c [10]int
	limbs := []uint64{1}
	for n := 1; n <= N; n++ {
		carry := uint64(0)
		for i, v := range limbs {
			v = 2*v + carry
			limbs[i], carry = v%1e9, v/1e9
		}
		if carry > 0 {
			limbs = append(limbs, carry)
		}
		top := limbs[len(limbs)-1] // 1 <= top < 10^9
		for top >= 10 {
			top /= 10
		}
		c[top]++
	}
	return c
	// endregion
}

// LeadingDigitsLog counts the same leading digits from the fractional parts
// of n log10 2: 2^n has the leading digit d when d <= 10^frac < d + 1.
// For n = 1, 2, 3 the power 2^n is a digit itself and 10^frac lands on an
// integer, so rounding can push it just below; the factor 1 + 1e-12 lifts it
// back. TestReport checks that no other n up to N comes that close.
func LeadingDigitsLog(N int) [10]int {
	var c [10]int
	l := math.Log10(2)
	for n := 1; n <= N; n++ {
		d := int(math.Pow(10, Frac(float64(n)*l)) * (1 + 1e-12))
		c[min(d, 9)]++
	}
	return c
}

// Logistic is the logistic map x -> 4x(1-x), and Smooth is the map
// x -> 3x^2 - 2x^3 of [0, 1], with the attracting fixed points 0 and 1.
func Logistic(x float64) float64 { return 4 * x * (1 - x) }

// Smooth is the map x -> 3x^2 - 2x^3 of [0, 1].
func Smooth(x float64) float64 { return x * x * (3 - 2*x) }

// Gauss is the Gauss map x -> 1/x - floor(1/x) of (0, 1), with 0 -> 0.
func Gauss(x float64) float64 {
	if x == 0 {
		return 0
	}
	return Frac(1 / x)
}
