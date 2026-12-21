package complete

import "math"

// RPCA solves principal component pursuit, minimize ||L||_* + lam ||S||_1 subject to L + S = X, by the
// alternating direction method of multipliers with the fixed step mu = n p / (4 ||X||_1). Each step thresholds
// the singular values for L, thresholds the entries for S and moves the multiplier W. It stops when
// ||X - L - S||_F <= tol ||X||_F, or after maxit steps, and returns L, S and the number of steps.
func RPCA(X [][]float64, lam, tol float64, maxit int) ([][]float64, [][]float64, int) {
	n, p := len(X), len(X[0])
	l1, norm := 0.0, 0.0
	for _, row := range X {
		for _, x := range row {
			l1 += math.Abs(x)
			norm += x * x
		}
	}
	norm = math.Sqrt(norm)
	mu := float64(n*p) / (4 * l1)
	S, W := Zeros(n, p), Zeros(n, p)
	var L [][]float64
	it := 0
	for it = 1; it <= maxit; it++ {
		A := Zeros(n, p)
		for i := range A {
			for j := range A[i] {
				A[i][j] = X[i][j] - S[i][j] + W[i][j]/mu
			}
		}
		L, _, _ = SVT(A, 1/mu)
		r := 0.0
		for i := range S {
			for j := range S[i] {
				t := X[i][j] - L[i][j] + W[i][j]/mu
				S[i][j] = math.Copysign(math.Max(math.Abs(t)-lam/mu, 0), t)
				R := X[i][j] - L[i][j] - S[i][j]
				W[i][j] += mu * R
				r += R * R
			}
		}
		if math.Sqrt(r) <= tol*norm {
			break
		}
	}
	return L, S, min(it, maxit)
}
