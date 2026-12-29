// Package separation computes the opening example of C17 Chapter 1 in finite
// dimension.
//
// In l^2 the subspace X has x_{2n} = 0 and the subspace Y has
// y_{2n} = 2^{-n} y_{2n-1}. In the coordinate plane (2n-1, 2n) the line of X
// is the first axis and the line of Y has the slope 2^{-n}, so the two lines
// meet at the angle arctan 2^{-n}.
//
// Opening works in R^{2N}, the first N planes. It finds the smallest angle
// between a unit vector of Y_N and the subspace X_N from the eigenvalues of a
// Gram matrix, and the least norm of a functional that is 0 on X_N and takes
// the value 1 at the unit vector u_N of Y in plane N. This norm is
// 1/dist(u_N, X_N), and it grows like 2^N.
//
// Gap gives the distance between the closed sets X - c and Y of l^2 that the
// vectors y with y_{2n-1} = -1 for n <= N reach. It tends to 0, so the two
// disjoint closed sets have the distance 0.
package separation

import "math"

// dot returns the inner product of two vectors of the same length.
func dot(a, b []float64) float64 {
	s := 0.0
	for i := range a {
		s += a[i] * b[i]
	}
	return s
}

// basisX returns the orthonormal basis e_1, e_3, ..., e_{2N-1} of X_N.
func basisX(n int) [][]float64 {
	b := make([][]float64, n)
	for k := range b {
		v := make([]float64, 2*n)
		v[2*k] = 1
		b[k] = v
	}
	return b
}

// unitY returns the unit vector of Y in plane k (k = 1, ..., N) of R^{2N}.
func unitY(n, k int) []float64 {
	v := make([]float64, 2*n)
	s := math.Ldexp(1, -k) // the slope 2^{-k}
	r := math.Sqrt(1 + s*s)
	v[2*k-2], v[2*k-1] = 1/r, s/r
	return v
}

// residual returns v minus its orthogonal projection on the span of the
// orthonormal vectors b.
func residual(v []float64, b [][]float64) []float64 {
	w := append([]float64(nil), v...)
	for _, e := range b {
		t := dot(v, e)
		for i := range w {
			w[i] -= t * e[i]
		}
	}
	return w
}

// minEigen returns the least eigenvalue of a symmetric matrix by the cyclic
// Jacobi method.
func minEigen(a [][]float64) float64 {
	n := len(a)
	m := make([][]float64, n)
	for i := range a {
		m[i] = append([]float64(nil), a[i]...)
	}
	for sweep := 0; sweep < 100; sweep++ {
		off := 0.0
		for i := 0; i < n; i++ {
			for j := i + 1; j < n; j++ {
				off += m[i][j] * m[i][j]
			}
		}
		if off < 1e-300 {
			break
		}
		for p := 0; p < n; p++ {
			for q := p + 1; q < n; q++ {
				if m[p][q] == 0 {
					continue
				}
				theta := (m[q][q] - m[p][p]) / (2 * m[p][q])
				t := math.Copysign(1, theta) / (math.Abs(theta) + math.Sqrt(theta*theta+1))
				c := 1 / math.Sqrt(t*t+1)
				s := t * c
				for k := 0; k < n; k++ {
					mkp, mkq := m[k][p], m[k][q]
					m[k][p], m[k][q] = c*mkp-s*mkq, s*mkp+c*mkq
				}
				for k := 0; k < n; k++ {
					mpk, mqk := m[p][k], m[q][k]
					m[p][k], m[q][k] = c*mpk-s*mqk, s*mpk+c*mqk
				}
			}
		}
	}
	low := m[0][0]
	for i := 1; i < n; i++ {
		low = math.Min(low, m[i][i])
	}
	return low
}

// Row is one line of the table of the opening in R^{2N}.
type Row struct {
	N     int
	Angle float64 // the least angle between a unit vector of Y_N and X_N
	Norm  float64 // the least norm of f with f = 0 on X_N and f(u_N) = 1
	Ratio float64 // Norm / 2^N
}

// Opening computes the row of the table for R^{2N}.
func Opening(n int) Row {
	// region opening
	bx := basisX(n)
	res := make([][]float64, n) // the parts of u_1, ..., u_N orthogonal to X_N
	for k := 1; k <= n; k++ {
		res[k-1] = residual(unitY(n, k), bx)
	}
	// dist(y, X_N)^2 = c^T G c for y = sum c_k u_k, |c| = 1, G the Gram matrix
	g := make([][]float64, n)
	for i := range g {
		g[i] = make([]float64, n)
		for j := range g[i] {
			g[i][j] = dot(res[i], res[j])
		}
	}
	sinAngle := math.Sqrt(minEigen(g))
	// the least norm of f with f = 0 on X_N and f(u_N) = 1
	norm := 1 / math.Sqrt(dot(res[n-1], res[n-1]))
	// endregion
	return Row{N: n, Angle: math.Asin(sinAngle), Norm: norm, Ratio: norm / math.Ldexp(1, n)}
}

// Gap returns the distance from x - c to y in l^2, where y_{2n-1} = -1 and
// y_{2n} = -2^{-n} for n <= N and y is 0 after, and x_{2n-1} = y_{2n-1}.
// The terms after plane N are summed up to plane terms.
func Gap(n, terms int) float64 {
	// region gap
	s := 0.0
	for k := terms; k > n; k-- { // the planes k > N: x - c - y = -2^{-k} e_{2k}
		t := math.Ldexp(1, -k)
		s += t * t
	}
	return math.Sqrt(s)
	// endregion
}
