// Package maxcut has the programs of Chapter 11 of C7: unit vectors for the relaxation of the largest cut by exact
// row steps, a certificate from the dual program that is checked with whole fractions, and the rounding by a random
// plane.
//
// A graph has the vertices 0, ..., n-1 and a list of edges of the package bruteforce. The cost of an edge is its
// weight here, and it is not negative.
package maxcut

import (
	"math"
	"math/rand/v2"

	"github.com/tamnd/math3-handbook/examples/C7/bruteforce"
)

// Edge is an edge with its weight in the field Cost.
type Edge = bruteforce.Edge

// Dot returns the inner product of two vectors.
func Dot(a, b []float64) float64 {
	sum := 0.0
	for i := range a {
		sum += a[i] * b[i]
	}
	return sum
}

// RandomVector returns a vector of r independent standard normal numbers.
func RandomVector(r int, rng *rand.Rand) []float64 {
	g := make([]float64, r)
	for i := range g {
		g[i] = rng.NormFloat64()
	}
	return g
}

// Value returns the sum of w(1 - v_i·v_j)/2 over the edges ij.
func Value(edges []Edge, v [][]float64) float64 {
	sum := 0.0
	for _, e := range edges {
		sum += float64(e.Cost) * (1 - Dot(v[e.U], v[e.V])) / 2
	}
	return sum
}

// Pull returns for each vertex i the sum of w v_j over the neighbors j.
func Pull(edges []Edge, v [][]float64) [][]float64 {
	s := make([][]float64, len(v))
	for i := range s {
		s[i] = make([]float64, len(v[i]))
	}
	for _, e := range edges {
		for k := range v[e.U] {
			s[e.U][k] += float64(e.Cost) * v[e.V][k]
			s[e.V][k] += float64(e.Cost) * v[e.U][k]
		}
	}
	return s
}

// Vectors starts with n random unit vectors in r dimensions and runs rounds of row steps, until one round gains less
// than tol. It returns the vectors and the values after each round.
func Vectors(n, r int, edges []Edge, tol float64, rng *rand.Rand) (v [][]float64, values []float64) {
	near := make([][]Edge, n) // the edges at i, with i in the place U
	for _, e := range edges {
		near[e.U] = append(near[e.U], e)
		near[e.V] = append(near[e.V], Edge{U: e.V, V: e.U, Cost: e.Cost})
	}
	for range n {
		g := RandomVector(r, rng)
		v = append(v, scale(g, 1/math.Sqrt(Dot(g, g))))
	}
	values = []float64{Value(edges, v)}
	for {
		// region row-steps
		for i := range v {
			s := make([]float64, r)
			for _, e := range near[i] {
				for k := range s {
					s[k] += float64(e.Cost) * v[e.V][k]
				}
			}
			if length := math.Sqrt(Dot(s, s)); length > 0 {
				v[i] = scale(s, -1/length)
			}
		}
		// endregion row-steps
		values = append(values, Value(edges, v))
		if last := len(values) - 1; values[last]-values[last-1] < tol {
			return v, values
		}
	}
}

func scale(a []float64, t float64) []float64 {
	b := make([]float64, len(a))
	for i := range a {
		b[i] = t * a[i]
	}
	return b
}

// Dimension returns the smallest r with (r+1)(r+2)/2 > n, one more than the largest rank of a corner.
func Dimension(n int) int {
	r := 1
	for (r+1)*(r+2)/2 <= n {
		r++
	}
	return r
}
