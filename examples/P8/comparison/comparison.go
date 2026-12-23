// Package comparison computes the examples of P8 Chapter 8 on Gaussian
// comparison.
//
// It estimates the Gaussian width of a finite set of points, and so of a
// polytope, from a sample with an error bar, and it computes the mean of the
// maximum of independent standard Gaussian variables by an integral.
//
// Each sampler takes a generator of Go's math/rand/v2, so that a run with a
// fixed seed prints the same numbers each time.
package comparison

import (
	"math"
	"math/rand/v2"
)

// Dot returns the inner product of x and y, which have the same length.
func Dot(x, y []float64) float64 {
	s := 0.0
	for i := range x {
		s += x[i] * y[i]
	}
	return s
}

// Dist returns the Euclidean distance of x and y.
func Dist(x, y []float64) float64 {
	s := 0.0
	for i := range x {
		s += (x[i] - y[i]) * (x[i] - y[i])
	}
	return math.Sqrt(s)
}

// Gaussian returns a standard Gaussian vector in R^n.
func Gaussian(rng *rand.Rand, n int) []float64 {
	g := make([]float64, n)
	for i := range g {
		g[i] = rng.NormFloat64()
	}
	return g
}

// Center returns the centre of the smallest box with sides parallel to the
// axes that holds all points, and the largest distance r of a point from it.
func Center(points [][]float64) (c []float64, r float64) {
	c = make([]float64, len(points[0]))
	for i := range c {
		lo, hi := points[0][i], points[0][i]
		for _, t := range points {
			lo, hi = min(lo, t[i]), max(hi, t[i])
		}
		c[i] = (lo + hi) / 2
	}
	for _, t := range points {
		r = max(r, Dist(t, c))
	}
	return c, r
}

// Support returns the largest inner product of g with a point t - c.
func Support(g []float64, points [][]float64, c []float64) float64 {
	best := math.Inf(-1)
	for _, t := range points {
		best = max(best, Dot(g, t))
	}
	return best - Dot(g, c)
}

// Width estimates the Gaussian width of a nonempty finite set of points, which
// is also the width of its convex hull. With a probability of at least
// 1 - delta the error of w is at most e.
func Width(rng *rand.Rand, points [][]float64, k int, delta float64) (w, e float64) {
	c, r := Center(points)
	for range k {
		w += Support(Gaussian(rng, len(c)), points, c)
	}
	return w / float64(k), r * math.Sqrt(2*math.Log(2/delta)/float64(k))
}

// MeanMax returns the mean of the maximum of n independent N(0, 1) variables,
// by the trapezoidal rule for the integral of the tail probabilities.
func MeanMax(n int) float64 {
	const h = 5e-3
	s := 0.5 * (1 - 2*math.Pow(0.5, float64(n)))
	for x := h; x < 12; x += h {
		up := math.Pow(0.5*math.Erfc(-x/math.Sqrt2), float64(n))
		down := math.Pow(0.5*math.Erfc(x/math.Sqrt2), float64(n))
		s += 1 - up - down
	}
	return s * h
}

// Separation returns the smallest distance of two different points of the list.
func Separation(points [][]float64) float64 {
	d := math.Inf(1)
	for i, s := range points {
		for _, t := range points[:i] {
			d = min(d, Dist(s, t))
		}
	}
	return d
}

// Bounds returns the lower bound of Sudakov for the whole list of points, with
// the exact mean for independent variables, and the upper bound for N points in
// a ball.
func Bounds(points [][]float64) (lower, upper float64) {
	n := len(points)
	_, r := Center(points)
	return Separation(points) / math.Sqrt2 * MeanMax(n), r * math.Sqrt(2*math.Log(float64(n)))
}

// Basis returns the first n points of the standard basis of R^n.
func Basis(n int) [][]float64 {
	p := make([][]float64, n)
	for i := range p {
		p[i] = make([]float64, n)
		p[i][i] = 1
	}
	return p
}

// Cross returns the 2n vertices of the unit ball of the norm l^1 on R^n.
func Cross(n int) [][]float64 {
	p := Basis(n)
	for i := range n {
		q := make([]float64, n)
		q[i] = -1
		p = append(p, q)
	}
	return p
}

// Cube returns the 2^n vertices of the cube [-1, 1]^n.
func Cube(n int) [][]float64 {
	p := make([][]float64, 1<<n)
	for k := range p {
		p[k] = make([]float64, n)
		for i := range n {
			p[k][i] = float64(2*(k>>i&1) - 1)
		}
	}
	return p
}

// Circle returns n points of the unit circle with equal angles.
func Circle(n int) [][]float64 {
	p := make([][]float64, n)
	for k := range p {
		s, c := math.Sincos(2 * math.Pi * float64(k) / float64(n))
		p[k] = []float64{c, s}
	}
	return p
}
