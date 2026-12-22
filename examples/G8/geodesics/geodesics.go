// Package geodesics solves the geodesic equation of a Riemannian metric that is given in coordinates, and finds a
// geodesic between two points by shooting (Section 3.9 of G8). The Christoffel symbols come from the package
// connection of Chapter 2.
package geodesics

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/G8/connection"
)

// Metric gives the matrix g_ij at a point, on dual numbers.
type Metric = connection.Metric

// region flow

// acceleration returns the second derivative of the coordinates of a geodesic: a^k = -G^k_ij v^i v^j.
func acceleration(g Metric, x, v []float64) []float64 {
	a := make([]float64, len(x))
	for k, Gk := range connection.Christoffel(g, x) {
		for i := range Gk {
			for j := range Gk[i] {
				a[k] -= Gk[i][j] * v[i] * v[j]
			}
		}
	}
	return a
}

// Flow follows the geodesic with the point x and the velocity v at the time 0. It returns the point and the
// velocity at the time t, by n steps of order 4.
func Flow(g Metric, x, v []float64, t float64, n int) ([]float64, []float64) {
	h := t / float64(n)
	for range n {
		a1 := acceleration(g, x, v)
		v2 := plus(v, h/2, a1)
		a2 := acceleration(g, plus(x, h/2, v), v2)
		v3 := plus(v, h/2, a2)
		a3 := acceleration(g, plus(x, h/2, v2), v3)
		v4 := plus(v, h, a3)
		a4 := acceleration(g, plus(x, h, v3), v4)
		x = plus(x, h/6, plus(plus(v, 2, v2), 1, plus(v4, 2, v3)))
		v = plus(v, h/6, plus(plus(a1, 2, a2), 1, plus(a4, 2, a3)))
	}
	return x, v
}

// endregion

// plus returns v + s w.
func plus(v []float64, s float64, w []float64) []float64 {
	u := make([]float64, len(v))
	for i := range v {
		u[i] = v[i] + s*w[i]
	}
	return u
}

// Speed returns the length of the vector v at the point x.
func Speed(g Metric, x, v []float64) float64 { return math.Sqrt(connection.Inner(g, x, v, v)) }

// region shooting

// Shoot looks for a vector v at p with exp_p(v) = q, by Newton steps that start from the vector v. A step is halved
// until it brings the end point closer to q. Shoot stops when the distance |exp_p(v) - q| in the coordinates is at
// most tol. It returns the last vector and these distances, one for each step.
func Shoot(g Metric, p, q, v []float64, n, steps int, tol float64) ([]float64, []float64) {
	miss := func(v []float64) []float64 { y, _ := Flow(g, p, v, 1, n); return plus(q, -1, y) }
	m := miss(v)
	misses := []float64{norm(m)}
	for len(misses) <= steps && norm(m) > tol {
		w, s := solve(derivative(miss, v), m), 1.0
		next := miss(plus(v, s, w))
		for !(norm(next) < norm(m)) {
			if s /= 2; s < 0.05 {
				return v, misses
			}
			next = miss(plus(v, s, w))
		}
		v, m = plus(v, s, w), next
		misses = append(misses, norm(m))
	}
	return v, misses
}

// endregion

// derivative returns the rows D[j], where -D[j] is the derivative of f at v in the direction e_j, by symmetric
// differences with the step eps. The error is of the order eps^2.
func derivative(f func([]float64) []float64, v []float64) [][]float64 {
	const eps = 1e-5
	D := make([][]float64, len(v))
	for j := range v {
		e := make([]float64, len(v))
		e[j] = eps
		d := plus(f(plus(v, -1, e)), -1, f(plus(v, 1, e)))
		D[j] = plus(make([]float64, len(d)), 1/(2*eps), d)
	}
	return D
}

// norm returns the Euclidean length of the row v.
func norm(v []float64) float64 {
	s := 0.0
	for _, c := range v {
		s += c * c
	}
	return math.Sqrt(s)
}

// solve returns the w with sum_j w_j D[j] = b, by elimination with exchange of rows.
func solve(D [][]float64, b []float64) []float64 {
	n := len(b)
	a := make([][]float64, n) // the rows of the system: a[i][j] = D[j][i]
	for i := range a {
		a[i] = make([]float64, n+1)
		for j := range n {
			a[i][j] = D[j][i]
		}
		a[i][n] = b[i]
	}
	for p := range n {
		m := p
		for i := p; i < n; i++ {
			if math.Abs(a[i][p]) > math.Abs(a[m][p]) {
				m = i
			}
		}
		a[p], a[m] = a[m], a[p]
		for i := range n {
			if i == p {
				continue
			}
			f := a[i][p] / a[p][p]
			for j := p; j <= n; j++ {
				a[i][j] -= f * a[p][j]
			}
		}
	}
	w := make([]float64, n)
	for i := range w {
		w[i] = a[i][n] / a[i][i]
	}
	return w
}

// Shortest shoots from p to the points of qs in m directions each, and returns the vector of the shortest geodesic
// that it finds with its length. The points of qs are different coordinates of one point of a surface. The search is
// coarse: it follows each geodesic with 12 steps and stops at a distance of 1e-4 from the point. Then n steps make the
// best vector exact. The length is +Inf if no start leads to a point of qs.
func Shortest(g Metric, p []float64, qs [][]float64, m, n int) ([]float64, float64) {
	var best, end []float64
	length := math.Inf(1)
	for _, q := range qs {
		r := norm(plus(q, -1, p))
		for i := range m {
			s, c := math.Sincos(2 * math.Pi * float64(i) / float64(m))
			v, misses := Shoot(g, p, q, []float64{r * c, r * s}, 12, 8, 1e-4)
			if misses[len(misses)-1] < 1e-3 && Speed(g, p, v) < length {
				best, end, length = v, q, Speed(g, p, v)
			}
		}
	}
	if best == nil {
		return nil, length
	}
	best, misses := Shoot(g, p, end, best, n, 12, 1e-11)
	if misses[len(misses)-1] > 1e-9 {
		return nil, math.Inf(1)
	}
	return best, Speed(g, p, best)
}

// Revolution returns the metric dr^2 + f(r)^2 dtheta^2.
func Revolution(f func(connection.Dual) connection.Dual) Metric {
	return connection.Diagonal(
		func([]connection.Dual) connection.Dual { return connection.Const(1) },
		func(x []connection.Dual) connection.Dual { return f(x[0]).Mul(f(x[0])) })
}

// Torus is the metric of the torus of revolution in R^3 with the radii 2 and 1: f(r) = 2 + cos r.
var Torus = Revolution(func(r connection.Dual) connection.Dual { return r.Cos().Add(connection.Const(2)) })
