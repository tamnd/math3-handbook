// Package describe has the programs of Chapter 1 of C5: the mean, the centred data and the sample covariance of a
// data matrix, standardized data and the sample correlation matrix, the eigenvalues and eigenvectors of a symmetric
// matrix by the cyclic Jacobi method with the shares of variance and the first principal direction, the Mahalanobis
// distance and whitening through the Cholesky factor of the covariance, the matrix of squared distances from the
// Gram matrix, mean imputation, and the ratio of the largest to the smallest distance from a point.
//
// A data matrix is a slice of rows: X[i][j] is variable j of item i. The figure programs in figs/C5/_dmx.py compute
// the same quantities with numpy, so that the numbers of the text agree.
package describe

import (
	"errors"
	"math"
	"sort"
)

// Mean returns the column means of X.
func Mean(X [][]float64) []float64 {
	m := make([]float64, len(X[0]))
	for _, x := range X {
		for j, v := range x {
			m[j] += v
		}
	}
	for j := range m {
		m[j] /= float64(len(X))
	}
	return m
}

// Center returns the centred data X - 1 m^T.
func Center(X [][]float64) [][]float64 {
	m := Mean(X)
	C := make([][]float64, len(X))
	for i, x := range X {
		C[i] = make([]float64, len(x))
		for j, v := range x {
			C[i][j] = v - m[j]
		}
	}
	return C
}

// Covariance returns the sample covariance S = X_c^T X_c / (n - 1).
func Covariance(X [][]float64) [][]float64 {
	C := Center(X)
	n, p := len(C), len(C[0])
	S := make([][]float64, p)
	for j := range S {
		S[j] = make([]float64, p)
	}
	for _, x := range C {
		for j := 0; j < p; j++ {
			for k := 0; k <= j; k++ {
				S[j][k] += x[j] * x[k]
			}
		}
	}
	for j := 0; j < p; j++ {
		for k := 0; k <= j; k++ {
			S[j][k] /= float64(n - 1)
			S[k][j] = S[j][k]
		}
	}
	return S
}

// Standardize returns the standardized data Z, with z_ij = (x_ij - m_j) / s_j, and the means m_j and standard
// deviations s_j of the columns. A constant column has s_j = 0 and gives an error.
func Standardize(X [][]float64) (Z [][]float64, m, s []float64, err error) {
	// region standardize
	n, p := len(X), len(X[0])
	m = Mean(X)
	s = make([]float64, p)
	for _, x := range X {
		for j := range x {
			s[j] += (x[j] - m[j]) * (x[j] - m[j])
		}
	}
	for j := range s {
		s[j] = math.Sqrt(s[j] / float64(n-1)) // the sample standard deviation
		if s[j] == 0 {
			return nil, nil, nil, errors.New("describe: a constant column")
		}
	}
	Z = make([][]float64, n)
	for i, x := range X {
		Z[i] = make([]float64, p)
		for j := range x {
			Z[i][j] = (x[j] - m[j]) / s[j]
		}
	}
	// endregion standardize
	return Z, m, s, nil
}

// Correlation returns the sample correlation matrix R, the sample covariance of the standardized data.
func Correlation(X [][]float64) ([][]float64, error) {
	Z, _, _, err := Standardize(X)
	if err != nil {
		return nil, err
	}
	return Covariance(Z), nil
}

// Eigen returns the eigenvalues of the symmetric matrix A in decreasing order and the matrix V whose column k is a
// unit eigenvector for value k, by the cyclic Jacobi method. Each rotation J replaces B by J^T B J and V by V J, so
// at the end B = V^T A V is diagonal. The sign of each column is chosen so that its entries have a positive sum.
func Eigen(A [][]float64) ([]float64, [][]float64) {
	p := len(A)
	B := make([][]float64, p)
	V := make([][]float64, p)
	for i := range A {
		B[i] = append([]float64(nil), A[i]...)
		V[i] = make([]float64, p)
		V[i][i] = 1
	}
	for sweep := 0; sweep < 100; sweep++ {
		off, norm := 0.0, 0.0
		for i := 0; i < p; i++ {
			for j := 0; j < p; j++ {
				norm += B[i][j] * B[i][j]
				if i != j {
					off += B[i][j] * B[i][j]
				}
			}
		}
		if off <= 1e-30*norm {
			break
		}
		for k := 0; k < p-1; k++ {
			for l := k + 1; l < p; l++ {
				if B[k][l] == 0 {
					continue
				}
				theta := (B[l][l] - B[k][k]) / (2 * B[k][l])
				t := math.Copysign(1, theta) / (math.Abs(theta) + math.Sqrt(theta*theta+1))
				c := 1 / math.Sqrt(t*t+1)
				s := t * c
				for i := 0; i < p; i++ { // B <- B J and V <- V J
					bk, bl := B[i][k], B[i][l]
					B[i][k], B[i][l] = c*bk-s*bl, s*bk+c*bl
					vk, vl := V[i][k], V[i][l]
					V[i][k], V[i][l] = c*vk-s*vl, s*vk+c*vl
				}
				for j := 0; j < p; j++ { // B <- J^T B
					bk, bl := B[k][j], B[l][j]
					B[k][j], B[l][j] = c*bk-s*bl, s*bk+c*bl
				}
			}
		}
	}
	order := make([]int, p)
	for i := range order {
		order[i] = i
	}
	sort.SliceStable(order, func(a, b int) bool { return B[order[a]][order[a]] > B[order[b]][order[b]] })
	ev := make([]float64, p)
	W := make([][]float64, p)
	for i := range W {
		W[i] = make([]float64, p)
	}
	for k, o := range order {
		ev[k] = B[o][o]
		sum := 0.0
		for i := 0; i < p; i++ {
			sum += V[i][o]
		}
		sign := 1.0
		if sum < 0 {
			sign = -1
		}
		for i := 0; i < p; i++ {
			W[i][k] = sign * V[i][o]
		}
	}
	return ev, W
}

// Eigenvalues returns the eigenvalues of the symmetric matrix A in decreasing order.
func Eigenvalues(A [][]float64) []float64 {
	ev, _ := Eigen(A)
	return ev
}

// FirstDirection returns the first principal direction of a covariance matrix S: a unit eigenvector for its largest
// eigenvalue, with entries of positive sum.
func FirstDirection(S [][]float64) []float64 {
	_, V := Eigen(S)
	d := make([]float64, len(V))
	for i := range V {
		d[i] = V[i][0]
	}
	return d
}

// Shares returns the shares of variance of the principal components of a covariance matrix S, in percent: the
// eigenvalues of S divided by their sum, the trace of S.
func Shares(S [][]float64) []float64 {
	ev := Eigenvalues(S)
	tr := 0.0
	for _, v := range ev {
		tr += v
	}
	for i := range ev {
		ev[i] *= 100 / tr
	}
	return ev
}

// Cholesky returns the lower triangular L with S = L L^T, or an error if S is not positive definite.
func Cholesky(S [][]float64) ([][]float64, error) {
	p := len(S)
	L := make([][]float64, p)
	for i := range L {
		L[i] = make([]float64, p)
	}
	for j := 0; j < p; j++ {
		d := S[j][j]
		for k := 0; k < j; k++ {
			d -= L[j][k] * L[j][k]
		}
		if d <= 0 {
			return nil, errors.New("describe: the covariance is not positive definite")
		}
		L[j][j] = math.Sqrt(d)
		for i := j + 1; i < p; i++ {
			v := S[i][j]
			for k := 0; k < j; k++ {
				v -= L[i][k] * L[j][k]
			}
			L[i][j] = v / L[j][j]
		}
	}
	return L, nil
}

// forward solves L z = b for a lower triangular L.
func forward(L [][]float64, b []float64) []float64 {
	z := make([]float64, len(b))
	for i := range b {
		v := b[i]
		for k := 0; k < i; k++ {
			v -= L[i][k] * z[k]
		}
		z[i] = v / L[i][i]
	}
	return z
}

// Mahalanobis returns the Mahalanobis distance between x and y for the covariance with the Cholesky factor L.
func Mahalanobis(L [][]float64, x, y []float64) float64 {
	// region mahalanobis
	d := make([]float64, len(x))
	for j := range x {
		d[j] = x[j] - y[j]
	}
	z := forward(L, d) // L z = x - y, so z^T z = (x - y)^T S^-1 (x - y)
	s := 0.0
	for _, v := range z {
		s += v * v
	}
	return math.Sqrt(s)
	// endregion mahalanobis
}

// Whiten returns the whitened data: row i is L^-1 (x_i - m), with S = L L^T the Cholesky factorization of the
// sample covariance. Its sample covariance is the identity.
func Whiten(X [][]float64) ([][]float64, error) {
	L, err := Cholesky(Covariance(X))
	if err != nil {
		return nil, err
	}
	C := Center(X)
	W := make([][]float64, len(C))
	for i, x := range C {
		W[i] = forward(L, x)
	}
	return W, nil
}

// SquaredDistances returns the matrix D of squared Euclidean distances between the rows of X, from the Gram
// matrix G = X X^T: D = g 1^T + 1 g^T - 2 G, where g is the diagonal of G.
func SquaredDistances(X [][]float64) [][]float64 {
	// region gram
	n := len(X)
	G := make([][]float64, n)
	for i := range G {
		G[i] = make([]float64, n)
		for j := 0; j <= i; j++ {
			for k := range X[i] {
				G[i][j] += X[i][k] * X[j][k]
			}
			G[j][i] = G[i][j]
		}
	}
	D := make([][]float64, n)
	for i := range D {
		D[i] = make([]float64, n)
		for j := range D[i] {
			D[i][j] = G[i][i] + G[j][j] - 2*G[i][j]
		}
		D[i][i] = 0 // exact on the diagonal
	}
	// endregion gram
	return D
}

// MeanImpute returns a copy of x with each NaN replaced by the mean of the other entries, and the number m of
// observed entries.
func MeanImpute(x []float64) ([]float64, int) {
	sum, m := 0.0, 0
	for _, v := range x {
		if !math.IsNaN(v) {
			sum += v
			m++
		}
	}
	mean := sum / float64(m)
	y := make([]float64, len(x))
	for i, v := range x {
		if math.IsNaN(v) {
			v = mean
		}
		y[i] = v
	}
	return y, m
}

// Variance returns the sample variance of the entries of x.
func Variance(x []float64) float64 {
	m := 0.0
	for _, v := range x {
		m += v
	}
	m /= float64(len(x))
	s := 0.0
	for _, v := range x {
		s += (v - m) * (v - m)
	}
	return s / float64(len(x)-1)
}

// DistanceRatio returns the ratio of the largest to the smallest Euclidean distance from q to the rows of X.
func DistanceRatio(X [][]float64, q []float64) float64 {
	lo, hi := math.Inf(1), 0.0
	for _, x := range X {
		s := 0.0
		for j := range x {
			s += (x[j] - q[j]) * (x[j] - q[j])
		}
		lo, hi = math.Min(lo, s), math.Max(hi, s)
	}
	return math.Sqrt(hi / lo)
}
