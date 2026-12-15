// Package picard solves the initial value problem y' = f(t, y), y(a) = y0,
// by Picard iteration on a grid, as in N3 Chapter 8 (alg:cmap-picard). Each
// step integrates the last iterate by the trapezoidal rule. The iteration
// stops by the a posteriori bound of the contraction principle, in the
// weighted max norm with the weight exp(-K(t - a)) and K = 2L.
package picard

import (
	"errors"
	"math"
)

// Field is the right side f(t, y) of the equation. It returns a new slice.
type Field func(t float64, y []float64) []float64

// Result holds the grid, the last iterate on it and the error bound.
type Result struct {
	T     []float64   // the grid points t_0, ..., t_m
	Y     [][]float64 // the values of the last iterate at the grid points
	Iters int         // the number of Picard steps
	K     float64     // the exponent of the weight
	Q     float64     // the contraction constant of one step
	Bound float64     // bound on the weighted distance to the fixed point
}

// ErrStep reports a grid too coarse for a contraction.
var ErrStep = errors.New("picard: the step is too large for a contraction")

// ErrIter reports that the bound did not reach the tolerance.
var ErrIter = errors.New("picard: no convergence within maxIter steps")

// Solve runs the Picard iteration for y' = f(t, y), y(a) = y0 on [a, b],
// where lip > 0 is a Lipschitz constant of f in y for the max norm on R^n.
// The grid has m cells. The iteration stops when the a posteriori bound
// q/(1 - q) times the weighted size of the last step is at most tol.
func Solve(f Field, lip, a, b float64, y0 []float64, m int, tol float64, maxIter int) (Result, error) {
	h := (b - a) / float64(m)
	k := 2 * lip
	q := lip * h / 2 / math.Tanh(lip*h)
	if q >= 1 {
		return Result{}, ErrStep
	}
	t := make([]float64, m+1)
	y := make([][]float64, m+1)
	for i := range t {
		t[i] = a + float64(i)*h
		y[i] = append([]float64(nil), y0...)
	}
	t[m] = b
	r := Result{T: t, K: k, Q: q}
	for r.Iters < maxIter {
		// region step
		z := make([][]float64, m+1)
		z[0] = append([]float64(nil), y0...)
		prev := f(t[0], y[0])
		delta := 0.0
		for i := 1; i <= m; i++ {
			cur := f(t[i], y[i])
			z[i] = make([]float64, len(y0))
			for c := range y0 {
				z[i][c] = z[i-1][c] + h/2*(prev[c]+cur[c])
				w := math.Exp(-k * (t[i] - a))
				delta = math.Max(delta, w*math.Abs(z[i][c]-y[i][c]))
			}
			prev = cur
		}
		y = z
		// endregion
		r.Iters++
		r.Bound = q / (1 - q) * delta
		if r.Bound <= tol {
			r.Y = y
			return r, nil
		}
	}
	r.Y = y
	return r, ErrIter
}
