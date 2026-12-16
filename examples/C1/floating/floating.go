// Package floating holds the programs of C1, Chapter 1: Floating point
// arithmetic and rounding error. This file has the spacing of the numbers
// (Section 1.1) and three ways to add n numbers (Section 1.3).
package floating

import "math"

// U is the unit roundoff of float64, 2^-53.
const U = 0x1p-53

// Ulp returns the unit in the last place of x: the gap from |x| to the next
// larger float64. It is 2^-1074 for 0 and the subnormal numbers.
func Ulp(x float64) float64 {
	// region ulp
	x = math.Abs(x)
	if math.IsInf(x, 0) || math.IsNaN(x) {
		return math.NaN()
	}
	if x == math.MaxFloat64 { // no larger number: use the gap below
		return x - math.Nextafter(x, 0)
	}
	return math.Nextafter(x, math.Inf(1)) - x
	// endregion
}

// SumRecursive adds the terms from left to right.
func SumRecursive(x []float64) float64 {
	// region sum-recursive
	s := 0.0
	for _, xi := range x {
		s += xi // one rounding error at each step
	}
	return s
	// endregion
}

// SumPairwise adds the two halves of x and then their sums, so that each
// term goes through about log2(n) additions.
func SumPairwise(x []float64) float64 {
	// region sum-pairwise
	if len(x) <= 8 { // a short block: add from left to right
		s := 0.0
		for _, xi := range x {
			s += xi
		}
		return s
	}
	m := len(x) / 2
	return SumPairwise(x[:m]) + SumPairwise(x[m:])
	// endregion
}

// SumKahan adds the terms with Kahan's compensated summation.
func SumKahan(x []float64) float64 {
	// region sum-kahan
	s, c := 0.0, 0.0 // the sum and the correction
	for _, xi := range x {
		y := xi - c     // the term with the lost part of the last step
		t := s + y      // the new sum, rounded
		c = (t - s) - y // what the rounding added; minus the lost part
		s = t
	}
	return s
	// endregion
}
