// Package subdifferential computes the examples of C17 Chapter 3 in finite
// dimension.
//
// A finite set of pairs (x_i, y_i) in R^d x R^d is cyclically monotone when
// every cycle i_0 -> i_1 -> ... -> i_n -> i_0 has a sum of the weights
// w(i, j) = <x_j - x_i, y_i> that is at most 0. Rockafellar's construction
// then gives a convex function f with y_i in the subdifferential of f at x_i:
// f(x) is the largest value of phi_j + <x - x_j, y_j>, where phi_j is the
// longest path from pair 0 to pair j in the complete graph with the weights w.
//
// Potential finds phi by the Bellman-Ford method for longest paths. If a
// further round still makes a path longer, a cycle has a positive sum, and
// Potential returns that cycle.
//
// Opening gives the numbers of the opening example on l^2, and DualityLp
// gives the duality mapping of l^p in finite dimension.
package subdifferential

import "math"

// Pair is one point x of R^d with one vector y of R^d.
type Pair struct {
	X, Y []float64
}

func dot(a, b []float64) float64 {
	s := 0.0
	for i := range a {
		s += a[i] * b[i]
	}
	return s
}

func sub(a, b []float64) []float64 {
	c := make([]float64, len(a))
	for i := range a {
		c[i] = a[i] - b[i]
	}
	return c
}

// Weight returns w(i, j) = <x_j - x_i, y_i>.
func Weight(p []Pair, i, j int) float64 {
	return dot(sub(p[j].X, p[i].X), p[i].Y)
}

// CycleSum returns the sum of the weights along the cycle c[0] -> c[1] ->
// ... -> c[len(c)-1] -> c[0].
func CycleSum(p []Pair, c []int) float64 {
	s := 0.0
	for k := range c {
		s += Weight(p, c[k], c[(k+1)%len(c)])
	}
	return s
}

// Potential returns the longest path values phi from pair 0 and ok = true
// when no cycle has a sum above tol. Otherwise it returns a cycle with a
// positive sum and ok = false.
func Potential(p []Pair, tol float64) (phi []float64, cycle []int, ok bool) {
	// region potential
	n := len(p)
	phi = make([]float64, n)
	pred := make([]int, n)
	for j := range phi {
		phi[j] = math.Inf(-1)
		pred[j] = -1
	}
	phi[0] = 0
	relax := func() int { // one round; it returns a node that improved, or -1
		last := -1
		for i := 0; i < n; i++ {
			for j := 0; j < n; j++ {
				if i == j || math.IsInf(phi[i], -1) {
					continue
				}
				if v := phi[i] + Weight(p, i, j); v > phi[j]+tol {
					phi[j], pred[j], last = v, i, j
				}
			}
		}
		return last
	}
	for r := 1; r < n; r++ {
		relax()
	}
	j := relax()
	if j < 0 {
		return phi, nil, true
	}
	// A path that still improves after n - 1 rounds runs through a cycle.
	// Walk back n steps to stand on it, then follow it once.
	for k := 0; k < n; k++ {
		j = pred[j]
	}
	cycle = []int{j}
	for i := pred[j]; i != j; i = pred[i] {
		cycle = append(cycle, i)
	}
	for a, b := 0, len(cycle)-1; a < b; a, b = a+1, b-1 { // forward order
		cycle[a], cycle[b] = cycle[b], cycle[a]
	}
	return nil, cycle, false
	// endregion
}

// Eval returns f(x), the largest value of phi_j + <x - x_j, y_j>, and the
// index j of a piece that attains it.
func Eval(p []Pair, phi []float64, x []float64) (float64, int) {
	best, arg := math.Inf(-1), -1
	for j := range p {
		if v := phi[j] + dot(sub(x, p[j].X), p[j].Y); v > best {
			best, arg = v, j
		}
	}
	return best, arg
}
