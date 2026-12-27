// Package bestapprox computes best uniform approximations by polynomials with the exchange method, and the rational
// approximation of Newman for |x|. It belongs to Chapter 12 of N23.
package bestapprox

import (
	"math"
	"sort"
)

// Approx is a polynomial p of degree at most len(X)-2. It is given by its values Y at the increasing points X.
// The error f - p has the values Level, -Level, Level, ... at the points of X, and its largest absolute value is Max.
type Approx struct {
	X, W, Y    []float64
	Level, Max float64
	At         float64 // a point where |f - p| is Max
}

// Weights returns numbers w[i] with sum of w[i]*p(x[i]) = 0 for each polynomial p of degree at most len(x)-2.
// The signs of w alternate, w[0] is positive, and the sum of the absolute values is 1.
func Weights(x []float64) []float64 {
	w := make([]float64, len(x))
	scale := 4 / (x[len(x)-1] - x[0])
	sum := 0.0
	for i := range x {
		w[i] = 1
		if len(x)%2 == 0 {
			w[i] = -1
		}
		for j := range x {
			if j != i {
				w[i] /= scale * (x[i] - x[j])
			}
		}
		sum += math.Abs(w[i])
	}
	for i := range w {
		w[i] /= sum
	}
	return w
}

// Leveled returns the polynomial p of degree at most len(x)-2 for which the error f - p is h, -h, h, ... at the
// points x. The fields Max and At are not set.
func Leveled(f func(float64) float64, x []float64) Approx {
	p := Approx{X: x, W: Weights(x), Y: make([]float64, len(x))}
	// region leveled
	for i := range x {
		p.Y[i] = f(x[i])
		p.Level += p.W[i] * p.Y[i]
	}
	for i := range x {
		if i%2 == 0 {
			p.Y[i] -= p.Level
		} else {
			p.Y[i] += p.Level
		}
	}
	// endregion
	return p
}

// Eval returns p(t) by the barycentric formula.
func (p Approx) Eval(t float64) float64 {
	// region eval
	num, den := 0.0, 0.0
	for i, x := range p.X {
		if t == x {
			return p.Y[i]
		}
		c := p.W[i] / (t - x)
		num += c * p.Y[i]
		den += c
	}
	return num / den
	// endregion
}

// Exchange puts the point t into x and takes one point out. The error has the sign of level at x[0] and alternate
// signs at the other points, and positive is the sign of the error at t. The signs alternate at the new points too.
func Exchange(x []float64, level, t float64, positive bool) {
	// region exchange
	n := len(x) - 1
	same := func(i int) bool { // does the error have the same sign at x[i] and at t?
		return (i%2 == 0) == (positive == (level >= 0))
	}
	j := sort.SearchFloat64s(x, t) // x[j-1] < t <= x[j]
	switch {
	case j == 0 && !same(0):
		copy(x[1:], x[:n]) // the last point goes
		x[0] = t
	case j == n+1 && !same(n):
		copy(x[:n], x[1:]) // the first point goes
		x[n] = t
	case j <= n && same(j):
		x[j] = t
	default:
		x[j-1] = t
	}
	// endregion
}

// Best runs the exchange method on [a, b] from the points x until Max <= (1+tol)*|Level|, for at most steps
// exchanges. It returns the polynomials of all steps. The search for the largest error uses the points of grid.
func Best(f func(float64) float64, x, grid []float64, tol float64, steps int) []Approx {
	var all []Approx
	x = append([]float64(nil), x...)
	for {
		p := Leveled(f, append([]float64(nil), x...))
		p.At, p.Max = largest(func(t float64) float64 { return math.Abs(f(t) - p.Eval(t)) }, grid)
		all = append(all, p)
		if p.Max <= (1+tol)*math.Abs(p.Level) || len(all) > steps {
			return all
		}
		Exchange(x, p.Level, p.At, f(p.At) > p.Eval(p.At))
	}
}

// largest finds the largest value of e. It looks at each local maximum of e on the increasing points of grid, and
// then for a larger value between the two neighbors of that point.
func largest(e func(float64) float64, grid []float64) (at, max float64) {
	n := len(grid)
	v := make([]float64, n)
	for i, t := range grid {
		v[i] = e(t)
	}
	for i, t := range grid {
		if i > 0 && v[i-1] > v[i] || i < n-1 && v[i+1] > v[i] {
			continue
		}
		if v[i] > max {
			at, max = t, v[i]
		}
		if i == 0 || i == n-1 {
			continue
		}
		l, r := grid[i-1], grid[i+1]
		for r-l > 1e-9*(1+math.Abs(l)) {
			s, t := l+(r-l)/3, r-(r-l)/3
			if e(s) > e(t) {
				r = t
			} else {
				l = s
			}
		}
		if w := e((l + r) / 2); w > max {
			at, max = (l+r)/2, w
		}
	}
	return at, max
}

// Extreme returns the n+1 points of [a, b] where the Chebyshev polynomial of degree n for this interval is 1 or -1,
// in increasing order.
func Extreme(a, b float64, n int) []float64 {
	x := make([]float64, n+1)
	for i := range x {
		x[i] = (a+b)/2 + (b-a)/2*math.Sin(math.Pi*float64(2*i-n)/float64(2*n))
	}
	x[0], x[n] = a, b
	return x
}
