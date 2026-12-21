package kernel

import (
	"errors"
	"math"
)

// Ridge returns the coefficients alpha = (K + lam I)^(-1) (y - m) of kernel ridge regression, where m is the mean
// of y, and m. The fitted function is f(x) = m + sum_i alpha_i k(x_i, x).
func Ridge(K [][]float64, y []float64, lam float64) ([]float64, float64, error) {
	n := len(y)
	// region krn-ridge
	m := 0.0
	for _, v := range y {
		m += v / float64(n)
	}
	A := make([][]float64, n) // A = K + lam I, then its Cholesky factor L with A = L L^T
	for i := range A {
		A[i] = append([]float64(nil), K[i]...)
		A[i][i] += lam
	}
	for j := 0; j < n; j++ {
		for k := 0; k < j; k++ {
			A[j][j] -= A[j][k] * A[j][k]
		}
		if A[j][j] <= 0 {
			return nil, 0, errors.New("kernel: K + lam I is not positive definite")
		}
		A[j][j] = math.Sqrt(A[j][j])
		for i := j + 1; i < n; i++ {
			for k := 0; k < j; k++ {
				A[i][j] -= A[i][k] * A[j][k]
			}
			A[i][j] /= A[j][j]
		}
	}
	alpha := make([]float64, n) // solve L z = y - m, then L^T alpha = z
	for i := 0; i < n; i++ {
		s := y[i] - m
		for k := 0; k < i; k++ {
			s -= A[i][k] * alpha[k]
		}
		alpha[i] = s / A[i][i]
	}
	for i := n - 1; i >= 0; i-- {
		s := alpha[i]
		for k := i + 1; k < n; k++ {
			s -= A[k][i] * alpha[k]
		}
		alpha[i] = s / A[i][i]
	}
	// endregion
	return alpha, m, nil
}

// Predict returns m + sum_i alpha_i K[t][i] for each row t of the cross kernel matrix K.
func Predict(K [][]float64, alpha []float64, m float64) []float64 {
	f := make([]float64, len(K))
	for t, row := range K {
		f[t] = m
		for i, a := range alpha {
			f[t] += a * row[i]
		}
	}
	return f
}
