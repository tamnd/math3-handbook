// Package variational computes the numbers of Chapter 6 of C17: constants of
// metric regularity, distances to the solution sets of systems of two
// inequalities in the plane, and gradient steps with a projection onto sparse
// vectors.
package variational

import (
	"math"
	"sort"
)

// SquareKappa returns the largest ratio d(x, F^{-1}(y)) / |y - x^2| for
// F(x) = x^2 over a grid of n by n points of the box |x - 1| <= delta,
// |y - 1| <= delta, with 0 < delta < 1 and n >= 2. It also returns the exact
// supremum 1/((1 - delta) + sqrt(1 - delta)) of the text.
func SquareKappa(delta float64, n int) (grid, exact float64) {
	// region square
	for i := 0; i < n; i++ {
		x := 1 - delta + 2*delta*float64(i)/float64(n-1)
		for j := 0; j < n; j++ {
			y := 1 - delta + 2*delta*float64(j)/float64(n-1)
			res := math.Abs(y - x*x)
			if res == 0 {
				continue
			}
			d := math.Min(math.Abs(x-math.Sqrt(y)), math.Abs(x+math.Sqrt(y)))
			grid = math.Max(grid, d/res)
		}
	}
	exact = 1 / ((1 - delta) + math.Sqrt(1-delta))
	// endregion
	return grid, exact
}

// System is a map g from the plane to the plane. The solution set of
// g(x) <= y is the band {(a, b) : Lo(y, a) <= b <= Hi(y, a)}.
type System struct {
	G      func(x [2]float64) [2]float64
	Lo, Hi func(y [2]float64, a float64) float64
}

// Regular is the system g1 = x1^2 - x2, g2 = x1 + x2 - 2, regular at (1, 1).
var Regular = System{
	G:  func(x [2]float64) [2]float64 { return [2]float64{x[0]*x[0] - x[1], x[0] + x[1] - 2} },
	Lo: func(y [2]float64, a float64) float64 { return a*a - y[0] },
	Hi: func(y [2]float64, a float64) float64 { return 2 + y[1] - a },
}

// Cusp is the system g1 = -x2, g2 = x2 - x1^3, not regular at (0, 0).
var Cusp = System{
	G:  func(x [2]float64) [2]float64 { return [2]float64{-x[1], x[1] - x[0]*x[0]*x[0]} },
	Lo: func(y [2]float64, a float64) float64 { return -y[0] },
	Hi: func(y [2]float64, a float64) float64 { return a*a*a + y[1] },
}

// bandDist is the distance from p to the vertical segment over a, or +Inf
// when the segment is empty.
func (s System) bandDist(y [2]float64, p [2]float64, a float64) float64 {
	lo, hi := s.Lo(y, a), s.Hi(y, a)
	if lo > hi {
		return math.Inf(1)
	}
	gap := 0.0
	if p[1] < lo {
		gap = lo - p[1]
	} else if p[1] > hi {
		gap = p[1] - hi
	}
	return math.Hypot(a-p[0], gap)
}

// Dist returns the distance from p to the solution set of g(x) <= y. It scans
// a over [p1 - 1, p1 + 1] with the step 1e-3, and then near the best a with
// the step 1e-6. The result is +Inf if the scan meets no point of the set.
func (s System) Dist(y [2]float64, p [2]float64) float64 {
	best, at := math.Inf(1), p[0]
	for i := -1000; i <= 1000; i++ {
		a := p[0] + float64(i)*1e-3
		if d := s.bandDist(y, p, a); d < best {
			best, at = d, a
		}
	}
	for i := -2000; i <= 2000; i++ {
		a := at + float64(i)*1e-6
		best = math.Min(best, s.bandDist(y, p, a))
	}
	return best
}

// Residual returns d(y, F(x)) for F(x) = g(x) + R^2_+, the norm of the
// positive part of g(x) - y.
func (s System) Residual(y [2]float64, x [2]float64) float64 {
	g := s.G(x)
	return math.Hypot(math.Max(g[0]-y[0], 0), math.Max(g[1]-y[1], 0))
}

// KappaGrid returns the largest ratio d(x, S(y)) / d(y, F(x)) over a grid of
// n points per axis for x in the square of half side r around xbar and for y
// in the square of half side r around 0. Pairs with a residual below 1e-12
// are left out.
func (s System) KappaGrid(xbar [2]float64, r float64, n int) float64 {
	// region grid
	pt := func(i int) float64 { return -r + 2*r*float64(i)/float64(n-1) }
	kappa := 0.0
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			x := [2]float64{xbar[0] + pt(i), xbar[1] + pt(j)}
			for k := 0; k < n; k++ {
				for l := 0; l < n; l++ {
					y := [2]float64{pt(k), pt(l)}
					if res := s.Residual(y, x); res > 1e-12 {
						kappa = math.Max(kappa, s.Dist(y, x)/res)
					}
				}
			}
		}
	}
	// endregion
	return kappa
}

// ProjectSparse returns a point of the set of vectors with at most s nonzero
// entries that is nearest to x. It keeps the s entries of largest absolute
// value. On ties it keeps the lower index, so it picks one point of a
// projection that can have several.
func ProjectSparse(x []float64, s int) []float64 {
	idx := make([]int, len(x))
	for i := range idx {
		idx[i] = i
	}
	sort.SliceStable(idx, func(i, j int) bool { return math.Abs(x[idx[i]]) > math.Abs(x[idx[j]]) })
	p := make([]float64, len(x))
	for _, i := range idx[:s] {
		p[i] = x[i]
	}
	return p
}

// Objective returns h(x) = |Ax - b|^2 / 2 and its gradient A^T (Ax - b).
func Objective(a [][]float64, b, x []float64) (float64, []float64) {
	r := make([]float64, len(b))
	h := 0.0
	for i := range a {
		r[i] = -b[i]
		for j := range x {
			r[i] += a[i][j] * x[j]
		}
		h += r[i] * r[i] / 2
	}
	g := make([]float64, len(x))
	for i := range a {
		for j := range x {
			g[j] += a[i][j] * r[i]
		}
	}
	return h, g
}

// Lipschitz returns the largest eigenvalue of A^T A, the Lipschitz constant
// of the gradient of h, by 2000 steps of the power method.
func Lipschitz(a [][]float64) float64 {
	n := len(a[0])
	v := make([]float64, n)
	for i := range v {
		v[i] = 1
	}
	zero := make([]float64, len(a))
	lam := 0.0
	for it := 0; it < 2000; it++ {
		_, w := Objective(a, zero, v) // w = A^T A v
		norm := 0.0
		for _, c := range w {
			norm += c * c
		}
		norm = math.Sqrt(norm)
		vn := 0.0
		for _, c := range v {
			vn += c * c
		}
		lam = norm / math.Sqrt(vn)
		for i := range v {
			v[i] = w[i] / norm
		}
	}
	return lam
}

// Sparse runs the steps x_{k+1} = P(x_k - gamma grad h(x_k)) from x0, with P
// from ProjectSparse, and returns x_0, ..., x_steps.
func Sparse(a [][]float64, b []float64, s int, gamma float64, x0 []float64, steps int) [][]float64 {
	// region sparse
	xs := [][]float64{x0}
	x := x0
	for k := 0; k < steps; k++ {
		_, g := Objective(a, b, x)
		z := make([]float64, len(x))
		for j := range x {
			z[j] = x[j] - gamma*g[j]
		}
		x = ProjectSparse(z, s)
		xs = append(xs, x)
	}
	// endregion
	return xs
}

// Dist2 returns the Euclidean distance of two vectors.
func Dist2(u, v []float64) float64 {
	d := 0.0
	for i := range u {
		d += (u[i] - v[i]) * (u[i] - v[i])
	}
	return math.Sqrt(d)
}

// Length returns the sum of the distances between consecutive points.
func Length(xs [][]float64) float64 {
	l := 0.0
	for k := 1; k < len(xs); k++ {
		l += Dist2(xs[k], xs[k-1])
	}
	return l
}
