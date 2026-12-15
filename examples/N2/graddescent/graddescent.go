// Package graddescent minimizes a function of several variables by gradient
// descent, with a fixed step or with the backtracking rule of Armijo, as in
// N2 Chapter 7 (alg:gradient-descent).
package graddescent

import "math"

// Func is a function from R^n to R.
type Func func(x []float64) float64

// Grad is the gradient of a Func.
type Grad func(x []float64) []float64

// dot returns the dot product of u and v.
func dot(u, v []float64) float64 {
	s := 0.0
	for i := range u {
		s += u[i] * v[i]
	}
	return s
}

// step returns the point x - t g.
func step(x, g []float64, t float64) []float64 {
	y := make([]float64, len(x))
	for i := range x {
		y[i] = x[i] - t*g[i]
	}
	return y
}

// Fixed runs n steps of gradient descent with the fixed step t from x0, and
// returns the path x0, x1, ..., xn.
func Fixed(grad Grad, x0 []float64, t float64, n int) [][]float64 {
	// region fixed
	x := append([]float64(nil), x0...)
	path := [][]float64{x}
	for k := 0; k < n; k++ {
		x = step(x, grad(x), t) // x <- x - t grad f(x)
		path = append(path, x)
	}
	return path
	// endregion
}

// Backtracking runs gradient descent from x0. At each point x with gradient g
// it starts with the step t0 and halves the step t until
// f(x - t g) <= f(x) - c t |g|^2. It stops when |g| <= tol or after maxIter
// steps, and returns the path.
func Backtracking(f Func, grad Grad, x0 []float64, t0, c, tol float64, maxIter int) [][]float64 {
	// region backtracking
	x := append([]float64(nil), x0...)
	path := [][]float64{x}
	for k := 0; k < maxIter; k++ {
		g := grad(x)
		gg := dot(g, g)
		if math.Sqrt(gg) <= tol {
			break // the gradient is small: stop
		}
		fx, t := f(x), t0
		y := step(x, g, t)
		for f(y) > fx-c*t*gg {
			t /= 2 // not enough decrease: halve the step
			y = step(x, g, t)
		}
		x = y
		path = append(path, x)
	}
	return path
	// endregion
}

// Rosenbrock is the function 100 (y - x^2)^2 + (1 - x)^2 of Rosenbrock (1960),
// with its minimum 0 at (1, 1).
func Rosenbrock(p []float64) float64 {
	x, y := p[0], p[1]
	return 100*(y-x*x)*(y-x*x) + (1-x)*(1-x)
}

// RosenbrockGrad is the gradient of Rosenbrock.
func RosenbrockGrad(p []float64) []float64 {
	x, y := p[0], p[1]
	return []float64{-400*x*(y-x*x) - 2*(1-x), 200 * (y - x*x)}
}
