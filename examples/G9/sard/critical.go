package sard

import (
	"math"
	"math/rand/v2"
	"slices"
)

// Term is the function A cos(Kx + Ly + Phase) on the torus.
type Term struct{ A, K, L, Phase float64 }

// Trig is a trigonometric polynomial, a sum of terms.
type Trig []Term

// Height is the height (2 + cos y) cos x of the torus with the radii 2 and 1.
var Height = Trig{{2, 1, 0, 0}, {0.5, 1, 1, 0}, {0.5, 1, -1, 0}}

// Jet returns the value, the gradient and the second derivatives fxx, fxy, fyy.
func (f Trig) Jet(x, y float64) (v, fx, fy, fxx, fxy, fyy float64) {
	for _, t := range f {
		s, c := math.Sincos(t.K*x + t.L*y + t.Phase)
		s, c = t.A*s, t.A*c
		v += c
		fx, fy = fx-t.K*s, fy-t.L*s
		fxx, fxy, fyy = fxx-t.K*t.K*c, fxy-t.K*t.L*c, fyy-t.L*t.L*c
	}
	return
}

// Critical is a critical point with its value and the determinant of the second derivatives.
type Critical struct{ X, Y, Value, Det, Trace float64 }

// region critical

// CriticalPoints runs Newton's method for df = 0 from s*s starts and returns the different limits.
func CriticalPoints(f Trig, s int) []Critical {
	var found []Critical
	for i := range s * s {
		x, y := 2*math.Pi*float64(i/s)/float64(s), 2*math.Pi*float64(i%s)/float64(s)
		for range 50 {
			v, fx, fy, a, b, c := f.Jet(x, y)
			det := a*c - b*b
			if math.Hypot(fx, fy) < 1e-11 {
				p := Critical{x, y, v, det, a + c}
				if !slices.ContainsFunc(found, func(q Critical) bool { return near(p, q) }) {
					found = append(found, p)
				}
				break
			}
			if det == 0 {
				break
			}
			x, y = x-(c*fx-b*fy)/det, y-(a*fy-b*fx)/det
		}
	}
	slices.SortFunc(found, func(p, q Critical) int { return cmpFloat(p.Value, q.Value) })
	return found
}

// endregion

// near reports whether two points of the torus are equal up to rounding.
func near(p, q Critical) bool {
	return math.Hypot(math.Sin((p.X-q.X)/2), math.Sin((p.Y-q.Y)/2)) < 1e-6
}

func cmpFloat(a, b float64) int {
	switch {
	case a < b:
		return -1
	case a > b:
		return 1
	}
	return 0
}

// EulerSum returns the number of extreme points minus the number of saddles. It is 0 for a complete list on the torus.
func EulerSum(points []Critical) int {
	sum := 0
	for _, p := range points {
		if p.Det > 0 {
			sum++
		} else {
			sum--
		}
	}
	return sum
}

// region blind

// Blind returns the number of grid points that may be near a critical point, and the length of the set of the values
// that the grid cannot tell from critical values.
func Blind(f Trig, s int) (marked int, length float64) {
	bound := 0.0 // of the norm of the second derivative
	for _, t := range f {
		bound += math.Abs(t.A) * (t.K*t.K + t.L*t.L)
	}
	h := math.Sqrt2 * math.Pi / float64(s) // each point of the torus has a grid point within h
	var low []float64
	for i := range s * s {
		v, fx, fy, _, _, _ := f.Jet(2*math.Pi*float64(i/s)/float64(s), 2*math.Pi*float64(i%s)/float64(s))
		if math.Hypot(fx, fy) <= bound*h {
			low = append(low, v-bound*h*h/2)
		}
	}
	slices.Sort(low)
	end := math.Inf(-1)
	for _, a := range low {
		length += a + bound*h*h - max(a, end)
		end = a + bound*h*h
	}
	return len(low), length
}

// endregion

// Random returns a random trigonometric polynomial of degree d: the sum of a cos + b sin over the frequencies (k, l)
// with 0 < |k| + |l| <= d, one from each pair of opposite ones, with normal coefficients.
func Random(d int, r *rand.Rand) Trig {
	var f Trig
	for k := 0; k <= d; k++ {
		for l := -d; l <= d; l++ {
			if k+max(l, -l) > d || k == 0 && l <= 0 {
				continue
			}
			f = append(f, Term{r.NormFloat64(), float64(k), float64(l), 0},
				Term{r.NormFloat64(), float64(k), float64(l), -math.Pi / 2})
		}
	}
	return f
}
