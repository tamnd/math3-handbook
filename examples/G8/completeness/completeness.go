// Package completeness shortens closed curves on a Riemannian manifold (Section 6.9 of G8). A loop lives on the
// quotient of a coordinate domain by a map T, for example on a torus or on a cylinder, and the program keeps its
// points in the coordinate domain. It finds geodesics between neighbours with the package geodesics of Chapter 3.
package completeness

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/G8/connection"
	"github.com/tamnd/math3-handbook/examples/G8/geodesics"
)

// Metric gives the matrix g_ij at a point, on dual numbers.
type Metric = connection.Metric

// Deck is an isometry T of the coordinate domain, with its inverse.
type Deck struct{ Do, Undo func(x []float64) []float64 }

// Shift returns the translation by the vector w.
func Shift(w ...float64) Deck {
	add := func(s float64) func([]float64) []float64 {
		return func(x []float64) []float64 {
			y := make([]float64, len(x))
			for i := range x {
				y[i] = x[i] + s*w[i]
			}
			return y
		}
	}
	return Deck{add(1), add(-1)}
}

// Scaling returns the map x -> s x.
func Scaling(s float64) Deck {
	by := func(s float64) func([]float64) []float64 {
		return func(x []float64) []float64 {
			y := make([]float64, len(x))
			for i := range x {
				y[i] = s * x[i]
			}
			return y
		}
	}
	return Deck{by(s), by(1 / s)}
}

// between returns the vector v at p with exp_p(v) = q. The points must be so close that this geodesic is the shortest
// one. For a vector v at p let G(v) be the matrix with the entries G^k_ij(p) v^i. Up to terms of order 2 in v the
// derivative of exp_p at v is 1 - G(v), with the inverse 1 + G(v). So the steps v -> v + (1 + G(v)) (q - exp_p(v))
// converge fast for close points. If they do not converge, the Newton steps of geodesics.Shoot follow. The flow has n steps, and tol is the error of the end point.
func between(g Metric, p, q []float64, n int, tol float64) []float64 {
	G := connection.Christoffel(g, p)
	d := minus(q, p)
	v := step(G, d, d, 0.5) // exp_p(v) = q up to terms of order 3 in d
	for i := range v {
		v[i] -= d[i]
	}
	for range 15 {
		y, _ := geodesics.Flow(g, p, v, 1, n)
		m := minus(q, y)
		if size(m) <= tol {
			return v
		}
		v = step(G, v, m, 1)
	}
	v, misses := geodesics.Shoot(g, p, q, d, n, 20, tol) // slower, for points that are not so close
	if misses[len(misses)-1] > tol {
		panic("completeness: no geodesic found between two neighbours")
	}
	return v
}

// step returns v + m + s G(v) m.
func step(G [][][]float64, v, m []float64, s float64) []float64 {
	w := make([]float64, len(v))
	for k := range w {
		w[k] = v[k] + m[k]
		for i := range v {
			for j := range m {
				w[k] += s * G[k][i][j] * v[i] * m[j]
			}
		}
	}
	return w
}

// minus returns q - p.
func minus(q, p []float64) []float64 {
	d := make([]float64, len(p))
	for i := range d {
		d[i] = q[i] - p[i]
	}
	return d
}

// size returns the sum of the absolute values of the entries of m.
func size(m []float64) float64 {
	s := 0.0
	for _, c := range m {
		s += math.Abs(c)
	}
	return s
}

// region shorten

// neighbours returns the points before and after loop[i]. The point after the last one is T(loop[0]).
func neighbours(T Deck, loop [][]float64, i int) (p, q []float64) {
	if n := len(loop); i > 0 {
		p = loop[i-1]
	} else {
		p = T.Undo(loop[n-1])
	}
	if i < len(loop)-1 {
		return p, loop[i+1]
	}
	return p, T.Do(loop[0])
}

// Sweep moves each point of the loop in turn to the middle of the geodesic between its two neighbours.
func Sweep(g Metric, T Deck, loop [][]float64, steps int) {
	for i := range loop {
		p, q := neighbours(T, loop, i)
		loop[i], _ = geodesics.Flow(g, p, between(g, p, q, steps, 1e-7), 0.5, steps)
	}
}

// Length returns the sum of the lengths of the geodesics from each point of the loop to the next one.
func Length(g Metric, T Deck, loop [][]float64, steps int) float64 {
	s := 0.0
	for i, p := range loop {
		_, q := neighbours(T, loop, i)
		s += geodesics.Speed(g, p, between(g, p, q, steps, 1e-10))
	}
	return s
}

// Shorten sweeps in rounds of ten until one round makes the loop shorter by less than tol. It returns the length and
// the number of sweeps, at most most.
func Shorten(g Metric, T Deck, loop [][]float64, steps, most int, tol float64) (float64, int) {
	last, k := Length(g, T, loop, steps), 0
	for k < most {
		for range 10 {
			Sweep(g, T, loop, steps)
		}
		k += 10
		next := Length(g, T, loop, steps)
		if last-next < tol {
			return next, k
		}
		last = next
	}
	return last, k
}

// endregion

// Line returns n points of the straight loop from x to T(x) in the coordinates.
func Line(T Deck, x []float64, n int) [][]float64 {
	y := T.Do(x)
	loop := make([][]float64, n)
	for i := range loop {
		loop[i] = make([]float64, len(x))
		for j := range x {
			loop[i][j] = x[j] + float64(i)/float64(n)*(y[j]-x[j])
		}
	}
	return loop
}

// region classes

// Shortest looks for a shortest loop of the class (a, b) on the torus R^2/Z^2 with the metric g. It shortens m straight
// loops with n points for ten sweeps, keeps the shortest result, and shortens this one until it does not change.
func Shortest(g Metric, a, b float64, m, n int) ([][]float64, float64) {
	T := Shift(a, b)
	var best [][]float64
	length := math.Inf(1)
	for i := range m {
		s := (float64(i) + 0.25) / float64(m) / (a*a + b*b)
		loop := Line(T, []float64{-b * s, a * s}, n)
		if l, _ := Shorten(g, T, loop, 3, 10, 1e-4); l < length {
			best, length = loop, l
		}
	}
	length, _ = Shorten(g, T, best, 4, 100, 1e-8)
	return best, length
}

// endregion

// Flat is the metric dx^2 + dy^2.
var Flat = connection.Diagonal(one, one)

func one([]connection.Dual) connection.Dual { return connection.Const(1) }

// Bump returns the metric that R^2/Z^2 gets as the graph of the function H sin^2(pi x) sin^2(pi y), a bump of the
// height H over the point (1/2, 1/2): the matrix is the identity plus the product of the gradient with itself.
func Bump(H float64) Metric {
	return func(x []connection.Dual) [][]connection.Dual {
		s, t := x[0].Scale(math.Pi).Sin(), x[1].Scale(math.Pi).Sin()
		u := x[0].Scale(2 * math.Pi).Sin().Mul(t.Mul(t)).Scale(math.Pi * H)
		v := x[1].Scale(2 * math.Pi).Sin().Mul(s.Mul(s)).Scale(math.Pi * H)
		return [][]connection.Dual{
			{u.Mul(u).Add(connection.Const(1)), u.Mul(v)},
			{u.Mul(v), v.Mul(v).Add(connection.Const(1))},
		}
	}
}

// Horn is the metric dr^2 + e^(-2r) dtheta^2.
var Horn = geodesics.Revolution(func(r connection.Dual) connection.Dual { return r.Scale(-1).Exp() })
