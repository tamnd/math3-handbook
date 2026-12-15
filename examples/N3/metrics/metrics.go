// Package metrics holds the metrics of N3 Chapters 1 and 2 as Go functions,
// and a test of the three rules of a metric on a finite list of points
// (alg:mtop-axiom-check). Later packages use Check in their tests.
package metrics

import "math"

// D1 is the taxicab distance on R^n.
func D1(x, y []float64) float64 {
	s := 0.0
	for k := range x {
		s += math.Abs(x[k] - y[k])
	}
	return s
}

// D2 is the Euclidean distance on R^n.
func D2(x, y []float64) float64 {
	s := 0.0
	for k := range x {
		s += (x[k] - y[k]) * (x[k] - y[k])
	}
	return math.Sqrt(s)
}

// DInf is the maximum distance on R^n.
func DInf(x, y []float64) float64 {
	s := 0.0
	for k := range x {
		s = max(s, math.Abs(x[k]-y[k]))
	}
	return s
}

// Discrete is the discrete metric on any set with equality.
func Discrete[P comparable](x, y P) float64 {
	if x == y {
		return 0
	}
	return 1
}

// Bounded returns the metric d/(1 + d), which has the same open sets as d.
func Bounded[P any](d func(x, y P) float64) func(x, y P) float64 {
	return func(x, y P) float64 {
		t := d(x, y)
		return t / (1 + t)
	}
}

// Violation names a rule of a metric that fails, with the points where it
// fails. For positivity and symmetry, Z is the zero value.
type Violation[P any] struct {
	Rule    string
	X, Y, Z P
}

// Check tests the three rules of a metric for d on all pairs and triples of
// points of pts, with the tolerance tol for rounding. The function same says
// when two points are equal. It returns nil when no rule fails. A nil result
// is evidence, not a proof: the rules may fail at other points.
func Check[P any](d func(x, y P) float64, pts []P, same func(x, y P) bool, tol float64) *Violation[P] {
	var zero P
	// region check
	for _, x := range pts {
		for _, y := range pts {
			dxy := d(x, y)
			if dxy < -tol || (same(x, y) && dxy > tol) || (!same(x, y) && dxy <= tol) {
				return &Violation[P]{"positivity", x, y, zero}
			}
			if math.Abs(dxy-d(y, x)) > tol {
				return &Violation[P]{"symmetry", x, y, zero}
			}
			for _, z := range pts {
				if d(x, z) > dxy+d(y, z)+tol {
					return &Violation[P]{"triangle", x, y, z}
				}
			}
		}
	}
	return nil
	// endregion
}

// Ratios returns the least and the largest value of e(x, y) / d(x, y) over the
// pairs of different points of pts. If d and e are comparable with factors a
// and b, as in a d <= e <= b d, then a <= lo and hi <= b.
func Ratios[P any](d, e func(x, y P) float64, pts []P, same func(x, y P) bool) (lo, hi float64) {
	lo, hi = math.Inf(1), 0
	for i, x := range pts {
		for _, y := range pts[i+1:] {
			if same(x, y) {
				continue
			}
			r := e(x, y) / d(x, y)
			lo, hi = min(lo, r), max(hi, r)
		}
	}
	return lo, hi
}
