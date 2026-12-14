package eigen

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/A1/det"
)

func mulVec(a Matrix, x []float64) []float64 {
	y := make([]float64, len(a))
	for i, row := range a {
		for j, v := range row {
			y[i] += v * x[j]
		}
	}
	return y
}

func dot(x, y []float64) float64 {
	s := 0.0
	for i := range x {
		s += x[i] * y[i]
	}
	return s
}

// scale divides y by the size of its entry of largest size, so that this
// entry becomes 1 or -1. It changes y and returns it.
func scale(y []float64) []float64 {
	m := 0.0
	for _, v := range y {
		m = math.Max(m, math.Abs(v))
	}
	for i := range y {
		y[i] /= m
	}
	return y
}

// Rayleigh returns the Rayleigh quotient x.Ax / x.x of a nonzero x.
func Rayleigh(a Matrix, x []float64) float64 {
	// region rayleigh
	ax := mulVec(a, x)
	return dot(x, ax) / dot(x, x)
	// endregion
}

// Power runs k steps of the power method from x. It returns the last
// vector, scaled so that its entry of largest size is 1 or -1, and the
// Rayleigh quotient of that vector as the estimate of the eigenvalue.
func Power(a Matrix, x []float64, k int) ([]float64, float64) {
	// region iterate
	x = append([]float64(nil), x...)
	for range k {
		x = scale(mulVec(a, x)) // x <- Ax, divided by its largest entry
	}
	return x, Rayleigh(a, x)
	// endregion
}

// Inverse runs k steps of inverse iteration with the shift s from x: the
// power method for the inverse of A - sI, which finds the eigenvalue of A
// nearest to s. It fails when s is an eigenvalue.
func Inverse(a Matrix, s float64, x []float64, k int) ([]float64, float64, error) {
	// region inverse
	n := len(a)
	m := make(Matrix, n) // the matrix A - sI
	for i := range a {
		m[i] = append([]float64(nil), a[i]...)
		m[i][i] -= s
	}
	for range k {
		y, err := det.Solve(m, x) // solve (A - sI) y = x
		if err != nil {
			return nil, 0, err
		}
		x = scale(y)
	}
	return x, Rayleigh(a, x), nil
	// endregion
}
