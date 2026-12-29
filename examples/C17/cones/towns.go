package cones

import "math"

// TownsResult holds the solution of the problem of the three towns.
type TownsResult struct {
	Point    [2]float64    // the point x with the least sum of distances
	Primal   float64       // the sum of the three distances at x
	Units    [3][2]float64 // the dual vectors v_i, of length 1 and sum 0
	Dual     float64       // the dual value v_1.a_1 + v_2.a_2 + v_3.a_3
	Exact    float64       // (25 + 12 sqrt 3)^(1/2)
	Distance [3]float64    // the three distances |a_i - x|
}

// Towns are the towns (0, 0), (4, 0) and (0, 3).
var Towns = [3][2]float64{{0, 0}, {4, 0}, {0, 3}}

// SolveTowns finds the point by the iteration of Weiszfeld, from the mean of
// the towns, and the dual vectors v_i = (a_i - x)/|a_i - x|.
func SolveTowns() TownsResult {
	var r TownsResult
	// region towns
	x := [2]float64{4.0 / 3, 1}
	for it := 0; it < 200; it++ { // x <- sum(a_i/d_i) / sum(1/d_i)
		var num [2]float64
		den := 0.0
		for _, a := range Towns {
			d := math.Hypot(a[0]-x[0], a[1]-x[1])
			num[0] += a[0] / d
			num[1] += a[1] / d
			den += 1 / d
		}
		x = [2]float64{num[0] / den, num[1] / den}
	}
	for i, a := range Towns {
		d := math.Hypot(a[0]-x[0], a[1]-x[1])
		r.Distance[i] = d
		r.Primal += d
		r.Units[i] = [2]float64{(a[0] - x[0]) / d, (a[1] - x[1]) / d}
		r.Dual += r.Units[i][0]*a[0] + r.Units[i][1]*a[1]
	}
	// endregion
	r.Point = x
	r.Exact = math.Sqrt(25 + 12*math.Sqrt(3))
	return r
}

// ExactPoint returns the point ((162 - 16 sqrt 3)/193, (384 - 138 sqrt 3)/193)
// and the exact dual vectors of the text.
func ExactPoint() ([2]float64, [3][2]float64) {
	r3 := math.Sqrt(3)
	s := math.Sqrt(25 + 12*r3)
	p := [2]float64{(162 - 16*r3) / 193, (384 - 138*r3) / 193}
	v := [3][2]float64{
		{(-2 - 1.5*r3) / s, (-1.5 - 2*r3) / s},
		{(4 + 1.5*r3) / s, -1.5 / s},
		{-2 / s, (3 + 2*r3) / s},
	}
	return p, v
}
