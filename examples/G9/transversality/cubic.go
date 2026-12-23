package transversality

import (
	"math"
	"math/rand/v2"
)

// RealRoots counts the real roots of y^3 + a y + b by signs. The function is
// monotone between its critical points, so it is enough to look at the
// values there. The second result is false if a value is too near 0.
func RealRoots(a, b float64) (int, bool) {
	if a >= 0 {
		return 1, true
	}
	// The critical points are -r and r with 3 r^2 = -a.
	r := math.Sqrt(-a / 3)
	high := b - 2*a*r/3 // value at -r
	low := b + 2*a*r/3  // value at r
	const tol = 1e-12
	if math.Abs(high) < tol || math.Abs(low) < tol {
		return 0, false
	}
	if high > 0 && low < 0 {
		return 3, true
	}
	return 1, true
}

// ShareOfThree takes n random pairs (a, b) in the square with |a|, |b| <= c.
// It returns the share of the cubics with three real roots, and the number
// of the pairs for which 4a^3 + 27b^2 < 0 says something else.
func ShareOfThree(n int, c float64, seed uint64) (share float64, wrong int) {
	rng := rand.New(rand.NewPCG(seed, 1))
	three := 0
	for i := 0; i < n; i++ {
		a, b := c*(2*rng.Float64()-1), c*(2*rng.Float64()-1)
		roots, ok := RealRoots(a, b)
		if !ok {
			continue
		}
		if roots == 3 {
			three++
		}
		if (roots == 3) != (4*a*a*a+27*b*b < 0) {
			wrong++
		}
	}
	return float64(three) / float64(n), wrong
}
