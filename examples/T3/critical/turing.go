package critical

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/T3/zeta"
)

// TestPoints returns numbers T0 < x_1 < ... < T1, with one of them between each two neighbors of the list of
// heights in this interval. Both ends belong to the result.
func TestPoints(T0, T1 float64, heights []float64) []float64 {
	x := []float64{T0}
	last := math.Inf(1)
	for _, g := range heights {
		if g <= T0 || g >= T1 {
			continue
		}
		if last < g {
			x = append(x, (last+g)/2)
		}
		last = g
	}
	return append(x, T1)
}

// Alternate returns true if the bounds for the errors prove that Z has opposite signs at each two neighbors of the
// list. Then every interval between two neighbors contains a zero.
func Alternate(x []float64) bool {
	// region alternate
	last := 0
	for _, t := range x {
		sign := zeta.SignZ(t, int(t)+20, 4)
		if sign == 0 || sign == last {
			return false
		}
		last = sign
	}
	return true
	// endregion
}

// UpperCount returns a number that is at least N(x_0), for a list 14 <= x_0 < ... < x_m with Alternate(x) = true.
func UpperCount(x []float64) float64 {
	// region turing
	a, b := x[0], x[len(x)-1]
	smooth := func(t float64) float64 { return 1 + zeta.Theta(t)/math.Pi }
	area := 2 + math.Log(b)/5 + simpson(smooth, a, b, 200)
	for _, u := range x[1:] {
		area -= b - u
	}
	return area / (b - a)
	// endregion
}

// ArgumentIntegrals returns the least and the largest value of the integral of S(t) from 14 to the heights in the list. The
// integral has its local minima at these heights and its local maxima at the zeros of S between them.
func ArgumentIntegrals(heights []float64) (low, high float64) {
	F, a := 0.0, 14.0
	for k, g := range heights {
		c := float64(k)
		s := func(t float64) float64 { return c - 1 - zeta.Theta(t)/math.Pi }
		if s(a) > 0 && s(g) < 0 {
			m := zeta.SignChange(s, a, g)
			high = math.Max(high, F+simpson(s, a, m, 20))
		}
		F += simpson(s, a, g, 20)
		low, high = math.Min(low, F), math.Max(high, F)
		a = g
	}
	return low, high
}
