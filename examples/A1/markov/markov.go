// Package markov has the Markov chains and the PageRank of A1, Chapter 9:
// Markov chains, graphs and differential equations, Sections 9.1 and 9.2.
package markov

import "math"

// Matrix is a dense matrix of float64, stored by rows.
type Matrix [][]float64

// IsStochastic reports whether p is a square matrix with entries at least 0
// whose columns each add up to 1, up to tol.
func IsStochastic(p Matrix, tol float64) bool {
	n := len(p)
	for j := range n {
		s := 0.0
		for i := range n {
			if len(p[i]) != n || p[i][j] < 0 {
				return false
			}
			s += p[i][j]
		}
		if math.Abs(s-1) > tol {
			return false
		}
	}
	return true
}

// Step returns the next state P x.
func Step(p Matrix, x []float64) []float64 {
	y := make([]float64, len(p))
	for i, row := range p {
		for j, v := range row {
			y[i] += v * x[j]
		}
	}
	return y
}

// Distance returns the sum of the sizes of the entries of x - y.
func Distance(x, y []float64) float64 {
	d := 0.0
	for i := range x {
		d += math.Abs(x[i] - y[i])
	}
	return d
}

// Iterate runs the chain x_{k+1} = P x_k from x until two states differ by
// at most tol in the distance of Distance, or until max steps. It returns
// the last state and the number of steps.
func Iterate(p Matrix, x []float64, tol float64, max int) ([]float64, int) {
	// region iterate
	for k := 1; k <= max; k++ {
		y := Step(p, x) // the state of the next step
		if Distance(x, y) <= tol {
			return y, k
		}
		x = y
	}
	return x, max
	// endregion
}
