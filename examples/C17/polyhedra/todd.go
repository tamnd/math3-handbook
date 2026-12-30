package polyhedra

import "math"

// ToddBound returns (n - d)^(log2 d), with the value 0 for n = d.
func ToddBound(d, n int) float64 {
	if n == d {
		return 0
	}
	return math.Pow(float64(n-d), math.Log2(float64(d)))
}

// floorBound is the largest integer at most ToddBound(d, n). A diameter is
// an integer, so the induction may use this integer in place of the bound.
// The small shift guards against rounding below an exact integer value such
// as 4^(log2 3) = 9.
func floorBound(d, n int) float64 {
	return math.Floor(ToddBound(d, n) + 1e-9)
}

// region todd
// ToddStep returns the right side of the recursion
// Delta(d-1, n-1) + 2 Delta(d, floor(n/2)) + 2, with each Delta replaced by
// the integer part of the bound that the induction gives for it. For d = 3
// the first term is the exact bound n - 3 of dimension 2.
func ToddStep(d, n int) float64 {
	first := floorBound(d-1, n-1)
	if d == 3 {
		first = float64(n - 3)
	}
	return first + 2*floorBound(d, n/2) + 2
}

// SpecialCases lists the pairs (d, n) with n >= 2d that the proof of the
// diameter theorem checks by computation: d = 3 with 6 <= n <= 12, and
// 4 <= d <= 7 with n - d <= 7.
func SpecialCases() [][2]int {
	var out [][2]int
	for n := 6; n <= 12; n++ {
		out = append(out, [2]int{3, n})
	}
	for d := 4; d <= 7; d++ {
		for n := 2 * d; n-d <= 7; n++ {
			out = append(out, [2]int{d, n})
		}
	}
	return out
}

// endregion
