package roots

import "math"

// NewtonSystem runs Newton's method for F(x) = 0 in R^n with the Jacobian
// matrix J, from x0, until the step has the max norm at most tol, for at
// most maxit steps. It returns x0, x1, ...
func NewtonSystem(F func([]float64) []float64, J func([]float64) [][]float64,
	x0 []float64, tol float64, maxit int) [][]float64 {
	xs := [][]float64{x0}
	for n := 0; n < maxit; n++ {
		// region newton-system
		x := xs[n]
		fx := F(x)
		for i := range fx {
			fx[i] = -fx[i]
		}
		s := Solve(J(x), fx) // J(x) s = -F(x)
		xn := make([]float64, len(x))
		size := 0.0
		for i := range x {
			xn[i] = x[i] + s[i]
			size = math.Max(size, math.Abs(s[i]))
		}
		xs = append(xs, xn)
		if size <= tol {
			break
		}
		// endregion
	}
	return xs
}

// Solve solves A x = b by Gaussian elimination with partial pivoting. It
// changes A and b.
func Solve(A [][]float64, b []float64) []float64 {
	n := len(b)
	for k := 0; k < n; k++ {
		p := k
		for i := k + 1; i < n; i++ {
			if math.Abs(A[i][k]) > math.Abs(A[p][k]) {
				p = i
			}
		}
		A[k], A[p] = A[p], A[k]
		b[k], b[p] = b[p], b[k]
		for i := k + 1; i < n; i++ {
			l := A[i][k] / A[k][k]
			for j := k; j < n; j++ {
				A[i][j] -= float64(l * A[k][j])
			}
			b[i] -= float64(l * b[k])
		}
	}
	x := make([]float64, n)
	for i := n - 1; i >= 0; i-- {
		s := b[i]
		for j := i + 1; j < n; j++ {
			s -= float64(A[i][j] * x[j])
		}
		x[i] = s / A[i][i]
	}
	return x
}
