// Package newtonrn solves a system of n equations in n unknowns by Newton's
// method, as in N2 Chapter 8 (alg:newton-rn). Each step solves a linear
// system with the LU factorization of A1 (alg:lu).
package newtonrn

import (
	"errors"
	"math"

	"github.com/tamnd/math3-handbook/examples/A1/lu"
)

// Map is a map from R^n to R^n.
type Map func(x []float64) []float64

// Jacobian returns the Jacobian matrix of a Map at x, by rows.
type Jacobian func(x []float64) [][]float64

// ErrNoConvergence reports that the steps did not become small.
var ErrNoConvergence = errors.New("newtonrn: no convergence")

// norm returns the Euclidean norm of v.
func norm(v []float64) float64 {
	s := 0.0
	for _, c := range v {
		s += c * c
	}
	return math.Sqrt(s)
}

// Solve runs Newton's method for F(x) = 0 from x0. It stops when a step has
// norm at most tol, and returns the iterates x0, x1, ..., the last of which
// is the answer. It returns lu.ErrZeroPivot when a Jacobian matrix is
// singular, and ErrNoConvergence after maxIter steps.
func Solve(f Map, jac Jacobian, x0 []float64, tol float64, maxIter int) ([][]float64, error) {
	// region newton
	x := append([]float64(nil), x0...)
	path := [][]float64{x}
	for k := 0; k < maxIter; k++ {
		fx := f(x)
		for i := range fx {
			fx[i] = -fx[i]
		}
		perm, l, u, err := lu.FactorPivot(jac(x))
		if err != nil {
			return path, err // the Jacobian matrix is singular
		}
		s, err := lu.SolvePivot(perm, l, u, fx) // solve DF(x) s = -F(x)
		if err != nil {
			return path, err
		}
		next := make([]float64, len(x))
		for i := range x {
			next[i] = x[i] + s[i]
		}
		x = next
		path = append(path, x)
		if norm(s) <= tol {
			return path, nil
		}
	}
	return path, ErrNoConvergence
	// endregion
}

// CircleHyperbola is the system x^2 + y^2 = 4, xy = 1 of the chapter.
func CircleHyperbola(v []float64) []float64 {
	x, y := v[0], v[1]
	return []float64{x*x + y*y - 4, x*y - 1}
}

// CircleHyperbolaJac is the Jacobian matrix of CircleHyperbola.
func CircleHyperbolaJac(v []float64) [][]float64 {
	x, y := v[0], v[1]
	return [][]float64{{2 * x, 2 * y}, {y, x}}
}
